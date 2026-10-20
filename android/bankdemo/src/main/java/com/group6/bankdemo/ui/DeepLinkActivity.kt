package com.group6.bankdemo.ui

import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.group6.bankdemo.BuildConfig
import com.group6.bankdemo.R
import com.group6.bankdemo.data.Bank
import com.group6.bankdemo.data.Session
import com.group6.bankdemo.security.DeepLinkRequest
import com.group6.bankdemo.security.RequestGuard
import com.group6.bankdemo.util.SecurityLog

/**
 * The single external entry point for deep links.
 *
 * This is where the two security decisions the project studies are made
 * explicit:
 *
 *   Routing      - did this activity receive the link at all? (controlled by the
 *                  manifest intent filters, which differ per flavor)
 *   Authorization- should the requested action run? (controlled here, in code)
 *
 * The vulnerable flavors (customScheme, unverifiedWeb, verifiedLinks) run the
 * requested action with NO authorization. The hardened flavor routes every
 * request through RequestGuard first. Behavior is otherwise identical.
 *
 * Safe navigation: this activity only ever reads the inbound URI and acts on it
 * internally. It never re-dispatches the received intent to another component,
 * so it cannot be used as an intent-redirection trampoline.
 */
class DeepLinkActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_result)

        val uri = intent?.data
        SecurityLog.routing("DeepLinkActivity", uri?.toString())
        SecurityLog.info("referrer=${referrer?.toString() ?: "unknown"} hardened=${BuildConfig.HARDENED}")

        val outcome = when (val req = DeepLinkRequest.parse(uri)) {
            is DeepLinkRequest.Transfer -> handleTransfer(req)
            is DeepLinkRequest.ViewAccount -> handleViewAccount(req)
            is DeepLinkRequest.Unknown -> {
                SecurityLog.request("unknown_route=${req.route}")
                SecurityLog.decision(false, "unrecognized_route")
                "This link is not a recognized BankDemo action."
            }
        }

        findViewById<TextView>(R.id.result_text).text = outcome
        findViewById<Button>(R.id.open_app).setOnClickListener {
            startActivity(android.content.Intent(this, LoginActivity::class.java))
        }
    }

    private fun handleTransfer(req: DeepLinkRequest.Transfer): String {
        SecurityLog.request(
            "action=transfer to=${req.to} amount=${req.amountRaw} memo=${req.memo} " +
                "ts=${req.ts} nonce=${req.nonce} sig_present=${!req.sig.isNullOrBlank()}",
        )

        if (BuildConfig.HARDENED) {
            val now = System.currentTimeMillis() / 1000L
            val decision = RequestGuard.authorizeTransfer(req, now)
            SecurityLog.decision(decision.allowed, decision.reason)
            if (!decision.allowed) {
                return "Blocked: ${decision.reason}.\n\nThe hardened build rejected this " +
                    "transfer before touching any balance."
            }
            return executeTransfer(req)
        }

        // Vulnerable baseline: no authentication, ownership, or integrity checks.
        SecurityLog.decision(true, "no_app_layer_checks_vulnerable_baseline")
        return executeTransfer(req)
    }

    private fun executeTransfer(req: DeepLinkRequest.Transfer): String {
        val amount = req.amountDollars
        val dest = req.to
        if (amount == null || dest == null) {
            SecurityLog.action(false, "missing_params to=$dest amount=${req.amountRaw}")
            return "Transfer not executed: missing or invalid parameters."
        }
        val ok = Bank.transfer(RequestGuard.SOURCE_ACCOUNT, dest, amount * 100)
        if (ok) {
            val loginState = if (Session.isLoggedIn) "logged_in=${Session.currentUser}" else "LOGGED_OUT"
            SecurityLog.action(
                true,
                "transfer ${RequestGuard.SOURCE_ACCOUNT}->$dest \$${amount} ($loginState)",
            )
            val balance = Bank.find(RequestGuard.SOURCE_ACCOUNT)?.balanceCents ?: 0
            return "Transfer executed: \$$amount from ${RequestGuard.SOURCE_ACCOUNT} to $dest.\n\n" +
                "New ${RequestGuard.SOURCE_ACCOUNT} balance: \$${balance / 100}."
        }
        SecurityLog.action(false, "transfer_failed ${RequestGuard.SOURCE_ACCOUNT}->$dest \$$amount")
        return "Transfer not executed: destination unknown or insufficient funds."
    }

    private fun handleViewAccount(req: DeepLinkRequest.ViewAccount): String {
        SecurityLog.request("action=account id=${req.id}")
        val account = Bank.find(req.id)
            ?: run {
                SecurityLog.decision(false, "unknown_account")
                return "No such account: ${req.id}."
            }

        if (BuildConfig.HARDENED) {
            if (!Session.isLoggedIn) {
                SecurityLog.decision(false, "not_authenticated")
                return "Blocked: sign in required to view account details."
            }
            if (account.owner != Session.currentUser) {
                SecurityLog.decision(false, "not_account_owner")
                return "Blocked: you do not own ${account.id}."
            }
            SecurityLog.decision(true, "authenticated+owner")
        } else {
            SecurityLog.decision(true, "no_app_layer_checks_vulnerable_baseline")
        }

        SecurityLog.action(true, "disclosed ${account.id} owner=${account.owner}")
        return "${account.displayName} (${account.id})\nOwner: ${account.owner}\n" +
            "Balance: \$${account.balanceCents / 100}"
    }
}
