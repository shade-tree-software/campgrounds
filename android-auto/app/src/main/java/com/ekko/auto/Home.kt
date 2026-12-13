package com.ekko.auto

import android.content.Context

/**
 * Home, saved on this phone only (AWH 2026-12-13). The site never sends the home
 * address (a plan's drives start and end at its public start point), so the
 * phone screen's "Set home here" stores where the phone is, and "Forget home"
 * clears it. It is never sent anywhere: plan lines reach it with a straight
 * segment drawn on the phone (no OSRM request), and no new route is asked for
 * within 15 km of it.
 */
object Home {
    private const val PREFS = "ekko_home"
    @Volatile private var loaded = false
    @Volatile var point: DoubleArray? = null
        private set

    fun get(context: Context): DoubleArray? {
        if (!loaded) {
            val sp = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
            point = if (sp.contains("lat") && sp.contains("lng"))
                doubleArrayOf(sp.getString("lat", "0")!!.toDouble(), sp.getString("lng", "0")!!.toDouble()) else null
            loaded = true
        }
        return point
    }

    fun set(context: Context, lat: Double, lng: Double) {
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit()
            .putString("lat", lat.toString()).putString("lng", lng.toString()).apply()
        point = doubleArrayOf(lat, lng); loaded = true
    }

    fun clear(context: Context) {
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().clear().apply()
        point = null; loaded = true
    }

    /** The row's place: an id no campground or planned stop can have. */
    fun place(p: DoubleArray) = Place(Int.MIN_VALUE, "Home", p[0], p[1], false, "Saved on this phone")
}
