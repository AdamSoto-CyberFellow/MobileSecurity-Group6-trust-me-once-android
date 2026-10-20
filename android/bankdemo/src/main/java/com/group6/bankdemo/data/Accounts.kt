package com.group6.bankdemo.data

/**
 * Fake accounts and ownership. All data is simulated; nothing here touches a
 * real financial system. Ownership is the authorization fact the hardened
 * flavor enforces and the vulnerable flavors ignore.
 */
data class Account(
    val id: String,
    val owner: String,
    val displayName: String,
    var balanceCents: Long,
)

object Bank {

    /** The only user the demo logs in as. Owns A-1001 and A-1002. */
    const val DEMO_USER = "alice"

    private val accounts: MutableMap<String, Account> = linkedMapOf(
        "A-1001" to Account("A-1001", owner = "alice", displayName = "Alice Checking", balanceCents = 500_000),
        "A-1002" to Account("A-1002", owner = "alice", displayName = "Alice Savings", balanceCents = 1_250_000),
        "A-2001" to Account("A-2001", owner = "mallory", displayName = "External (Mallory)", balanceCents = 0),
    )

    fun all(): List<Account> = accounts.values.toList()

    fun find(id: String?): Account? = id?.let { accounts[it] }

    fun ownedBy(user: String): List<Account> = accounts.values.filter { it.owner == user }

    /**
     * Move money between two existing accounts. Returns true on success. This is
     * the "protected action" the experiments probe. It performs NO authorization
     * of its own; callers are responsible for deciding whether the transfer is
     * allowed. That split is deliberate: it lets the vulnerable flavors execute a
     * transfer that was never authorized, and the hardened flavor gate it first.
     */
    @Synchronized
    fun transfer(fromId: String, toId: String, amountCents: Long): Boolean {
        val from = accounts[fromId] ?: return false
        val to = accounts[toId] ?: return false
        if (amountCents <= 0) return false
        if (from.balanceCents < amountCents) return false
        from.balanceCents -= amountCents
        to.balanceCents += amountCents
        return true
    }
}
