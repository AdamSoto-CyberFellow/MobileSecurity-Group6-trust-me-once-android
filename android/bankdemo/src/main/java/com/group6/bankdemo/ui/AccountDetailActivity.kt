package com.group6.bankdemo.ui

import android.os.Bundle
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.group6.bankdemo.R
import com.group6.bankdemo.data.Bank
import com.group6.bankdemo.data.Session
import com.group6.bankdemo.security.RequestGuard
import com.group6.bankdemo.util.SecurityLog

/** Protected read of the user's primary account. */
class AccountDetailActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_detail)
    }

    override fun onResume() {
        super.onResume()
        val user = Session.currentUser
        if (user == null) {
            finish()
            return
        }
        val account = Bank.find(RequestGuard.SOURCE_ACCOUNT)
        SecurityLog.action(true, "in_app_view ${account?.id} by=$user")
        findViewById<TextView>(R.id.detail_text).text = account?.let {
            "${it.displayName} (${it.id})\nOwner: ${it.owner}\nBalance: \$${it.balanceCents / 100}"
        } ?: "Account unavailable."
    }
}
