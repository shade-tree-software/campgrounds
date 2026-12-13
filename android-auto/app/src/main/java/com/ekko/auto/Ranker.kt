package com.ekko.auto

/** One line on the car screen. `place` null = an information row. */
class Entry(val title: String, val text: String, val place: Place?)

class Result(val mode: String, val entries: List<Entry>)

/**
 * Picks the next stops. Order of trust: today's plan route (when the car is
 * within 3 km of it), then a fresh route to the day's campground when the car
 * has left the plan's, then the remembered direction of travel, then every
 * direction with an arrow. `reverse` flips "ahead" for a car going back.
 */
object Ranker {
    private const val MI = 1609.344
    private const val ROADSIDE_OFF_M = 3 * MI          // a stop up to 3 mi off the route
    private const val CAMP_OFF_M = 5 * MI              // a campground up to 5 mi off
    private const val CAMP_HORIZON_S = 2 * 3600.0      // campgrounds within about two hours
    private const val ROAD_FACTOR = 1.3                // road miles per straight-line mile
    private const val ROAD_SPEED = 24.6                // ~55 mph, m/s, off-plan estimate
    private const val DETOUR_SPEED = 13.4              // ~30 mph to reach a stop off the route
    // EKKO covers a route in 0.89 of OSRM's car time, measured from its own GPS
    // tracks (2022-2026, ~36,000 mi; AWH 2026-12-08). Stops are not included.
    private const val EKKO_PER_OSRM = 0.89

    /** `detour`: the route is a fresh one from where the car left the plan (see Detour). */
    class PlanState(val leg: Leg, val route: Route,
                    val roadside: List<Route.OnRoute>, val camps: List<Route.OnRoute>,
                    val detour: Boolean = false) {
        /** The day's planned stops (the route runs through them), where they fall along it. */
        val planned: List<Route.OnRoute> = route.near(leg.stops, 3 * MI)
    }

    fun rank(snap: Snapshot, lat: Double, lng: Double, heading: Double?, reverse: Boolean,
             plan: PlanState?, rows: Int, detour: PlanState? = null, home: DoubleArray? = null): Result {
        val roadsideRows = maxOf(2, rows - 3)
        plan?.let { ps ->
            val here = ps.route.project(lat, lng, heading)
            if (here.offM <= 3000) return withHome(planRank(ps, here, reverse, rows, roadsideRows), home, lat, lng, ps.leg.toEnd)
        }
        // Off the plan but still bound for the day's campground: the fastest road there.
        if (detour != null && !reverse) {
            return withHome(planRank(detour, detour.route.project(lat, lng, heading), false, rows, roadsideRows),
                home, lat, lng, detour.leg.toEnd)
        }
        if (heading != null) {
            val dir = if (reverse) (heading + 180) % 360 else heading
            return withHome(coneRank(snap, lat, lng, dir, rows, roadsideRows, plan?.leg), home, lat, lng, true)
        }
        return withHome(allRank(snap, lat, lng, rows, roadsideRows, plan?.leg), home, lat, lng, true)
    }

    /**
     * The phone's saved home as the list's last row (AWH 2026-12-13): on a plan's
     * drive home (or a day trip), and whenever the car isn't following a plan.
     * It takes the first empty row, else the last one; not shown once home.
     */
    private fun withHome(res: Result, home: DoubleArray?, lat: Double, lng: Double, show: Boolean): Result {
        if (!show || home == null || res.entries.isEmpty()) return res
        val d = Geo.meters(lat, lng, home[0], home[1])
        if (d < 300) return res
        val e = entry(Home.place(home), d * ROAD_FACTOR, d * ROAD_FACTOR / ROAD_SPEED, null, false,
            toward = Geo.bearing(lat, lng, home[0], home[1]))
        val list = res.entries.toMutableList()
        val i = list.indexOfFirst { it.place == null }
        list[if (i >= 0) i else list.size - 1] = e
        return Result(res.mode, list)
    }

    private fun miles(m: Double) = if (m < 10 * MI) String.format("%.1f mi", m / MI) else "${Math.round(m / MI)} mi"

    private fun minutes(s: Double): String {
        val min = Math.round(s / 60).toInt()
        return if (min < 60) "~$min min" else "~${min / 60} h ${min % 60} min"
    }

