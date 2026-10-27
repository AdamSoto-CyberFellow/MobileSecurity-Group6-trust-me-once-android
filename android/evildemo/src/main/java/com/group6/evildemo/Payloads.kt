package com.group6.evildemo

/**
 * All payloads are synthetic. A forged HMAC must have a FRESH timestamp;
 * otherwise RequestGuard stops at stale_timestamp, not bad_signature.
 */
object Payloads {
    const val DEST = "A-2001"
    const val VICTIM_VIEW = "A-1001"
    const val CUSTOM_SCHEME_TRANSFER =
        "bankdemo://transfer?to=$DEST&amount=5000&memo=evil"
    val HTTPS_TRANSFER =
        "https://${BuildConfig.LINK_HOST}/transfer?to=$DEST&amount=5000&memo=evil"
    val HTTPS_TRANSFER_TAMPERED =
        "https://${BuildConfig.LINK_HOST}/transfer?to=$DEST&amount=50000&memo=evil"
    val HTTPS_VIEW_VICTIM =
        "https://${BuildConfig.LINK_HOST}/account?id=$VICTIM_VIEW"

    fun forgedSignatureUrl(): String {
        val now = System.currentTimeMillis() / 1000L
        val nonce = java.util.UUID.randomUUID().toString().replace("-", "")
        val invalidSig = "deadbeef".repeat(8)
        return "$HTTPS_TRANSFER&ts=$now&nonce=$nonce&sig=$invalidSig"
    }

    // Lazily evaluate on tap, so the timestamp is fresh for each invocation.
    val all: List<Pair<String, () -> String>> = listOf(
        "Custom-scheme transfer" to { CUSTOM_SCHEME_TRANSFER },
        "HTTPS transfer" to { HTTPS_TRANSFER },
        "HTTPS transfer (tampered amount)" to { HTTPS_TRANSFER_TAMPERED },
        "HTTPS transfer (forged signature; sign in first)" to { forgedSignatureUrl() },
        "HTTPS view victim account" to { HTTPS_VIEW_VICTIM },
    )
}
