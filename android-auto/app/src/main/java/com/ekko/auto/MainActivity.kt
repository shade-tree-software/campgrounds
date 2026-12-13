package com.ekko.auto

import android.Manifest
import android.annotation.SuppressLint
import android.app.Activity
import android.app.AlertDialog
import android.content.ActivityNotFoundException
import android.content.Intent
import android.content.pm.PackageManager
import android.graphics.Typeface
import android.location.Location
import android.location.LocationListener
import android.location.LocationManager
import android.net.Uri
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.util.TypedValue
import android.view.View
import android.view.WindowManager
import android.widget.Button
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView
import java.text.DateFormat
import java.util.Date
import java.util.concurrent.Executors

/**
 * The phone screen. With no Android Auto in the car, the same list the car
 * screen shows: the next roadside stops, tonight's planned campground and a
 * couple of others within about two hours, picked by Ranker exactly as the car
 * screen picks them. Tap a stop to open it in the navigation app. The screen
 * stays on while the app is in front; the app does nothing in the background.
 *
 * Also the setup screen: the ekkoauto://pair link from the site's Users page
 * lands here, and the location permission is asked for here.
 */
class MainActivity : Activity() {
    private val io = Executors.newSingleThreadExecutor()
    private val main = Handler(Looper.getMainLooper())
    private val travel = Travel()
    private var here: Location? = null
    private var lastRanked: Location? = null
    private var reverse = false
    private val plans = PlanPicker()
    private val detour = Detour()
    private val periodic = Runnable { refresh(quiet = true) }
    // An unrouted plan leg is tried again every two minutes while the screen is up.
    private val retryTick = object : Runnable {
        override fun run() {
            plans.retryIfMissed(applicationContext, io) { main.post { draw() } }
            main.postDelayed(this, 2 * 60 * 1000L)
        }
    }
    private var busy = false
    private var status: String? = null

    private lateinit var title: TextView
    private lateinit var statusView: TextView
    private lateinit var list: LinearLayout
    private lateinit var reverseBtn: Button
    private lateinit var info: TextView
    private lateinit var navBtn: Button
    private lateinit var homeBtn: Button

    private val listener = object : LocationListener {
        override fun onLocationChanged(location: Location) = onLocation(location)
        override fun onProviderEnabled(provider: String) {}
        override fun onProviderDisabled(provider: String) {}
        @Deprecated("Platform callback, unused")
        override fun onStatusChanged(provider: String?, status: Int, extras: Bundle?) {}
    }

