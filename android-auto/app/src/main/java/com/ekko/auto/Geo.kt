package com.ekko.auto

import android.content.Context
import org.json.JSONArray
import org.json.JSONObject
import java.io.File
import java.net.HttpURLConnection
import java.net.URL
import kotlin.math.atan2
import kotlin.math.cos
import kotlin.math.hypot
import kotlin.math.max
import kotlin.math.min
import kotlin.math.sin
import kotlin.math.sqrt

object Geo {
    private const val R = 6371000.0

    fun meters(lat1: Double, lng1: Double, lat2: Double, lng2: Double): Double {
        val p1 = Math.toRadians(lat1); val p2 = Math.toRadians(lat2)
        val dp = p2 - p1; val dl = Math.toRadians(lng2 - lng1)
        val a = sin(dp / 2) * sin(dp / 2) + cos(p1) * cos(p2) * sin(dl / 2) * sin(dl / 2)
        return 2 * R * atan2(sqrt(a), sqrt(1 - a))
    }

    /** Initial bearing from point 1 to point 2, degrees 0..360. */
    fun bearing(lat1: Double, lng1: Double, lat2: Double, lng2: Double): Double {
        val p1 = Math.toRadians(lat1); val p2 = Math.toRadians(lat2)
        val dl = Math.toRadians(lng2 - lng1)
        val y = sin(dl) * cos(p2)
        val x = cos(p1) * sin(p2) - sin(p1) * cos(p2) * cos(dl)
        return (Math.toDegrees(atan2(y, x)) + 360) % 360
    }

    fun angleDiff(a: Double, b: Double): Double {
        val d = ((a - b) % 360 + 360) % 360
        return if (d > 180) 360 - d else d
    }

    private val POINTS = arrayOf("N", "NE", "E", "SE", "S", "SW", "W", "NW")
    private val ARROWS = arrayOf("↑", "↗", "→", "↘", "↓", "↙", "←", "↖")

    /** "↗ NE": the compass direction of a bearing, for the all-directions list. */
    fun compass(b: Double): String {
        val i = (((b + 22.5) % 360) / 45).toInt() % 8
        return ARROWS[i] + " " + POINTS[i]
    }
}

/**
 * A day's road line with cumulative metres and seconds at every vertex, and the
 * places within reach of it, measured once.
 */
class Route(val pts: List<DoubleArray>, val cumM: DoubleArray, val cumS: DoubleArray) {

    class Proj(val offM: Double, val alongM: Double, val alongS: Double)

    class OnRoute(val place: Place, val alongM: Double, val alongS: Double, val offM: Double)

    val totalS: Double get() = cumS.last()

    /**
     * Nearest point on the line, in a local flat frame around the query point.
     * With the car's `heading`, a stretch running the other way counts as 500 m
     * further off: an outing that goes out and back on one road (AWH 2026-12-08)
     * is then matched to the way the car is actually going. Ties keep the first
     * stretch, so at a loop's campground the loop starts at its beginning. A tie
     * is anything within a metre: a day trip joined to home starts and ends on the
     * same straight segment, and rounding could pick the end, which put the whole
     * day behind a phone sitting at home (AWH 2026-12-13).
     */
    fun project(lat: Double, lng: Double, heading: Double? = null): Proj {
        val kx = 111320.0 * cos(Math.toRadians(lat)); val ky = 110540.0
        var best = Double.MAX_VALUE; var bestD = 0.0; var bi = 1; var bt = 0.0
        for (i in 1 until pts.size) {
            val ax = (pts[i - 1][1] - lng) * kx; val ay = (pts[i - 1][0] - lat) * ky
            val bx = (pts[i][1] - lng) * kx; val by = (pts[i][0] - lat) * ky
            val dx = bx - ax; val dy = by - ay; val l2 = dx * dx + dy * dy
            val t = if (l2 > 0) max(0.0, min(1.0, -(ax * dx + ay * dy) / l2)) else 0.0
            val d = hypot(ax + t * dx, ay + t * dy)
            var score = d
            if (heading != null && l2 > 0 && d < best) {
                val segBearing = (Math.toDegrees(atan2(dx, dy)) + 360) % 360
                if (Geo.angleDiff(segBearing, heading) > 90) score += 500.0
            }
            if (score < best - TIE_M) { best = score; bestD = d; bi = i; bt = t }
        }
        val m = cumM[bi - 1] + bt * (cumM[bi] - cumM[bi - 1])
        val s = cumS[bi - 1] + bt * (cumS[bi] - cumS[bi - 1])
        return Proj(bestD, m, s)
    }

