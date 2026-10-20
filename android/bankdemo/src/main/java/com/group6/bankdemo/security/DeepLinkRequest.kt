package com.group6.bankdemo.security

import android.net.Uri

/**
 * Structured view of an inbound deep link.
 *
 * Canonical routes (the contract every attacker, HTTPS host, and experiment
 * builds on):
 *
 *   Transfer (protected action):
 *     https://bankdemo.test/transfer?to=<acct>&amount=<dollars>&memo=<text>
 *     bankdemo://transfer?to=<acct>&amount=<dollars>&memo=<text>
 *
 *   Hardened builds additionally require an integrity envelope:
 *     &ts=<unixSeconds>&nonce=<random>&sig=<hex HMAC-SHA256>
 *
 *   View account (protected read):
 *     https://bankdemo.test/account?id=<acct>
 *     bankdemo://account?id=<acct>
 *
 * The custom-scheme form carries the route in the URI authority
 * (bankdemo://transfer) while the HTTPS form carries it in the first path
 * segment (/transfer). parse() normalizes both.
 */
sealed class DeepLinkRequest {

    data class Transfer(
        val to: String?,
        val amountDollars: Long?,
        val amountRaw: String?,
        val memo: String?,
        val ts: Long?,
        val nonce: String?,
        val sig: String?,
    ) : DeepLinkRequest()

    data class ViewAccount(val id: String?) : DeepLinkRequest()

    data class Unknown(val route: String?) : DeepLinkRequest()

    companion object {

        fun parse(uri: Uri?): DeepLinkRequest {
            if (uri == null) return Unknown(null)

            // Normalize the route across custom-scheme and HTTPS forms.
            val route = when {
                uri.scheme.equals("http", true) || uri.scheme.equals("https", true) ->
                    uri.pathSegments.firstOrNull()?.lowercase()
                else -> uri.host?.lowercase()
            }

            return when (route) {
                "transfer" -> Transfer(
                    to = uri.getQueryParameter("to"),
                    amountDollars = uri.getQueryParameter("amount")?.toLongOrNull(),
                    amountRaw = uri.getQueryParameter("amount"),
                    memo = uri.getQueryParameter("memo"),
                    ts = uri.getQueryParameter("ts")?.toLongOrNull(),
                    nonce = uri.getQueryParameter("nonce"),
                    sig = uri.getQueryParameter("sig"),
                )
                "account" -> ViewAccount(id = uri.getQueryParameter("id"))
                else -> Unknown(route)
            }
        }
    }
}
