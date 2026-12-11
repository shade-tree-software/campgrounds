package com.ekko.auto

import android.Manifest
import android.annotation.SuppressLint
import android.content.Intent
import android.content.pm.PackageManager
import android.location.Location
import android.location.LocationListener
import android.location.LocationManager
import android.net.Uri
import android.os.Handler
import android.os.Looper
import androidx.car.app.CarAppService
import androidx.car.app.CarContext
import androidx.car.app.Screen
import androidx.car.app.Session
import androidx.car.app.constraints.ConstraintManager
import androidx.car.app.model.Action
import androidx.car.app.model.ActionStrip
import androidx.car.app.model.CarIcon
import androidx.car.app.model.ItemList
import androidx.car.app.model.ListTemplate
import androidx.car.app.model.MessageTemplate
import androidx.car.app.model.Row
import androidx.car.app.model.Template
import androidx.car.app.validation.HostValidator
import androidx.core.content.ContextCompat
import androidx.core.graphics.drawable.IconCompat
import androidx.lifecycle.DefaultLifecycleObserver
import androidx.lifecycle.LifecycleOwner
import java.time.LocalDate
import java.util.concurrent.Executors

class StopsCarAppService : CarAppService() {
    // Sideloaded for one family's phones: any Android Auto host may connect.
    override fun createHostValidator(): HostValidator = HostValidator.ALLOW_ALL_HOSTS_VALIDATOR

    override fun onCreateSession(): Session = StopsSession()
}

class StopsSession : Session() {
    override fun onCreateScreen(intent: Intent): Screen = StopsScreen(carContext)
}

/**
 * The one car screen: a list of the next stops. Each row hands its place to the
 * car's navigation app. The row count stays fixed (padded with information rows)
 * so the host treats a new location as a refresh of the same list, not a new
 * screen; Android Auto limits how many new screens an app may push.
 */
class StopsScreen(carContext: CarContext) : Screen(carContext), DefaultLifecycleObserver {
    private val io = Executors.newSingleThreadExecutor()
    private val main = Handler(Looper.getMainLooper())
    private val travel = Travel()
    private var here: Location? = null
    private var lastRanked: Location? = null
    private var reverse = false
    private var status: String? = null
    private var plan: Ranker.PlanState? = null
    private var planKey: String? = null
    private var loading = true

    private val rows: Int by lazy {
        try {
            carContext.getCarService(ConstraintManager::class.java)
                .getContentLimit(ConstraintManager.CONTENT_LIMIT_TYPE_LIST).coerceIn(3, 6)
        } catch (e: Exception) { 6 }
    }

    // Every method spelled out: before Android 11 the platform interface had no
    // default bodies, and a lambda would crash when a provider turns on or off.
    private val listener = object : LocationListener {
        override fun onLocationChanged(location: Location) = onLocation(location)
        override fun onProviderEnabled(provider: String) {}
        override fun onProviderDisabled(provider: String) {}
        @Deprecated("Platform callback, unused")
        override fun onStatusChanged(provider: String?, status: Int, extras: android.os.Bundle?) {}
    }

    init { lifecycle.addObserver(this) }

    private fun hasLocation() = ContextCompat.checkSelfPermission(
        carContext, Manifest.permission.ACCESS_FINE_LOCATION) == PackageManager.PERMISSION_GRANTED

    @SuppressLint("MissingPermission")
    override fun onStart(owner: LifecycleOwner) {
        if (hasLocation()) {
            val lm = carContext.getSystemService(LocationManager::class.java)
            for (provider in listOf(LocationManager.GPS_PROVIDER, LocationManager.NETWORK_PROVIDER)) {
                try {
                    lm.requestLocationUpdates(provider, 4000L, 20f, listener, Looper.getMainLooper())
                    lm.getLastKnownLocation(provider)?.let { if (here == null) here = it }
                } catch (e: Exception) { /* provider off */ }
            }
        }
        io.execute {
            // An exception on this thread would kill the whole app, car screen included.
            try {
                DataStore.loadCached(carContext)
                val prefs = Prefs(carContext)
                // Refresh on start when the copy is over an hour old; the saved copy serves meanwhile.
                if (System.currentTimeMillis() - prefs.fetchedAt > 3600_000L) status = DataStore.refresh(carContext)
                loadPlan()
            } catch (e: Exception) { status = "Could not load stops: " + (e.message ?: e.javaClass.simpleName) }
            main.post { loading = false; invalidate() }
        }
    }

