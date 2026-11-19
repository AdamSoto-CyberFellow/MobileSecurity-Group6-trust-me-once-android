# Architecture

> **Host note:** examples use the default `bankdemo.test` host. Its historical OS verification failed. Runtime-validated builds use `-PlinkHost=adamsoto-cyberfellow.github.io`; see [domain/README.md](../domain/README.md).

This testbed isolates two separate security decisions in the Android deep-link
pipeline so they can be measured independently:

1. **Routing** — which app receives the link? Controlled by the manifest intent
   filters, which are the only thing that differs between the four BankDemo
   flavors.
2. **Authorization** — should the app run the requested action? Controlled in
   code, in `DeepLinkActivity` and `RequestGuard`, and enabled only in the
   hardened flavor.

Keeping these separate is the whole point: verified routing does not authorize an
action, and an authorized action does not require verified routing.

## Modules

```
android/
├── bankdemo/     target app, one codebase, four product flavors
└── evildemo/     adversary app: crafted-intent sender + competing handler
```

Both build from the committed Gradle wrapper (Gradle 8.9, AGP 8.6.1, Kotlin
1.9.24, compileSdk 34, minSdk 24).

## BankDemo flavors

All flavors share identical screens, fake data, and action behavior. Only the
two security decisions change.

| Flavor | Routing (manifest) | Authorization (code) |
|---|---|---|
| `customScheme` | `bankdemo://` custom scheme, no OS ownership | none (vulnerable baseline) |
| `unverifiedWeb` | `https://bankdemo.test` **without** `autoVerify` | none (vulnerable baseline) |
| `verifiedLinks` | `https://bankdemo.test` **with** `autoVerify` + Digital Asset Links | none (vulnerable baseline) |
| `hardenedLinks` | verified App Links (same as above) | authentication + input validation + ownership + signed-link integrity |

`verifiedLinks` is deliberately routing-secure but authorization-blind. It shows
that stopping the attacker from *receiving* the link does nothing about a link
that legitimately reaches the app but was never authorized.

## The deep-link contract

| Field | Meaning |
|---|---|
| route `transfer` | protected action; debits `A-1001` |
| `to` | destination account |
| `amount` | dollars |
| `memo` | cosmetic, unsigned |
| `ts`, `nonce`, `sig` | hardened-only integrity envelope (HMAC-SHA256) |
| route `account`, `id` | protected read |

- Custom scheme carries the route in the authority: `bankdemo://transfer?...`
- HTTPS carries it in the first path segment: `https://bankdemo.test/transfer?...`
- `DeepLinkRequest.parse()` normalizes both.

Package name: `com.group6.bankdemo`. Signing SHA-256 is the committed shared
debug key (see `domain/README.md`), which is what `assetlinks.json` pins.

## How the hardened checks work

`RequestGuard.authorizeTransfer()` runs in a fixed order, first failure wins, so
the Logcat `reason=` is unambiguous:

1. `not_authenticated` — no session.
2. `unknown_destination` / `invalid_amount*` / `amount_out_of_range` — input validation.
3. `not_account_owner` / `self_transfer_rejected` — authorization.
4. `missing_timestamp` / `stale_timestamp` / `missing_nonce` / `bad_signature` / `replayed_nonce` — integrity.

Signatures are compared in constant time. Nonces are single-use per process to
block replay. Safe navigation: `DeepLinkActivity` never re-dispatches the inbound
intent to another component, so it cannot be used as an intent-redirection
trampoline.

## EvilDemo

- `EvilActivity` fires each crafted payload as an **implicit** intent (no target
  package), so the OS chooses the handler.
- `InterceptActivity` registers competing `bankdemo://` and
  `https://bankdemo.test` filters **without** `autoVerify`, so it can win routing
  only where BankDemo is not a verified handler. It logs captured parameters and
  shows a phishing screen.

## Evidence

Everything is logged under two tags: `BankDemo` and `EvilDemo`. Routing,
decision, and action are separate log lines so a single case produces a complete,
greppable trail.
