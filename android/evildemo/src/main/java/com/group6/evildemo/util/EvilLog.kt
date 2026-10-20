package com.group6.evildemo.util

import android.util.Log

/**
 * Logging surface for the adversary app. Kept under its own tag so experiment
 * evidence cleanly separates attacker activity from BankDemo's decisions:
 *
 *     adb logcat -s EvilDemo:V
 */
object EvilLog {
    const val TAG = "EvilDemo"

    fun sent(uri: String) = Log.i(TAG, "SENT implicit_intent uri=$uri")
    fun failed(uri: String, reason: String) = Log.w(TAG, "SEND_FAILED uri=$uri reason=$reason")
    fun intercepted(uri: String?) = Log.w(TAG, "INTERCEPTED link_meant_for_bankdemo uri=$uri")
    fun info(message: String) = Log.i(TAG, message)
}
