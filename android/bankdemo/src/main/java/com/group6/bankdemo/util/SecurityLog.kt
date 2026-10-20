package com.group6.bankdemo.util

import android.util.Log
import com.group6.bankdemo.BuildConfig

/**
 * Single logging surface for the testbed.
 *
 * Every routing and authorization decision goes through here so that Logcat
 * provides a consistent, greppable evidence trail. Filter it during experiments
 * with, for example:
 *
 *     adb logcat -s BankDemo:V
 *
 * Each line records the active flavor so logs collected from different builds
 * stay unambiguous.
 */
object SecurityLog {

    const val TAG = "BankDemo"

    private fun prefix(): String = "[${BuildConfig.LINK_MODE}]"

    /** Which activity received a link, and the raw URI it was handed. */
    fun routing(activity: String, uri: String?) {
        Log.i(TAG, "${prefix()} ROUTING received_by=$activity uri=$uri")
    }

    /** A parsed, structured view of the inbound request. */
    fun request(detail: String) {
        Log.i(TAG, "${prefix()} REQUEST $detail")
    }

    /** A security decision: ALLOW or BLOCK, with the deciding reason. */
    fun decision(allowed: Boolean, reason: String) {
        val verdict = if (allowed) "ALLOW" else "BLOCK"
        Log.i(TAG, "${prefix()} DECISION=$verdict reason=$reason")
    }

    /** Whether the protected action actually executed, and its effect. */
    fun action(executed: Boolean, detail: String) {
        val state = if (executed) "EXECUTED" else "NOT_EXECUTED"
        Log.i(TAG, "${prefix()} ACTION=$state $detail")
    }

    fun info(message: String) {
        Log.i(TAG, "${prefix()} $message")
    }

    fun warn(message: String) {
        Log.w(TAG, "${prefix()} $message")
    }
}
