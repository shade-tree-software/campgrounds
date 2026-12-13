package com.ekko.auto

import android.content.Context
import android.os.SystemClock
import java.util.concurrent.Executor
import java.time.LocalDate
import java.time.temporal.ChronoUnit

/**
 * Which plan leg to follow (AWH 2026-12-12). A trip running a day or two late or
 * early is still on one of its plan's routes, just not the one dated today, so
 * every leg dated within WINDOW_DAYS of today is routed and the car follows the
 * one it is actually on: the leg nearest today's date wins, then the nearest
 * line. On none of them, today's leg (if any) still names tonight's campground.
 */
class PlanPicker {
    private class Cand(val offDays: Int, val state: Ranker.PlanState)

    @Volatile private var cands: List<Cand> = emptyList()
    private var key: String? = null
    @Volatile private var missed = false
    /** True while plan lines are being fetched, so a screen can say the list isn't final yet. */
    @Volatile var loading = false
        private set
    @Volatile private var retrying = false
    private var lastRetry = 0L

    /**
     * While a nearby-dated leg is still unrouted, try again at most every two
     * minutes as the screen redraws, rather than waiting for the half-hourly check.
     */
    fun retryIfMissed(context: Context, io: Executor, onDone: () -> Unit) {
        val now = SystemClock.elapsedRealtime()
        if (!missed || retrying || now - lastRetry < 2 * 60 * 1000L) return
        retrying = true; lastRetry = now
        try { io.execute {
            try { load(context) } catch (e: Exception) {} finally { retrying = false; onDone() }
        } } catch (e: java.util.concurrent.RejectedExecutionException) { retrying = false }
    }

    /** Routes the candidate legs (cached on disk by Route.forLeg). Off the main thread. */
    fun load(context: Context, force: Boolean = false) {
        val snap = DataStore.snapshot ?: run { cands = emptyList(); key = null; return }
        val today = LocalDate.now()
        val legs = snap.legs.mapNotNull { leg ->
            val d = try { LocalDate.parse(leg.date) } catch (e: Exception) { null } ?: return@mapNotNull null
            val off = Math.abs(ChronoUnit.DAYS.between(today, d)).toInt()
            if (off <= WINDOW_DAYS) off to leg else null
        }.sortedBy { it.first }
        val home = Home.get(context)
        val k = today.toString() + "|" + snap.generated + "|" + legs.joinToString(",") { it.second.date + it.second.name } +
            "|" + (home?.joinToString(",") ?: "")
        if (!force && k == key) return
        loading = true
        try { routeLegs(context, snap, legs, k) } finally { loading = false }
    }

    private fun routeLegs(context: Context, snap: Snapshot, legs: List<Pair<Int, Leg>>, k: String) {
        val home = Home.get(context)
        var missed = false
        cands = legs.mapNotNull { (off, leg) ->
            Route.forLeg(context, leg)?.let { r0 ->
                val r = home?.let { r0.withHome(it, leg.fromStart, leg.toEnd) } ?: r0
                Cand(off, Ranker.PlanState(leg, r, r.near(snap.roadside, 3 * MI), r.near(snap.camps, 5 * MI)))
            } ?: run { missed = true; null }
        }
        // A leg OSRM didn't answer for (no signal, or its public server's 502s) is
        // tried again on the next load instead of staying unrouted all day (AWH
        // 2026-12-13: a day trip never showed because one request had failed).
        key = if (missed) null else k
        this.missed = missed
    }

    /** The leg the car is on (within Ranker's 3 km), else today's, else none. */
    fun pick(lat: Double, lng: Double, heading: Double?): Ranker.PlanState? {
        val all = cands
        var best: Cand? = null
        var bestOff = Double.MAX_VALUE
        for (c in all) {
            val off = c.state.route.project(lat, lng, heading).offM
            if (off > ON_ROUTE_M) continue
            if (best == null || c.offDays < best.offDays || (c.offDays == best.offDays && off < bestOff)) {
                best = c; bestOff = off
            }
        }
        return (best ?: all.firstOrNull { it.offDays == 0 })?.state
    }

    companion object {
        const val WINDOW_DAYS = 2
        private const val ON_ROUTE_M = 3000.0
        private const val MI = 1609.344
    }
}

/** How often a screen left open checks the site again (an unchanged check is a cheap 304). */
const val REFRESH_EVERY_MS = 30 * 60 * 1000L