    private fun dp(v: Int) = (v * resources.displayMetrics.density).toInt()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(16), dp(20), dp(16), dp(8))
        }
        title = TextView(this).apply { textSize = 24f; setTypeface(typeface, Typeface.BOLD); text = "EKKO Stops" }
        root.addView(title)
        statusView = TextView(this).apply { textSize = 15f; setPadding(0, dp(4), 0, dp(8)) }
        root.addView(statusView)
        val buttons = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        reverseBtn = Button(this).apply {
            text = "Reverse"; textSize = 18f
            setOnClickListener { reverse = !reverse; text = if (reverse) "Ahead" else "Reverse"; draw() }
        }
        val refreshBtn = Button(this).apply { text = "Refresh"; textSize = 18f; setOnClickListener { refresh() } }
        val weight = LinearLayout.LayoutParams(0, dp(64), 1f)
        buttons.addView(reverseBtn, weight)
        buttons.addView(refreshBtn, LinearLayout.LayoutParams(0, dp(64), 1f))
        root.addView(buttons)
        navBtn = Button(this).apply { textSize = 16f; setOnClickListener { pickNavApp() } }
        root.addView(navBtn, LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, dp(52)))
        showNavApp()
        homeBtn = Button(this).apply { textSize = 16f; setOnClickListener { homeTapped() } }
        root.addView(homeBtn, LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, dp(52)))
        showHome()
        list = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL; setPadding(0, dp(8), 0, dp(8)) }
        info = TextView(this).apply { textSize = 13f; setPadding(0, dp(16), 0, dp(16)); alpha = 0.7f }
        val body = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
        body.addView(list)
        body.addView(info)
        root.addView(ScrollView(this).apply { addView(body) },
            LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, 0, 1f))
        setContentView(root)
        handle(intent)
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        handle(intent)
    }

    override fun onStart() {
        super.onStart()
        startLocation()
        busy = true
        draw()
        io.execute {
            try {
                DataStore.loadCached(applicationContext)
                plans.load(applicationContext)
            } catch (e: Exception) { status = "Could not load stops: " + (e.message ?: e.javaClass.simpleName) }
            main.post { busy = false; draw() }
        }
        // Check the site on every return to the screen and every half hour while
        // it stays up (an unchanged check is a cheap 304); the saved copy shows meanwhile.
        refresh(quiet = true)
        main.removeCallbacks(retryTick)
        main.postDelayed(retryTick, 2 * 60 * 1000L)
    }

    override fun onResume() {
        super.onResume()
        window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
    }

    override fun onPause() {
        super.onPause()
        window.clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
    }

    override fun onStop() {
        super.onStop()
        main.removeCallbacks(periodic)
        main.removeCallbacks(retryTick)
        try { getSystemService(LocationManager::class.java).removeUpdates(listener) } catch (e: Exception) {}
    }

    override fun onDestroy() {
        super.onDestroy()
        io.shutdown()
    }

    private fun hasLocation() =
        checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) == PackageManager.PERMISSION_GRANTED

    @SuppressLint("MissingPermission")
    private fun startLocation() {
        if (!hasLocation()) return
        val lm = getSystemService(LocationManager::class.java)
        for (provider in listOf(LocationManager.GPS_PROVIDER, LocationManager.NETWORK_PROVIDER)) {
            try {
                lm.requestLocationUpdates(provider, 4000L, 20f, listener, Looper.getMainLooper())
                lm.getLastKnownLocation(provider)?.let { if (here == null) here = it }
            } catch (e: Exception) { /* provider off */ }
        }
    }

    private fun handle(intent: Intent?) {
        val data: Uri? = intent?.data
        if (data != null && data.scheme == "ekkoauto" && data.host == "pair") {
            val server = data.getQueryParameter("server")
            val key = data.getQueryParameter("key")
            if (server != null && key != null && (server.startsWith("https://") || server.startsWith("http://"))) {
                val prefs = Prefs(this)
                prefs.server = server
                prefs.key = key
                prefs.etag = null
                status = "Paired with $server."
                refresh()
            } else {
                status = "That setup link is incomplete. Copy it again from the Users page."
                draw()
            }
        }
        if (!hasLocation()) {
            requestPermissions(arrayOf(Manifest.permission.ACCESS_FINE_LOCATION,
                Manifest.permission.ACCESS_COARSE_LOCATION), 1)
        }
    }

    override fun onRequestPermissionsResult(requestCode: Int, permissions: Array<out String>, grantResults: IntArray) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults)
        startLocation()
        draw()
    }

    /** `quiet`: the automatic check, which keeps the list showing while it runs. */
    private fun refresh(quiet: Boolean = false) {
        main.removeCallbacks(periodic)
        main.postDelayed(periodic, REFRESH_EVERY_MS)
        if (!Prefs(this).configured) { draw(); return }
        if (!quiet) {
            busy = true
            status = "Downloading…"
            draw()
        }
        io.execute {
            try {
                status = DataStore.refresh(applicationContext)
                plans.load(applicationContext, force = !quiet)
            } catch (e: Exception) { status = "Could not refresh: " + (e.message ?: e.javaClass.simpleName) }
            main.post { busy = false; draw() }
        }
    }

    private fun onLocation(loc: Location) {
        val prev = here
        if (prev != null && loc.accuracy > 200 && loc.provider == LocationManager.NETWORK_PROVIDER &&
            prev.provider == LocationManager.GPS_PROVIDER) return
        here = loc
        travel.add(loc)
        // Re-rank after ~400 m of movement, as the car screen does.
        val moved = lastRanked?.distanceTo(loc) ?: Float.MAX_VALUE
        if (moved > 400f) draw()
    }

    private fun showHome() {
        homeBtn.text = if (Home.get(this) == null) "Set home here" else "Home saved · Forget home"
    }

    /**
     * Save where the phone is as home, or forget it (AWH 2026-12-13). Kept on this
     * phone only; see Home. Plans are re-joined to it right away.
     */
    private fun homeTapped() {
        if (Home.get(this) != null) {
            AlertDialog.Builder(this).setTitle("Forget home?")
                .setMessage("The Home row and the plan drives' last stretch to the house go away until you set it again.")
                .setPositiveButton("Forget") { _, _ -> Home.clear(this); homeChanged() }
                .setNegativeButton("Cancel", null).show()
            return
        }
        val loc = here
        if (loc == null || loc.accuracy > 100) {
            status = "Waiting for an accurate location fix before saving home."
            draw(); return
        }
        AlertDialog.Builder(this).setTitle("Set home here?")
            .setMessage("Saves where this phone is now as home. It stays on this phone and is never sent anywhere.")
            .setPositiveButton("Save") { _, _ -> Home.set(this, loc.latitude, loc.longitude); homeChanged() }
            .setNegativeButton("Cancel", null).show()
    }

    private fun homeChanged() {
        showHome()
        io.execute {
            try { plans.load(applicationContext) } catch (e: Exception) {}
            main.post { draw() }
        }
    }

    private fun showNavApp() {
        navBtn.text = "Navigate with: " + NAV_LABELS[NAV_KEYS.indexOf(Prefs(this).navApp).coerceAtLeast(0)]
    }

    private fun pickNavApp() {
        val current = NAV_KEYS.indexOf(Prefs(this).navApp).coerceAtLeast(0)
        AlertDialog.Builder(this).setTitle("Navigate with")
            .setSingleChoiceItems(NAV_LABELS, current) { d, which ->
                Prefs(this).navApp = NAV_KEYS[which]; showNavApp(); d.dismiss()
            }.show()
    }

    /**
     * Open a stop in the chosen app. Google Maps and Waze get links that start
     * turn-by-turn directions straight away; "default" sends a plain map link to
     * whatever app the phone uses for those, and "ask" shows the chooser each time.
     */
    private fun navigate(p: Place) {
        val geo = Intent(Intent.ACTION_VIEW,
            Uri.parse("geo:${p.lat},${p.lng}?q=${p.lat},${p.lng}(${Uri.encode(p.name)})"))
        val intent = when (Prefs(this).navApp) {
            "gmaps" -> Intent(Intent.ACTION_VIEW, Uri.parse("google.navigation:q=${p.lat},${p.lng}"))
                .setPackage("com.google.android.apps.maps")
            "waze" -> Intent(Intent.ACTION_VIEW, Uri.parse("https://waze.com/ul?ll=${p.lat},${p.lng}&navigate=yes"))
                .setPackage("com.waze")
            "ask" -> Intent.createChooser(geo, "Navigate with")
            else -> geo
        }
        try {
            startActivity(intent)
        } catch (e: ActivityNotFoundException) {
            // The chosen app isn't installed: fall back to the phone's own choice.
            try {
                startActivity(geo)
                status = "That navigation app isn't installed; used the phone's default."
            } catch (e2: ActivityNotFoundException) {
                status = "No navigation app is installed."
            }
            draw()
        }
    }

    private fun row(entry: Entry): View {
        val box = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(12), dp(14), dp(12), dp(14))
            val tv = TypedValue()
            theme.resolveAttribute(android.R.attr.selectableItemBackground, tv, true)
            setBackgroundResource(tv.resourceId)
        }
        box.addView(TextView(this).apply {
            text = entry.title; textSize = 21f; setTypeface(typeface, Typeface.BOLD)
        })
        box.addView(TextView(this).apply { text = entry.text; textSize = 17f; setPadding(0, dp(2), 0, 0) })
        entry.place?.let { p -> box.isClickable = true; box.setOnClickListener { navigate(p) } }
        return box
    }

    private fun divider(): View = View(this).apply {
        setBackgroundColor(0x33888888)
        layoutParams = LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, dp(1))
    }

    private fun message(text: String) {
        list.addView(TextView(this).apply { this.text = text; textSize = 18f; setPadding(0, dp(12), 0, dp(12)) })
    }

    private fun draw() {
        val prefs = Prefs(this)
        val snap = DataStore.snapshot
        val loc = here
        list.removeAllViews()
        statusView.text = status ?: ""
        title.text = "EKKO Stops"
        when {
            !prefs.configured -> message("Not set up yet. On the site, open Users → Car App Keys → Copy Setup Link, and open that link on this phone.")
            !hasLocation() -> message("Allow location so EKKO Stops can tell which stops are ahead.")
            snap == null -> message(if (busy) "Loading…" else "No data yet: connect to the internet and tap Refresh.")
            loc == null -> message("Waiting for a location fix…")
            else -> {
                lastRanked = loc
                val heading = travel.bearing()
                val plan = plans.pick(loc.latitude, loc.longitude, heading)
                val det = detour.get(snap, plan, loc.latitude, loc.longitude, heading, io) { main.post { draw() } }
                Visited.note(this@MainActivity, plan, loc.latitude, loc.longitude, heading, reverse)
                val result = Ranker.rank(snap, loc.latitude, loc.longitude, heading, reverse, plan, PHONE_ROWS, det, Home.get(this@MainActivity))
                title.text = "Next stops · " + result.mode
                // Until today's plan line has loaded the list isn't the plan's (AWH 2026-12-13).
                if (plan == null && plans.loading) statusView.text = "Loading today's plan…"
                val real = result.entries.filter { it.place != null }
                val shown = if (real.isEmpty()) result.entries.take(1) else real
                shown.forEachIndexed { i, e ->
                    if (i > 0) list.addView(divider())
                    list.addView(row(e))
                }
            }
        }
        info.text = buildString {
            if (prefs.configured) append("Site: ${prefs.server}\n")
            if (prefs.fetchedAt > 0) append("Data checked: ${DateFormat.getDateTimeInstance().format(Date(prefs.fetchedAt))}\n")
            if (snap != null) append("${snap.roadside.size} roadside stops, ${snap.camps.size} campgrounds, ${snap.legs.size} plan days saved\n")
            // The build number is the GitHub run that made this APK (versionName 0.1.<run>),
            // the same number in the release's file name (AWH 2026-12-13).
            try { append("App build ${packageManager.getPackageInfo(packageName, 0).versionName?.substringAfterLast('.')}\n") }
            catch (e: Exception) {}
            append("Keep this screen open while driving; it stays on and updates as you go. With Android Auto, the same list is on the car screen.")
        }
    }

    companion object {
        // Five roadside stops plus tonight's campground and two others.
        private const val PHONE_ROWS = 8
        private val NAV_KEYS = arrayOf("default", "ask", "gmaps", "waze")
        private val NAV_LABELS = arrayOf("Phone's default", "Ask each time", "Google Maps", "Waze")
    }
}
