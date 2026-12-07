package com.ekko.auto

import android.Manifest
import android.app.Activity
import android.content.Intent
import android.content.pm.PackageManager
import android.net.Uri
import android.os.Bundle
import android.view.Gravity
import android.widget.Button
import android.widget.LinearLayout
import android.widget.TextView
import java.text.DateFormat
import java.util.Date

/**
 * The phone side: pairing (the ekkoauto://pair link from the site's Users page),
 * the location permission the car screen needs, and a manual refresh. Everything
 * else happens on the car screen.
 */
class MainActivity : Activity() {
    private lateinit var info: TextView
    private lateinit var status: TextView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val pad = (16 * resources.displayMetrics.density).toInt()
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(pad, pad * 2, pad, pad)
        }
        root.addView(TextView(this).apply { text = "EKKO Stops"; textSize = 24f })
        info = TextView(this).apply { textSize = 16f; setPadding(0, pad, 0, pad) }
        root.addView(info)
        root.addView(Button(this).apply {
            text = "Refresh data now"
            setOnClickListener { refresh() }
        })
        status = TextView(this).apply { textSize = 15f; setPadding(0, pad, 0, 0); gravity = Gravity.START }
        root.addView(status)
        setContentView(root)
        handle(intent)
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        handle(intent)
    }

    override fun onResume() {
        super.onResume()
        show()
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
                status.text = "Paired with $server."
                refresh()
            } else {
                status.text = "That setup link is incomplete. Copy it again from the Users page."
            }
        }
        if (checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) != PackageManager.PERMISSION_GRANTED) {
            requestPermissions(arrayOf(Manifest.permission.ACCESS_FINE_LOCATION,
                Manifest.permission.ACCESS_COARSE_LOCATION), 1)
        }
    }

    override fun onRequestPermissionsResult(requestCode: Int, permissions: Array<out String>, grantResults: IntArray) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults)
        show()
    }

    private fun refresh() {
        status.text = "Downloading…"
        Thread {
            val msg = DataStore.refresh(applicationContext)
            runOnUiThread { status.text = msg; show() }
        }.start()
    }

    private fun show() {
        val prefs = Prefs(this)
        val located = checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) == PackageManager.PERMISSION_GRANTED
        val snap = DataStore.snapshot
        info.text = buildString {
            append(if (prefs.configured) "Site: ${prefs.server}\n" else "Not paired yet: on the site, open Users → Car App Keys → Copy Setup Link, and open that link on this phone.\n")
            append(if (located) "Location: allowed\n" else "Location: not allowed (the car screen needs it)\n")
            if (prefs.fetchedAt > 0) append("Last checked: ${DateFormat.getDateTimeInstance().format(Date(prefs.fetchedAt))}\n")
            if (snap != null) append("Saved: ${snap.roadside.size} roadside stops, ${snap.camps.size} campgrounds, ${snap.legs.size} plan days\n")
            append("\nOn the car screen, EKKO Stops lists the next stops. Tap one to open it in your navigation app.")
        }
        if (snap == null) Thread { DataStore.loadCached(applicationContext); runOnUiThread { if (DataStore.snapshot != null) show() } }.start()
    }
}
