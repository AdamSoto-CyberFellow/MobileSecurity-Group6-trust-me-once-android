package com.group6.bankdemo.data

/**
 * Process-wide simulated login state. In-memory only; cleared when the process
 * dies. "Logged out" is the precondition the unauthenticated-access experiment
 * relies on, so the deep-link entry point must observe this honestly.
 */
object Session {

    @Volatile
    var currentUser: String? = null
        private set

    val isLoggedIn: Boolean
        get() = currentUser != null

    fun login(user: String) {
        currentUser = user
    }

    fun logout() {
        currentUser = null
    }
}
