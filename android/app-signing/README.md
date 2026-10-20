# Shared demo signing key

`bankdemo-shared-debug.keystore` is a **demo-only** debug keystore, committed on
purpose. Every teammate builds BankDemo with it, so everyone produces the same
signing-certificate SHA-256 fingerprint. That lets the single committed
`domain/.well-known/assetlinks.json` verify Android App Links on every machine.

| Field | Value |
|---|---|
| Alias | `bankdemo-debug` |
| Store password | `bankdemo` |
| Key password | `bankdemo` |
| SHA-256 | `2F:3F:5D:A5:5A:96:AE:37:19:A3:2D:F3:61:1E:1C:0C:E4:84:46:FD:33:2E:48:52:96:F3:2B:F4:BD:53:37:22` |

This is not a secret and must never sign a real release. If it is ever rotated,
regenerate the association file with `domain/generate-assetlinks.sh`.
