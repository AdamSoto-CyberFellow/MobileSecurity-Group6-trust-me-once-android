# NFC-01-SOFTWARE

| Field | Recorded value |
|---|---|
| Case ID | `NFC-01-SOFTWARE` |
| Run ID | `PHONE-20261111-SOFTWARE` |
| Flavor | `verifiedLinks` |
| Source commit | `2bc009640265fa1ffd937c78924baf56d464486f` (phone-kit build source; phone installation is operator-reported) |
| Outcome | Vulnerable under the observed conditions: signed-out simulated transfer executed |

The run ID is a manually assigned report-date label, not a measured action
timestamp. The device model and Android/One UI versions are operator-reported.

## Payload and actual procedure

```text
https://adamsoto-cyberfellow.github.io/transfer?to=A-2001&amount=5000&memo=evil
```

1. With Flipper emulation stopped, the operator force-stopped and reopened
   only BankDemo again. The
   [starting screen](../../../docs/nfc-comparison-2026-11-11/software-start.png)
   shows `WEB_VERIFIED`, `Hardened: false`, and `Signed out`.
2. The operator pressed EvilDemo's **HTTPS transfer** button once. This
   control uses an implicit `ACTION_VIEW` intent, not a forced component.
3. The [result screen](../../../docs/nfc-comparison-2026-11-11/software-result.png)
   shows a $5,000 A-1001 to A-2001 transfer executed and a new A-1001 balance
   of $0. Safe authorization would have blocked a signed-out transfer.
4. The [EvilDemo SENT log](../../../docs/nfc-comparison-2026-11-11/software-sent-uri.png)
   shows the exact URI above, matching the prepared NFC payload.

## Evidence limits

The UI identifies BankDemo (verified links); `com.group6.bankdemo` is the kit's
package, not an independently queried phone receiver. The activity class,
phone domain-verification state, installed APK hash and raw Logcat were not
captured. The images are snapshots, not a continuous execution trace.

See the [shared comparison](../../../docs/nfc-comparison-2026-11-11/README.md)
and [provenance](../../../docs/nfc-comparison-2026-11-11/provenance.json) for
the exact kit/build source, crop records and reviewed limits.
The [physical run](../NFC-01-PHYSICAL_PHONE-20261111-PHYSICAL_verifiedLinks/README.md)
used the same phone, flavor and URI.
