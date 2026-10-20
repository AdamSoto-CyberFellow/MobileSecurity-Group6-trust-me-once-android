package com.group6.bankdemo.security

import com.group6.bankdemo.BuildConfig
import java.security.MessageDigest
import javax.crypto.Mac
import javax.crypto.spec.SecretKeySpec

/**
 * Deep-link integrity for the hardened flavor.
 *
 * A legitimate sender (the bank's own link service) shares the demo HMAC key and
 * signs the security-relevant fields. BankDemo recomputes the signature and
 * compares it in constant time. This is what defeats parameter tampering and
 * forged links even when routing already succeeded.
 *
 * The signature deliberately covers only the fields that change the outcome of a
 * transfer: the destination, the amount, the timestamp, and the nonce. The memo
 * is cosmetic and intentionally left unsigned.
 */
object LinkIntegrity {

    /** Hardened links older than this (seconds) are rejected as stale/replayed. */
    const val MAX_AGE_SECONDS = 300L

    /** Canonical string that both the signer and verifier agree to sign. */
    fun canonicalString(to: String?, amount: String?, ts: Long?, nonce: String?): String =
        "transfer|to=${to.orEmpty()}|amount=${amount.orEmpty()}|ts=${ts ?: ""}|nonce=${nonce.orEmpty()}"

    fun sign(canonical: String, key: String = BuildConfig.LINK_HMAC_KEY): String {
        val mac = Mac.getInstance("HmacSHA256")
        mac.init(SecretKeySpec(key.toByteArray(Charsets.UTF_8), "HmacSHA256"))
        return mac.doFinal(canonical.toByteArray(Charsets.UTF_8)).toHex()
    }

    fun verify(expectedHex: String?, canonical: String): Boolean {
        if (expectedHex.isNullOrBlank()) return false
        val actual = sign(canonical)
        return constantTimeEquals(actual, expectedHex.lowercase())
    }

    private fun ByteArray.toHex(): String =
        joinToString("") { "%02x".format(it) }

    /** Timing-safe comparison so signature checks do not leak via latency. */
    private fun constantTimeEquals(a: String, b: String): Boolean =
        MessageDigest.isEqual(a.toByteArray(Charsets.UTF_8), b.toByteArray(Charsets.UTF_8))
}
