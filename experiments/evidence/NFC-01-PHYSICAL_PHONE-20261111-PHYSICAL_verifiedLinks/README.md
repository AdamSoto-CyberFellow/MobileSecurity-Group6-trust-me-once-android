# NFC-01-PHYSICAL

| Field | Recorded value |
|---|---|
| Case ID | `NFC-01-PHYSICAL` |
| Run ID | `PHONE-20261111-PHYSICAL` |
| Flavor | `verifiedLinks` |
| Source commit | `2bc009640265fa1ffd937c78924baf56d464486f` (phone-kit build source; phone installation is operator-reported) |
| Outcome | Vulnerable under the observed conditions: signed-out simulated transfer executed |

The run ID is a manually assigned report-date label, not a measured action
timestamp. The device model and Android/One UI versions are operator-reported.

## Payload and actual procedure

```text
https://adamsoto-cyberfellow.github.io/transfer?to=A-2001&amount=5000&memo=evil
```

1. The operator force-stopped and reopened only BankDemo. The
   [starting screen](../../../docs/nfc-comparison-2026-11-11/nfc-start.png)
   shows `WEB_VERIFIED`, `Hardened: false`, and `Signed out`.
2. The operator emulated the prepared synthetic NTAG213 payload on the
   Flipper and scanned it once with the unlocked NFC-capable phone.
3. BankDemo opened directly, according to the operator. The
   [separate NFC-access notice](../../../docs/nfc-comparison-2026-11-11/nfc-access-notice.png)
   is not an "Open link" prompt and does not establish a notification tap.
4. The [result screen](../../../docs/nfc-comparison-2026-11-11/nfc-result.png)
   shows a $5,000 A-1001 to A-2001 transfer executed and a new A-1001 balance
   of $0. Safe authorization would have blocked a signed-out transfer.

## Evidence limits

The UI identifies BankDemo (verified links); `com.group6.bankdemo` is the kit's
package, not an independently queried phone receiver. The activity class,
phone domain-verification state, installed APK hash and raw Logcat were not
captured. Do not copy the CI emulator's domain state into this run.

See the [shared comparison](../../../docs/nfc-comparison-2026-11-11/README.md)
and [provenance](../../../docs/nfc-comparison-2026-11-11/provenance.json) for
the exact payload digest, kit/build source, crop records and reviewed limits.
The [software control](../NFC-01-SOFTWARE_PHONE-20261111-SOFTWARE_verifiedLinks/README.md)
used the same phone, flavor and URI after another reset.
