# Issue 6: physical NFC versus software delivery

## Result and scope

One physical-phone comparison was performed with BankDemo's deliberately
vulnerable `verifiedLinks` flavor. Both the NFC run and the software control
show a signed-out starting state, followed by:

```text
Transfer executed: $5000 from A-1001 to A-2001.
New A-1001 balance: $0.
```

The observed protected action was equivalent across these two deliveries.
All accounts and money are simulated. This is not a vulnerability finding
about the handset, real banking apps, or every NFC/deep-link configuration.
The expected safe behavior would be to reject a signed-out transfer; the
deliberately vulnerable build instead executed it.

The two reviewed runs are now recorded in the unchanged 17-column
[results CSV](../../experiments/results.csv), with
[per-run evidence folders](../../experiments/evidence/) linking to these
preserved screenshots. Only the two supported `verifiedLinks` matrix
cells are updated. Issue #6 and final cleanup are not automatically closed
by this record.

## Environment and starting state

| Item | Recorded value and evidence source |
|---|---|
| Phone | SM-S918U1; operator-reported |
| Phone software | Android 17 / One UI 9.0; operator-reported, not independently captured |
| BankDemo flavor | `verifiedLinks`; both starting screens show `WEB_VERIFIED`, `Hardened: false`, `Signed out` |
| NFC source | Flipper Zero emulating the prepared synthetic NTAG213 tag; operator confirmed the file loaded as NTAG213 |
| Flipper firmware | Not independently established |
| Reset before each run | Operator force-stopped and reopened BankDemo, then saved the starting screen |
| Fake balance baseline | Source-defined in-memory account state after reset; not separately queried on the phone |
| Phone domain verification | **Not measured**; no phone `pm get-app-links` output was collected |
| Receiving app/activity | BankDemo is visible; the exact activity class was not captured |

`WEB_VERIFIED` is a build-mode label, not evidence that this phone's OS
verified the domain. The CI emulator's verification state must not be copied
into the physical-phone record.

## Identical payload

```text
https://adamsoto-cyberfellow.github.io/transfer?to=A-2001&amount=5000&memo=evil
```

The reviewed EvilDemo delivery log shows this exact URI. It matches the
decoded NFC payload from the phone kit: one well-known URI NDEF record
using the HTTPS prefix code, inside a Type 2 tag TLV.

- NFC payload SHA-256:
  `9164bfb7200b70746ab9fc73725698854cca06af78632c00ae64e6b17ecafaa9`
- Kit source and reusable payload: PR #13, head
  `4c23179e9b7173ce712cb726d3163b3dcda1be73`.

The tag's 76-byte NDEF message and 79-byte TLV fit the NTAG213's 144-byte
user area. Local checks covered the file format, all 45 pages, UID
checksums, and URI equality; loading and the physical scan were performed
by the operator.

## Two observed runs

| Case | Delivery | Starting state | Visible protected-action result |
|---|---|---|---|
| `NFC-01-PHYSICAL` | Flipper NFC scan; BankDemo opened directly, according to the operator | Signed out; `WEB_VERIFIED`; not hardened | $5,000 transfer executed; A-1001 balance $0 |
| `NFC-01-SOFTWARE` | After another reset, EvilDemo's **HTTPS transfer** button once; implicit intent | Signed out; `WEB_VERIFIED`; not hardened | $5,000 transfer executed; A-1001 balance $0 |

After image review, the operator clarified that BankDemo opened directly
during the NFC run. The separate captured notice reads:

```text
Allow apps to read NFC tags
BankDemo (verified links) can read NFC tags.
```

It is **not** an "Open link" prompt. The screenshots do not prove that
such a prompt appeared or was tapped. The Android/One UI version and the
physical interaction sequence remain operator attestations, not a
continuous recorded trace or a general claim about Android 17 behavior.

## Reviewed screenshots

| File | What it establishes |
|---|---|
| [NFC starting screen](nfc-start.png) | Build mode, non-hardened state, and signed-out UI |
| [Separate NFC-access notice](nfc-access-notice.png) | The actual system notice text, not an open-link prompt |
| [NFC result](nfc-result.png) | Protected-action execution, amount, accounts, and final balance |
| [Software starting screen](software-start.png) | Reset run's build mode and signed-out UI |
| [Software result](software-result.png) | Matching protected-action execution and final balance |
| [EvilDemo SENT URI](software-sent-uri.png) | Exact software payload for comparison with the NFC file |

The six user-supplied JPEGs were reviewed locally. These PNG derivatives
preserve decoded pixels within the recorded crop rectangles and strip
metadata; unrelated status/carrier UI is excluded. No screenshot text
was redrawn or substituted. Original-image hashes, crop rectangles, and
derivative hashes are in [provenance.json](provenance.json).

## Build provenance retained before artifact cleanup

- [Successful hosted build and tests, run 42924070949](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/actions/runs/42924070949), attempt 1.
- Kit: `nfc-phone-kit-42924070949-1`, artifact ID `13812883793`.
- CI evidence: `fresh-api33-42924070949-1`, artifact ID `13813511906`.
- Source tested: merge `2bc009640265fa1ffd937c78924baf56d464486f`,
  whose parents are main `545eb37637d1e9fcb4b5114f098bd3d4bf97a0ed`
  and PR head `4c23179e9b7173ce712cb726d3163b3dcda1be73`.

[provenance.json](provenance.json) preserves the kit build information,
original kit digests, and the two parsed CI status reports. All kit hashes
were checked locally. Both BankDemo installer hashes match the APKs
installed by the hosted emulator for verification/routing tests; all four
authorization controls passed there.

The CI reports retain their original workspace `evidence_dir` values.
Those are historical provenance references, not claims that the complete
raw CI folders are preserved here.

That emulator ran Android 13 / API 33, **not this phone**. The phone's
installed APK digest was not independently measured. Its installation
from the kit is operator-reported.

The original downloadable kit and CI evidence artifacts are slated for
user-authorized deletion after this proof is preserved. No APKs or original
ZIP archives are committed here. [SHA256SUMS](SHA256SUMS) covers the retained
report, provenance, and six images using their exact committed bytes.
Windows checkout line-ending conversion can change text-file hashes;
download the raw committed files when checking those text entries.

## Handoff and completion boundaries

- The observed signed-out transfer is vulnerable under both tested
  delivery conditions. This is the one-flavor cross-channel comparison
  required by issue #6, not the complete four-flavor attack matrix.
- Ashley can review the two recorded runs in the existing results format.
  Their unmeasured activity/domain fields remain explicit; no Logcat,
  timestamps, or OS state are invented.
- No hardenedLinks physical NFC run, broad interception test, or
  intent-redirection result is established here.
- Phone NFC was restored to OFF and emulation stopped; Play Protect and
  Auto Blocker were confirmed ON when the evidence was received.
  Final app removal, temporary-permission revocation, lab-file deletion,
  pairing cleanup, and agreed artifact deletion still require their own
  completion checks. This report does not certify that cleanup.
