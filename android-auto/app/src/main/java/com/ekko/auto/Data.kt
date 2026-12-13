package com.ekko.auto

import android.content.Context
import org.json.JSONArray
import org.json.JSONObject
import java.io.File
import java.net.HttpURLConnection
import java.net.URL

/** A place the car screen can offer: a roadside stop or a campground. */
data class Place(
    val id: Int,
    val name: String,
    val lat: Double,
    val lng: Double,
    val camp: Boolean,
    /** Short second-line detail: "Welcome center · Sylvania, GA" or "$30 · lakefront · W/E". */
    val detail: String,
    val closed: Boolean = false,
    /** One-way highway stop: the signed side it serves (N/S/E/W), null = either way. */
    val side: String? = null,
    /** Compass heading of the traffic it serves: measured from the road, else the side's nominal heading. */
    val serves: Double? = null,
    /** A stop the trip plan chose for the day (a museum, a viewpoint: AWH 2026-12-08). */
    val planned: Boolean = false,
)

/**
 * One day of a trip plan: a drive, or an outing that loops from the campground
 * and back (`outing`). `from` is null when the plan has no route anchor.
 * `stops` are the day's planned stops, which the route already runs through.
 */
data class Leg(
    val date: String,
    val day: Int?,
    val from: DoubleArray?,
    val via: List<DoubleArray>,
    val to: DoubleArray,
    val name: String,
    val campgroundId: Int?,
    val stops: List<Place> = emptyList(),
    val outing: Boolean = false,
    /** Leaves from the plan's public start point (its first drive), or ends at it (the drive home). */
    val fromStart: Boolean = false,
    val toEnd: Boolean = false,
)

class Snapshot(
    val roadside: List<Place>,
    val camps: List<Place>,
    val legs: List<Leg>,
    val generated: String,
    /**
     * Plan points that stand for somewhere private: each plan's starting point (its
     * public route anchor, a few km from home) and every stop that isn't a campground
     * (a relative's house, a motel). The car's own position is never sent anywhere
     * near one of these (see Detour).
     */
    val guard: List<DoubleArray> = emptyList(),
) {
    val campById: Map<Int, Place> = camps.associateBy { it.id }
}

/** Saved setup (site address + this phone's key) and the last download's ETag. */
class Prefs(context: Context) {
    private val sp = context.getSharedPreferences("ekko", Context.MODE_PRIVATE)
    var server: String?
        get() = sp.getString("server", null)
        set(v) = sp.edit().putString("server", v).apply()
    var key: String?
        get() = sp.getString("key", null)
        set(v) = sp.edit().putString("key", v).apply()
    var etag: String?
        get() = sp.getString("etag", null)
        set(v) = sp.edit().putString("etag", v).apply()
    var fetchedAt: Long
        get() = sp.getLong("fetchedAt", 0L)
        set(v) = sp.edit().putLong("fetchedAt", v).apply()
    /** Phone screen only: "default" (the phone's map-link app), "ask", "gmaps" or "waze". */
    var navApp: String
        get() = sp.getString("navApp", "default") ?: "default"
        set(v) = sp.edit().putString("navApp", v).apply()
    val configured: Boolean get() = !server.isNullOrBlank() && !key.isNullOrBlank()
}

/**
 * The site's /api/car/data, kept as a file so the app works in dead zones.
 * Everything here is called off the main thread.
 */
object DataStore {
    @Volatile var snapshot: Snapshot? = null
        private set

    private fun file(context: Context) = File(context.filesDir, "car_data.json")

    /** Parse the saved copy, if there is one and nothing is loaded yet. */
    fun loadCached(context: Context): Snapshot? {
        snapshot?.let { return it }
        val f = file(context)
        if (!f.exists()) return null
        return try {
            parse(f.readText()).also { snapshot = it }
        } catch (e: Exception) {
            null
        }
    }

    /**
     * Download a fresh copy unless the site says nothing changed (304).
     * Returns a short status line for the phone screen.
     */
    fun refresh(context: Context): String {
        val prefs = Prefs(context)
        if (!prefs.configured) return "Not set up: open the setup link from the site's Users page."
        val url = URL(prefs.server!!.trimEnd('/') + "/api/car/data")
        val conn = url.openConnection() as HttpURLConnection
        return try {
            conn.connectTimeout = 15000
            conn.readTimeout = 60000
            conn.setRequestProperty("Authorization", "Bearer " + prefs.key)
            if (file(context).exists()) prefs.etag?.let { conn.setRequestProperty("If-None-Match", it) }
            when (val code = conn.responseCode) {
                304 -> {
                    prefs.fetchedAt = System.currentTimeMillis()
                    loadCached(context)
                    "Up to date."
                }
                200 -> {
                    val text = conn.inputStream.bufferedReader().use { it.readText() }
                    val snap = parse(text)
                    file(context).writeText(text)
                    prefs.etag = conn.getHeaderField("ETag")
                    prefs.fetchedAt = System.currentTimeMillis()
                    snapshot = snap
                    "Downloaded ${snap.roadside.size} stops, ${snap.camps.size} campgrounds."
                }
                401 -> "The site refused this phone's key: create a new one on the Users page."
                else -> "The site answered $code."
            }
        } catch (e: Exception) {
            "No connection (${e.javaClass.simpleName}); using the saved copy."
        } finally {
            conn.disconnect()
        }
    }