    /** Compass heading of the line around `alongM` (over ~300 m), in the line's own direction. */
    fun bearingAt(alongM: Double): Double {
        var i = 1
        while (i < cumM.size - 1 && cumM[i] < alongM) i++
        var a = i - 1; var b = i
        while (a > 0 && cumM[i] - cumM[a] < 150) a--
        while (b < cumM.size - 1 && cumM[b] - cumM[i] < 150) b++
        return Geo.bearing(pts[a][0], pts[a][1], pts[b][0], pts[b][1])
    }

    /** Every place within `maxOffM` of the line, with where along it it falls. */
    fun near(places: List<Place>, maxOffM: Double): List<OnRoute> {
        var minLat = 90.0; var maxLat = -90.0; var minLng = 180.0; var maxLng = -180.0
        for (p in pts) { minLat = min(minLat, p[0]); maxLat = max(maxLat, p[0]); minLng = min(minLng, p[1]); maxLng = max(maxLng, p[1]) }
        val padLat = maxOffM / 110540.0; val padLng = maxOffM / (111320.0 * cos(Math.toRadians((minLat + maxLat) / 2)))
        val out = ArrayList<OnRoute>()
        for (pl in places) {
            if (pl.lat < minLat - padLat || pl.lat > maxLat + padLat || pl.lng < minLng - padLng || pl.lng > maxLng + padLng) continue
            val pr = project(pl.lat, pl.lng)
            if (pr.offM <= maxOffM) out.add(OnRoute(pl, pr.alongM, pr.alongS, pr.offM))
        }
        return out
    }

    /**
     * This line joined to the phone's saved home by a straight segment at either
     * end (AWH 2026-12-13): no request is made, so home never leaves the phone.
     * The segment counts 1.3 road metres per straight metre at about 35 mph.
     */
    fun withHome(home: DoubleArray, atStart: Boolean, atEnd: Boolean): Route {
        if (!atStart && !atEnd) return this
        val p = ArrayList<DoubleArray>(); val m = ArrayList<Double>(); val s = ArrayList<Double>()
        fun seg(a: DoubleArray, b: DoubleArray) {
            val d = Geo.meters(a[0], a[1], b[0], b[1]) * 1.3
            m.add(m.last() + d); s.add(s.last() + d / 15.6); p.add(b)
        }
        p.add(if (atStart) home else pts[0]); m.add(0.0); s.add(0.0)
        if (atStart) seg(home, pts[0])
        for (i in 1 until pts.size) { p.add(pts[i]); m.add(m.last() + cumM[i] - cumM[i - 1]); s.add(s.last() + cumS[i] - cumS[i - 1]) }
        if (atEnd) seg(pts.last(), home)
        return Route(p, m.toDoubleArray(), s.toDoubleArray())
    }

