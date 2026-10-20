package com.group6.bankdemo.ui

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.group6.bankdemo.R
import com.group6.bankdemo.data.Bank
import com.group6.bankdemo.data.Session

/** Lists the signed-in user's accounts. Requires a session. */
class AccountsActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_accounts)

        findViewById<Button>(R.id.btn_view_detail).setOnClickListener {
            startActivity(Intent(this, AccountDetailActivity::class.java))
        }
        findViewById<Button>(R.id.btn_transfer).setOnClickListener {
            startActivity(Intent(this, TransferActivity::class.java))
        }
    }

    override fun onResume() {
        super.onResume()
        val user = Session.currentUser
        if (user == null) {
            finish()
            return
        }
        val owned = Bank.ownedBy(user).joinToString("\n") {
            "${it.displayName} (${it.id}) — \$${it.balanceCents / 100}"
        }
        findViewById<TextView>(R.id.accounts_text).text = "Accounts for $user:\n\n$owned"
    }
}
