package com.group6.bankdemo.ui

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.group6.bankdemo.BuildConfig
import com.group6.bankdemo.R
import com.group6.bankdemo.data.Bank
import com.group6.bankdemo.data.Session
import com.group6.bankdemo.util.SecurityLog

/** Launcher. Simulated login/logout plus a way into the account screens. */
class LoginActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_login)
        render()

        findViewById<Button>(R.id.btn_login).setOnClickListener {
            Session.login(Bank.DEMO_USER)
            SecurityLog.info("login user=${Bank.DEMO_USER}")
            render()
        }
        findViewById<Button>(R.id.btn_logout).setOnClickListener {
            SecurityLog.info("logout user=${Session.currentUser}")
            Session.logout()
            render()
        }
        findViewById<Button>(R.id.btn_accounts).setOnClickListener {
            startActivity(Intent(this, AccountsActivity::class.java))
        }
    }

    override fun onResume() {
        super.onResume()
        render()
    }

    private fun render() {
        val state = if (Session.isLoggedIn) "Signed in as ${Session.currentUser}" else "Signed out"
        findViewById<TextView>(R.id.status_text).text =
            "Flavor: ${BuildConfig.LINK_MODE}\nHardened: ${BuildConfig.HARDENED}\n\n$state"
        findViewById<Button>(R.id.btn_accounts).isEnabled = Session.isLoggedIn
    }
}
