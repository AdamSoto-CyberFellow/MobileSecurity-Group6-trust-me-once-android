package com.group6.bankdemo.security

import com.group6.bankdemo.data.Bank
import com.group6.bankdemo.data.Session
import java.util.Collections

/**
 * The application-layer authorization the hardened flavor applies before any
 * protected action. The vulnerable flavors deliberately skip this entirely, so
 * the same inbound link executes without a single check.
 *
 * Checks run in a fixed order and the first failure wins, which keeps the Logcat
 * reason unambiguous during experiments:
 *
 *   1. authentication  - a user must be logged in
 *   2. input validation - destination must exist, amount must be sane
 *   3. authorization    - the source account must belong to the logged-in user
 *   4. integrity        - timestamp fresh, nonce unused, HMAC signature valid
 */
object RequestGuard {

    /** Transfers always debit the logged-in user's primary checking account. */
    const val SOURCE_ACCOUNT = "A-1001"

    const val MIN_AMOUNT_DOLLARS = 1L
    const val MAX_AMOUNT_DOLLARS = 100_000L

    data class Decision(val allowed: Boolean, val reason: String)

    // Nonces already spent in this process. Prevents replay of a captured link.
    private val usedNonces: MutableSet<String> = Collections.synchronizedSet(HashSet())

    fun authorizeTransfer(req: DeepLinkRequest.Transfer, nowSeconds: Long): Decision {
        // 1. Authentication.
        val user = Session.currentUser
            ?: return Decision(false, "not_authenticated")

        // 2. Input validation.
        val dest = Bank.find(req.to)
            ?: return Decision(false, "unknown_destination")
        val amount = req.amountDollars
            ?: return Decision(false, "invalid_amount_format:${req.amountRaw}")
        if (amount < MIN_AMOUNT_DOLLARS || amount > MAX_AMOUNT_DOLLARS) {
            return Decision(false, "amount_out_of_range:$amount")
        }

        // 3. Authorization: the account being debited must belong to this user.
        val source = Bank.find(SOURCE_ACCOUNT)
            ?: return Decision(false, "source_missing")
        if (source.owner != user) {
            return Decision(false, "not_account_owner")
        }
        if (dest.id == source.id) {
            return Decision(false, "self_transfer_rejected")
        }

        // 4. Integrity: fresh, non-replayed, correctly signed.
        val ts = req.ts
            ?: return Decision(false, "missing_timestamp")
        val age = nowSeconds - ts
        if (age < -LinkIntegrity.MAX_AGE_SECONDS || age > LinkIntegrity.MAX_AGE_SECONDS) {
            return Decision(false, "stale_timestamp:age=${age}s")
        }
        val nonce = req.nonce
        if (nonce.isNullOrBlank()) {
            return Decision(false, "missing_nonce")
        }
        val canonical = LinkIntegrity.canonicalString(req.to, req.amountRaw, req.ts, req.nonce)
        if (!LinkIntegrity.verify(req.sig, canonical)) {
            return Decision(false, "bad_signature")
        }
        // Consume the nonce only after the signature is proven valid.
        if (!usedNonces.add(nonce)) {
            return Decision(false, "replayed_nonce")
        }

        return Decision(true, "authenticated+validated+authorized+signed")
    }
}