    companion object {
        private const val TIE_M = 1.0

        /**
         * Fetch the leg's road line from the public OSRM server and keep it as a
         * file. The points are the plan's own (its route anchor, vias, stops), never
         * the phone's position, so a leg starting at home never sends home anywhere.
         */
        fun forLeg(context: Context, leg: Leg): Route? {
            val pts = ArrayList<DoubleArray>()
            leg.from?.let(pts::add)
            pts.addAll(leg.via)
            pts.add(leg.to)
            if (pts.size < 2) return null
            val coords = pts.joinToString(";") { String.format(java.util.Locale.US, "%.5f,%.5f", it[1], it[0]) }
            val cache = File(context.cacheDir, "route_" + Integer.toHexString(coords.hashCode()) + ".json")
            val text = if (cache.exists()) cache.readText() else osrm(coords)?.also { cache.writeText(it) } ?: return null
            return try { parse(text) } catch (e: Exception) { cache.delete(); null }
        }

        /**
         * A fresh line from where the car is to `to` (AWH 2026-12-12), for a car that
         * has left the plan's route but is still going to the day's campground. Never
         * cached. The start is rounded to 0.01 degree (about 1 km): OSRM snaps it to a
         * road anyway, and the phone's exact position stays on the phone.
         */
        fun detour(lat: Double, lng: Double, to: DoubleArray): Route? {
            val coords = String.format(java.util.Locale.US, "%.2f,%.2f;%.5f,%.5f", lng, lat, to[1], to[0])
            val text = osrm(coords) ?: return null
            return try { parse(text) } catch (e: Exception) { null }
        }

        /** One retry after 2 s: the public server answers 502 now and then. */
        private fun osrm(coords: String): String? = osrmOnce(coords) ?: run { Thread.sleep(2000); osrmOnce(coords) }

        private fun osrmOnce(coords: String): String? = try {
            val conn = URL("https://router.project-osrm.org/route/v1/driving/$coords" +
                "?overview=full&geometries=geojson&annotations=duration,distance").openConnection() as HttpURLConnection
            conn.connectTimeout = 15000; conn.readTimeout = 60000
            // The public server refuses Android's default "Dalvik/..." User-Agent with a
            // 403 (found 2026-12-13: no plan line had ever loaded); its usage policy asks
            // for one naming the app. Nothing personal goes in it.
            conn.setRequestProperty("User-Agent", "EKKOStops/1.0 (Android Auto companion app)")
            try {
                if (conn.responseCode != 200) null else conn.inputStream.bufferedReader().use { it.readText() }
            } finally { conn.disconnect() }
        } catch (e: Exception) { null }

        private fun parse(text: String): Route? {
            val route = JSONObject(text).optJSONArray("routes")?.optJSONObject(0) ?: return null
            val geo = route.getJSONObject("geometry").getJSONArray("coordinates")
            val dur = ArrayList<Double>(); val dist = ArrayList<Double>()
            val legs = route.getJSONArray("legs")
            for (i in 0 until legs.length()) {
                val ann = legs.getJSONObject(i).getJSONObject("annotation")
                val d: JSONArray = ann.getJSONArray("duration"); val m: JSONArray = ann.getJSONArray("distance")
                for (j in 0 until d.length()) { dur.add(d.getDouble(j)); dist.add(m.getDouble(j)) }
            }
            if (dur.size != geo.length() - 1) return null
            val pts = ArrayList<DoubleArray>(geo.length())
            for (i in 0 until geo.length()) { val c = geo.getJSONArray(i); pts.add(doubleArrayOf(c.getDouble(1), c.getDouble(0))) }
            val cumM = DoubleArray(pts.size); val cumS = DoubleArray(pts.size)
            for (i in 1 until pts.size) { cumM[i] = cumM[i - 1] + dist[i - 1]; cumS[i] = cumS[i - 1] + dur[i - 1] }
            return Route(pts, cumM, cumS)
        }
    }
}

/**
 * Which way the car is really going. The phone's compass and its instant heading
 * are noise in a parking lot, so this remembers the direction of the last stretch
 * driven at road speed: the bearing from a fix ~1.5 km back to the latest one.
 * It survives a stop, and expires after 20 minutes without road speed.
 */
class Travel {
    private class Fix(val lat: Double, val lng: Double, val time: Long)

    private val trail = ArrayDeque<Fix>()
    private var last: android.location.Location? = null

    fun add(loc: android.location.Location) {
        val speed = when {
            loc.hasSpeed() -> loc.speed.toDouble()
            last != null && loc.time > last!!.time ->
                loc.distanceTo(last!!) / ((loc.time - last!!.time) / 1000.0)
            else -> 0.0
        }
        last = loc
        if (speed < 9.0) return          // under ~20 mph: a lot, a light, a town street
        trail.addLast(Fix(loc.latitude, loc.longitude, loc.time))
        while (trail.size > 2 && loc.time - trail.first().time > 30 * 60 * 1000L) trail.removeFirst()
    }

    /** Degrees, or null when there's no recent road-speed travel to go by. */
    fun bearing(now: Long = System.currentTimeMillis()): Double? {
        val end = trail.lastOrNull() ?: return null
        if (now - end.time > 20 * 60 * 1000L) return null
        for (f in trail.reversed()) {
            if (Geo.meters(f.lat, f.lng, end.lat, end.lng) >= 1500)
                return Geo.bearing(f.lat, f.lng, end.lat, end.lng)
        }
        return null
    }
}