    /**
     * `toward` (all-directions list only) is the bearing from the car to the stop.
     * Its arrow leads the distance, "↙ 1.2 mi SW", so it reads as "that way, this
     * far" and can't be mistaken for the "NB side" carriageway label further on.
     */
    private fun entry(p: Place, distM: Double, etaS: Double, extra: String?, tonight: Boolean,
                      toward: Double? = null): Entry {
        val title = (if (p.camp) (if (tonight) "Tonight: " else "Camp: ") else if (p.planned) "Planned: " else "") + p.name
        val dist = toward?.let { Geo.compass(it).split(' ').let { (arrow, point) -> "$arrow ${miles(distM)} $point" } }
            ?: miles(distM)
        val bits = listOfNotNull(dist, minutes(etaS), extra, sideLabel(p), p.detail.ifBlank { null })
        return Entry(title, bits.joinToString(" · "), p)
    }

    private fun sideLabel(p: Place) = when (p.side) {
        "N" -> "NB side"; "S" -> "SB side"; "E" -> "EB side"; "W" -> "WB side"; else -> null
    }

    /**
     * A one-way highway stop serving the other carriageway (AWH 2026-12-07): its
     * traffic runs more than `limit` degrees from the way you'll be going there.
     * Stops without a side are reachable either way and never hidden.
     */
    private fun wrongSide(p: Place, travel: Double, limit: Double): Boolean =
        p.serves != null && Geo.angleDiff(travel, p.serves) > limit

    private fun pad(list: MutableList<Entry>, rows: Int, why: String): List<Entry> {
        while (list.size < rows) list.add(Entry(if (list.isEmpty()) "No stops found" else "—", why, null))
        return list.take(rows)
    }

    private fun planRank(ps: PlanState, here: Route.Proj, reverse: Boolean, rows: Int, roadsideRows: Int): Result {
        val dir = if (reverse) -1 else 1
        fun ahead(o: Route.OnRoute) = (o.alongM - here.alongM) * dir > 150
        fun eta(o: Route.OnRoute) = Math.abs(o.alongS - here.alongS) * EKKO_PER_OSRM + o.offM / DETOUR_SPEED
        fun dist(o: Route.OnRoute) = Math.abs(o.alongM - here.alongM) + o.offM
        // On the plan the route's own heading at the stop is known, so the test is tight.
        fun travelAt(o: Route.OnRoute) = (ps.route.bearingAt(o.alongM) + if (reverse) 180.0 else 0.0) % 360
        // The day's own planned stops lead (AWH 2026-12-08), up to two, then roadside stops.
        val planned = ps.planned.filter { ahead(it) && !Visited.isDone(it.place) }.sortedBy { (it.alongM - here.alongM) * dir }.take(2)
            .map { entry(it.place, dist(it), eta(it), null, false) }
        val road = planned + ps.roadside.filter { ahead(it) && !wrongSide(it.place, travelAt(it), 90.0) }.sortedBy { (it.alongM - here.alongM) * dir }
            .take(maxOf(1, roadsideRows - planned.size)).map {
                entry(it.place, dist(it), eta(it), if (it.offM > 400) "${miles(it.offM)} off route" else null, false)
            }
        val tonightId = if (!reverse) ps.leg.campgroundId else null
        val camps = ps.camps.filter { ahead(it) && !it.place.closed && eta(it) <= CAMP_HORIZON_S }
            .sortedBy { eta(it) }
        val picked = ArrayList<Entry>()
        camps.firstOrNull { it.place.id == tonightId }?.let { picked.add(entry(it.place, dist(it), eta(it), null, true)) }
        camps.filter { it.place.id != tonightId }.take(if (picked.isEmpty()) 3 else 2)
            .forEach { picked.add(entry(it.place, dist(it), eta(it), null, false)) }
        val all = (road + picked).toMutableList()
        val label = if (ps.detour) (if (ps.leg.campgroundId != null) "New route to camp" else "New route")
            else if (ps.leg.outing) (if (reverse) "Outing, reversed" else "Outing")
            else (if (reverse) "Back along " else "Plan ") + (ps.leg.day?.let { "day $it" } ?: "route")
        return Result(label, pad(all, rows, "Nothing else along today's route"))
    }