    override fun onStop(owner: LifecycleOwner) {
        try { carContext.getSystemService(LocationManager::class.java).removeUpdates(listener) } catch (e: Exception) {}
    }

    override fun onDestroy(owner: LifecycleOwner) { io.shutdown() }

    /** Today's plan leg and its road line, measured against the stops once. */
    private fun loadPlan() {
        val snap = DataStore.snapshot ?: return
        val leg = snap.legs.firstOrNull { it.date == LocalDate.now().toString() }
        if (leg == null) { plan = null; planKey = null; return }
        val key = leg.date + leg.name
        if (key == planKey && plan != null) return
        val route = Route.forLeg(carContext, leg)
        plan = route?.let {
            Ranker.PlanState(leg, it, it.near(snap.roadside, 3 * 1609.344), it.near(snap.camps, 5 * 1609.344))
        }
        planKey = key
    }

    private fun onLocation(loc: Location) {
        if (here != null && loc.accuracy > 200 && loc.provider == LocationManager.NETWORK_PROVIDER &&
            here!!.provider == LocationManager.GPS_PROVIDER) return
        here = loc
        travel.add(loc)
        // Redraw after ~400 m of movement; a fresh list every fix would be churn.
        val moved = lastRanked?.distanceTo(loc) ?: Float.MAX_VALUE
        if (moved > 400f) invalidate()
    }

    private fun navigate(p: Place) {
        val uri = Uri.parse("geo:0,0?q=${p.lat},${p.lng}(${Uri.encode(p.name)})")
        try {
            carContext.startCarApp(Intent(CarContext.ACTION_NAVIGATE, uri))
        } catch (e: Exception) {
            status = "No navigation app answered."
            invalidate()
        }
    }

    override fun onGetTemplate(): Template {
        if (!Prefs(carContext).configured) return message(
            "Open EKKO Stops on the phone and use the setup link from the site's Users page.")
        if (!hasLocation()) return message("Open EKKO Stops on the phone and allow location.")
        val snap = DataStore.snapshot
        val loc = here
        // A list template's action strip allows two actions but only ONE with a
        // text title (the library throws otherwise, which the car shows as an
        // "unexpected error"), so Refresh is an icon.
        val actions = ActionStrip.Builder()
            .addAction(Action.Builder().setTitle(if (reverse) "Ahead" else "Reverse").setOnClickListener {
                reverse = !reverse; invalidate()
            }.build())
            .addAction(Action.Builder().setIcon(
                CarIcon.Builder(IconCompat.createWithResource(carContext, R.drawable.ic_refresh)).build()
            ).setOnClickListener {
                loading = true; invalidate()
                io.execute {
                    try {
                        status = DataStore.refresh(carContext)
                        planKey = null
                        loadPlan()
                    } catch (e: Exception) { status = "Could not refresh: " + (e.message ?: e.javaClass.simpleName) }
                    main.post { loading = false; invalidate() }
                }
            }.build())
            .build()
        val builder = ListTemplate.Builder().setHeaderAction(Action.APP_ICON).setActionStrip(actions)
        if (loading || snap == null || loc == null) {
            if (!loading && snap == null) return message(status ?: "No data yet: connect to the internet and tap Refresh on the phone.")
            return builder.setTitle("Next stops").setLoading(true).build()
        }
        lastRanked = loc
        val result = Ranker.rank(snap, loc.latitude, loc.longitude, travel.bearing(), reverse, plan, rows)
        val list = ItemList.Builder()
        for (e in result.entries) {
            val row = Row.Builder().setTitle(e.title).addText(e.text)
            e.place?.let { p -> row.setOnClickListener { navigate(p) } }
            list.addItem(row.build())
        }
        return builder.setTitle("Next stops · " + result.mode).setSingleList(list.build()).build()
    }

    private fun message(text: String): Template =
        MessageTemplate.Builder(text).setTitle("EKKO Stops").setHeaderAction(Action.APP_ICON).build()
}