/**
 * A new route to the day's destination once the car has left the plan's (AWH
 * 2026-12-12): after a detour the list follows the fastest road to tonight's
 * campground instead of whatever lies ahead of the hood. Asked for only while
 * the car is moving at road speed (a known heading), at most once every two
 * minutes, and never within 15 km of a plan's starting point near home or of a
 * stop that isn't a campground, so the phone's position never leaves the phone
 * from near anywhere private. Without signal the request fails and the list
 * stays on the car's heading, as before. Kept while the car stays within 3 km
 * of it and is going its way.
 */
class Detour {
    @Volatile private var state: Ranker.PlanState? = null
    @Volatile private var pending = false
    private var lastTry = 0L

    /** The detour to rank with, or null (and maybe a request started: `onReady` redraws). */
    fun get(snap: Snapshot, plan: Ranker.PlanState?, lat: Double, lng: Double, heading: Double?,
            io: Executor, onReady: () -> Unit): Ranker.PlanState? {
        if (plan == null || heading == null) return null
        val leg = plan.leg
        if (plan.route.project(lat, lng, heading).offM <= ON_ROUTE_M) return null
        state?.let { s ->
            if (s.leg === leg) {
                val pr = s.route.project(lat, lng, heading)
                if (pr.offM <= ON_ROUTE_M && Geo.angleDiff(s.route.bearingAt(pr.alongM), heading) <= 120) return s
            }
        }
        if (Geo.meters(lat, lng, leg.to[0], leg.to[1]) < ARRIVED_M) return null
        if (snap.guard.any { Geo.meters(lat, lng, it[0], it[1]) < GUARD_M }) return null
        Home.point?.let { if (Geo.meters(lat, lng, it[0], it[1]) < GUARD_M) return null }
        val now = SystemClock.elapsedRealtime()
        if (pending || (lastTry != 0L && now - lastTry < RETRY_MS)) return null
        pending = true; lastTry = now
        try { io.execute {
            try {
                Route.detour(lat, lng, leg.to)?.let { r ->
                    state = Ranker.PlanState(leg, r, r.near(snap.roadside, 3 * MI), r.near(snap.camps, 5 * MI),
                        detour = true)
                }
            } catch (e: Exception) { /* no signal: stay on the heading */ } finally {
                pending = false
                onReady()
            }
        } } catch (e: java.util.concurrent.RejectedExecutionException) { pending = false }
        return null
    }

    companion object {
        private const val ON_ROUTE_M = 3000.0
        private const val ARRIVED_M = 3000.0
        private const val GUARD_M = 15000.0
        private const val RETRY_MS = 2 * 60 * 1000L
        private const val MI = 1609.344
    }
}

/**
 * Planned stops already done today (AWH 2026-12-13): the off-route lists lead
 * with today's planned stops, and without this a stop you had been to came back
 * as soon as you were over 3 km from the plan's line, pointing back at it (the
 * last stretch home on every day trip, whose line ends at the public start
 * point, not at home). A stop is done once the car has been within 300 m of it,
 * or on the plan's line past it going the plan's way. Kept on the phone for the
 * day it happened, so a restart doesn't bring it back; a new day forgets it.
 */
object Visited {
    // Renamed from "ekko_visited" (2026-12-13): builds 11-15 could mark a day
    // trip's stop done from home (see Route.project), so their record is dropped.
    private const val PREFS = "ekko_visited2"
    private const val AT_M = 300.0
    private const val ON_ROUTE_M = 3000.0
    private const val PAST_M = 150.0
    private var day: String? = null
    private val done = HashSet<String>()

    private fun key(p: Place) = p.name + "@" + String.format(java.util.Locale.US, "%.4f,%.4f", p.lat, p.lng)

    private fun sync(context: Context) {
        val today = LocalDate.now().toString()
        if (day == today) return
        val sp = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
        done.clear()
        if (sp.getString("day", null) == today) done.addAll(sp.getStringSet("done", emptySet()) ?: emptySet())
        else sp.edit().putString("day", today).putStringSet("done", emptySet()).apply()
        day = today
    }

    /** Marks what the car's position settles; call before ranking. */
    fun note(context: Context, plan: Ranker.PlanState?, lat: Double, lng: Double,
             heading: Double?, reverse: Boolean) {
        sync(context)
        val leg = plan?.leg ?: return
        val before = done.size
        for (p in leg.stops) if (Geo.meters(lat, lng, p.lat, p.lng) <= AT_M) done.add(key(p))
        if (!reverse) {
            val here = plan.route.project(lat, lng, heading)
            if (here.offM <= ON_ROUTE_M) {
                for (o in plan.planned) if (o.alongM < here.alongM - PAST_M) done.add(key(o.place))
            }
        }
        if (done.size != before) {
            context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit()
                .putString("day", day).putStringSet("done", HashSet(done)).apply()
        }
    }

    fun isDone(p: Place): Boolean = key(p) in done
}