    private fun coneRank(snap: Snapshot, lat: Double, lng: Double, dir: Double,
                         rows: Int, roadsideRows: Int, leg: Leg?): Result {
        fun inCone(p: Place) = Geo.angleDiff(Geo.bearing(lat, lng, p.lat, p.lng), dir) <= 50
        val planned = plannedOffRoute(leg, lat, lng)
        val road = snap.roadside.asSequence()
            .map { it to Geo.meters(lat, lng, it.lat, it.lng) }
            // Off the plan only the car's heading is known and the road may bend before
            // the stop, so only a clearly opposite carriageway (over 120 degrees) is hidden.
            .filter { (p, d) -> d in 300.0..(100 * MI) && inCone(p) && !wrongSide(p, dir, 120.0) }
            .sortedBy { it.second }.take(maxOf(1, roadsideRows - planned.size))
            .map { (p, d) -> entry(p, d * ROAD_FACTOR, d * ROAD_FACTOR / ROAD_SPEED, null, false) }.toList()
        val maxCampM = CAMP_HORIZON_S * ROAD_SPEED / ROAD_FACTOR
        val camps = snap.camps.asSequence().filter { !it.closed }
            .map { it to Geo.meters(lat, lng, it.lat, it.lng) }
            .filter { (p, d) -> d in 300.0..maxCampM && inCone(p) }
            .sortedBy { it.second }.toList()
        val picked = ArrayList<Entry>()
        leg?.campgroundId?.let { id ->
            camps.firstOrNull { it.first.id == id }?.let { (p, d) ->
                picked.add(entry(p, d * ROAD_FACTOR, d * ROAD_FACTOR / ROAD_SPEED, null, true)) }
        }
        camps.filter { it.first.id != leg?.campgroundId }.take(if (picked.isEmpty()) 3 else 2)
            .forEach { (p, d) -> picked.add(entry(p, d * ROAD_FACTOR, d * ROAD_FACTOR / ROAD_SPEED, null, false)) }
        return Result("Heading " + Geo.compass(dir).substringAfter(' '),
            pad((planned + road + picked).toMutableList(), rows, "Nothing else ahead within range"))
    }

    private fun allRank(snap: Snapshot, lat: Double, lng: Double, rows: Int, roadsideRows: Int, leg: Leg?): Result {
        fun e(p: Place, d: Double, tonight: Boolean) = entry(p, d * ROAD_FACTOR, d * ROAD_FACTOR / ROAD_SPEED,
            null, tonight, toward = Geo.bearing(lat, lng, p.lat, p.lng))
        val planned = plannedOffRoute(leg, lat, lng)
        val road = snap.roadside.map { it to Geo.meters(lat, lng, it.lat, it.lng) }
            .filter { it.second >= 300 }.sortedBy { it.second }.take(maxOf(1, roadsideRows - planned.size))
            .map { e(it.first, it.second, false) }
        val maxCampM = CAMP_HORIZON_S * ROAD_SPEED / ROAD_FACTOR
        val camps = snap.camps.filter { !it.closed }.map { it to Geo.meters(lat, lng, it.lat, it.lng) }
            .filter { it.second in 300.0..maxCampM }.sortedBy { it.second }
        val picked = ArrayList<Entry>()
        leg?.campgroundId?.let { id -> camps.firstOrNull { it.first.id == id }?.let { picked.add(e(it.first, it.second, true)) } }
        camps.filter { it.first.id != leg?.campgroundId }.take(if (picked.isEmpty()) 3 else 2)
            .forEach { picked.add(e(it.first, it.second, false)) }
        return Result("All directions", pad((planned + road + picked).toMutableList(), rows, "Nothing else within range"))
    }

    /**
     * Today's planned stops while the car is not yet on the plan's route (AWH
     * 2026-12-13): the route starts at the plan's public start point, not at
     * home, so in the driveway, or anywhere over 3 km from the line, the plan
     * list never showed them. Up to two, in the plan's order, each with an arrow
     * and distance from the car; a stop the car is at (within 300 m) or has
     * already done today (Visited) is skipped.
     * Shown whatever the heading, since leaving home can point anywhere.
     */
    private fun plannedOffRoute(leg: Leg?, lat: Double, lng: Double): List<Entry> =
        (leg?.stops ?: emptyList()).map { it to Geo.meters(lat, lng, it.lat, it.lng) }
            .filter { it.second >= 300 && !Visited.isDone(it.first) }.take(2)
            .map { (p, d) -> entry(p, d * ROAD_FACTOR, d * ROAD_FACTOR / ROAD_SPEED, null, false,
                toward = Geo.bearing(lat, lng, p.lat, p.lng)) }
}
