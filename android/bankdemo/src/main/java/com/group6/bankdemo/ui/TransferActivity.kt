package com.group6.bankdemo.ui

import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.group6.bankdemo.R
import com.group6.bankdemo.data.Bank
import com.group6.bankdemo.data.Session
import com.group6.bankdemo.security.RequestGuard
import com.group6.bankdemo.util.SecurityLog

/**
 * The legitimate in-app transfer path. Used to confirm that the hardened
 * controls preserve intended functionality: a signed-in owner can still move
 * money normally.
 */
class TransferActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_transfer)

        findViewById<Button>(R.id.btn_do_transfer).setOnClickListener {
            val user = Session.currentUser
            val result = findViewById<TextView>(R.id.transfer_result)
            if (user == null) {
                result.text = "Sign in first."
                return@setOnClickListener
            }
            val to = findViewById<EditText>(R.id.input_to).text.toString().trim()
            val amount = findViewById<EditText>(R.id.input_amount).text.toString().trim().toLongOrNull()
            if (to.isEmpty() || amount == null || amount <= 0) {
                result.text = "Enter a destination account and a positive amount."
                return@setOnClickListener
            }
            val source = Bank.find(RequestGuard.SOURCE_ACCOUNT)
            if (source == null || source.owner != user) {
                result.text = "You do not own the source account."
                return@setOnClickListener
            }
            val ok = Bank.transfer(RequestGuard.SOURCE_ACCOUNT, to, amount * 100)
            SecurityLog.action(ok, "in_app_transfer ${RequestGuard.SOURCE_ACCOUNT}->$to \$$amount by=$user")
            result.text = if (ok) {
                val bal = Bank.find(RequestGuard.SOURCE_ACCOUNT)?.balanceCents ?: 0
                "Sent \$$amount to $to. New balance: \$${bal / 100}."
            } else {
                "Transfer failed: unknown destination or insufficient funds."
            }
        }
    }
}
