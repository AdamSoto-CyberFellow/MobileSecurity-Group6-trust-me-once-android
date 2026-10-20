package com.group6.evildemo

import android.content.ActivityNotFoundException
import android.content.Intent
import android.net.Uri
import android.os.Bundle
import android.widget.Button
import android.widget.LinearLayout
import android.widget.ScrollView
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.group6.evildemo.util.EvilLog

/**
 * Attacker console. One button per crafted payload. Every payload is delivered
 * as an IMPLICIT intent (ACTION_VIEW with a URI and no target package), so the
 * operating system — not the attacker — chooses the handler. That is exactly the
 * routing question the experiments measure.
 */
class EvilActivity : AppCompatActivity() {

    private lateinit var log: TextView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(48, 48, 48, 48)
        }
        root.addView(TextView(this).apply {
            text = "EvilDemo — adversary console\nFires implicit intents at BankDemo."
            textSize = 16f
            setPadding(0, 0, 0, 24)
        })

        Payloads.all.forEach { (label, uri) ->
            root.addView(Button(this).apply {
                text = label
                setOnClickListener { fire(uri) }
            })
        }

        log = TextView(this).apply {
            setPadding(0, 24, 0, 0)
            text = "Delivery log:\n"
        }
        root.addView(log)

        setContentView(ScrollView(this).apply { addView(root) })
    }

    private fun fire(uriString: String) {
        val uri = Uri.parse(uriString)
        // Implicit: no setPackage / no setClassName. The OS resolves the handler.
        val intent = Intent(Intent.ACTION_VIEW, uri).apply {
            addCategory(Intent.CATEGORY_BROWSABLE)
            flags = Intent.FLAG_ACTIVITY_NEW_TASK
        }
        try {
            startActivity(intent)
            EvilLog.sent(uriString)
            append("SENT  $uriString")
        } catch (e: ActivityNotFoundException) {
            EvilLog.failed(uriString, e.message ?: "no_handler")
            append("NO HANDLER  $uriString")
        }
    }

    private fun append(line: String) {
        log.append("\n$line")
    }
}