    private fun point(a: JSONArray?): DoubleArray? =
        if (a == null || a.length() < 2) null else doubleArrayOf(a.getDouble(0), a.getDouble(1))

    private val NOMINAL = mapOf("N" to 0.0, "E" to 90.0, "S" to 180.0, "W" to 270.0)

    fun parse(text: String): Snapshot {
        val root = JSONObject(text)
        val roadside = ArrayList<Place>()
        root.optJSONArray("roadside")?.let { arr ->
            for (i in 0 until arr.length()) {
                val o = arr.getJSONObject(i)
                if (o.isNull("lat") || o.isNull("lng")) continue
                val where = listOf(o.optString("town", ""), o.optString("state", ""))
                    .filter { it.isNotBlank() && it != "null" }.joinToString(", ")
                val kind = if (o.optBoolean("visitor_center")) "Welcome center" else "Roadside stop"
                val side = if (o.isNull("direction")) null else o.optString("direction").takeIf { it in NOMINAL }
                val serves = if (side == null) null
                    else if (o.isNull("bearing")) NOMINAL[side] else o.optDouble("bearing", NOMINAL[side]!!)
                roadside.add(Place(o.getInt("id"), o.getString("name"), o.getDouble("lat"),
                    o.getDouble("lng"), false, listOf(kind, where).filter { it.isNotBlank() }.joinToString(" · "),
                    side = side, serves = serves))
            }
        }
        val camps = ArrayList<Place>()
        root.optJSONArray("campgrounds")?.let { arr ->
            for (i in 0 until arr.length()) {
                val o = arr.getJSONObject(i)
                val bits = ArrayList<String>()
                if (o.has("rate")) bits.add((if (o.optBoolean("cad")) "C$" else "$") + o.get("rate").toString())
                o.optString("waterfront", "").takeIf { it.isNotBlank() && it != "not waterfront" }?.let { bits.add(it) }
                val hook = buildString {
                    if (o.optBoolean("water")) append("W")
                    if (o.optBoolean("electric")) { if (isNotEmpty()) append("/"); append("E") }
                    if (o.optBoolean("sewer")) { if (isNotEmpty()) append("/"); append("S") }
                }
                if (hook.isNotEmpty()) bits.add(hook)
                camps.add(Place(o.getInt("id"), o.getString("name"), o.getDouble("lat"), o.getDouble("lng"),
                    true, bits.joinToString(" · "), o.optBoolean("closed")))
            }
        }
        val legs = ArrayList<Leg>()
        val guard = ArrayList<DoubleArray>()
        val campIds = camps.mapTo(HashSet()) { it.id }
        root.optJSONArray("plans")?.let { plans ->
            for (p in 0 until plans.length()) {
                val ls = plans.getJSONObject(p).optJSONArray("legs") ?: continue
                for (i in 0 until ls.length()) {
                    val o = ls.getJSONObject(i)
                    val to = point(o.optJSONArray("to")) ?: continue
                    if (i == 0) point(o.optJSONArray("from"))?.let(guard::add)
                    if (o.isNull("campground_id") || o.optInt("campground_id") !in campIds) guard.add(to)
                    val via = ArrayList<DoubleArray>()
                    o.optJSONArray("via")?.let { v -> for (j in 0 until v.length()) point(v.getJSONArray(j))?.let(via::add) }
                    val stops = ArrayList<Place>()
                    o.optJSONArray("stops")?.let { arr ->
                        for (j in 0 until arr.length()) {
                            val st = arr.getJSONObject(j)
                            if (st.isNull("lat") || st.isNull("lng")) continue
                            val mins = if (st.isNull("minutes")) 0 else st.optInt("minutes")
                            val stay = when {
                                mins <= 0 -> null
                                mins < 60 -> "$mins min there"
                                mins % 60 == 0 -> "${mins / 60} h there"
                                else -> "${mins / 60} h ${mins % 60} min there"
                            }
                            val note = if (st.isNull("note")) null else st.optString("note").lineSequence().first().take(60)
                            // Negative ids: never a campground's, so "Tonight" can't match one.
                            stops.add(Place(-(legs.size * 100 + j + 1), st.optString("name", "Stop"),
                                st.getDouble("lat"), st.getDouble("lng"), false,
                                listOfNotNull("Planned stop", stay, note).joinToString(" · "), planned = true))
                        }
                    }
                    legs.add(Leg(o.optString("date"), if (o.isNull("day")) null else o.optInt("day"),
                        point(o.optJSONArray("from")), via, to, o.optString("name"),
                        if (o.isNull("campground_id")) null else o.optInt("campground_id"),
                        stops, o.optBoolean("outing"),
                        fromStart = i == 0 && !o.isNull("from"),
                        toEnd = o.optString("name") == "Home" && o.isNull("campground_id") && !o.optBoolean("outing")))
                }
            }
        }
        return Snapshot(roadside, camps, legs, root.optString("generated"), guard)
    }
}
