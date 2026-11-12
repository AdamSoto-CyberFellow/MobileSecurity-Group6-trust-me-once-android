# Software validation closeout — November 11, 2026

[GitHub Actions run 43107646565](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/actions/runs/43107646565) completed successfully against source `0ec4924d79abd7720aaa91a604771ca96dd85d89`. The fresh Ubuntu 24.04 / Pixel 2 Google APIs x86_64 emulator ran Android 13 / API 33. All four BankDemo flavors plus EvilDemo compiled. No application security behavior changed for this validation.

## Results

| Evaluated vector | customScheme | unverifiedWeb | verifiedLinks | hardenedLinks |
|---|---|---|---|---|
| Competing-handler routing | Vulnerable: EvilDemo selected in OS chooser | Resistant in this trial: Chrome received link | Resistant: verified BankDemo received link | Resistant: verified BankDemo received link |
| Signed-out transfer | Vulnerable: $5,000 executed; $0 balance | Vulnerable: $5,000 executed; $0 balance | Vulnerable: $5,000 executed; $0 balance | Resistant: not_authenticated; no execution |
| Amount tampering after sign-in | Vulnerable: altered $200 executed; $4,800 balance | Vulnerable: altered $200 executed; $4,800 balance | Vulnerable: altered $200 executed; $4,800 balance | Resistant: bad_signature; no execution |
| Intent redirection | Excluded: no forwarding sink | Excluded: no forwarding sink | Excluded: no forwarding sink | Excluded: no forwarding sink |

All **12 applicable software cells** completed with checked evidence. The four original priority controls were also replayed successfully: vulnerable signed-out transfer, hardened authentication rejection, hardened forged-signature rejection, and an authenticated correctly signed $100 positive control (balance $4,900). These 16 fresh case runs are appended to results.csv; the four historical rows and Isha’s two separately collected phone rows are preserved. Two App Links verification/routing preflight checks are retained separately in app-links/status.json.

## Interpretation and limits

- Custom-scheme capture involved selecting EvilDemo in Android's real chooser (Just once). It is evidence of contestable scheme ownership and user-mediated capture, not silent automatic hijacking.
- Unverified HTTPS resolved to Chrome's FirstRunActivity. No attacker capture or BankDemo action occurred in that routing trial. The recorded Resistant outcome concerns interception under that fresh default state only; it does not establish completed browser navigation or that the exported BankDemo activity is safe. Explicit signed-out and tampered requests still executed in that flavor.
- Both verified flavors had genuine Android `verified` domain state for adamsoto-cyberfellow.github.io, and implicit links reached BankDemo with EvilDemo installed. The verified-only flavor executed the unauthorized transfer; the hardened flavor rejected it. Routing ownership did not authorize the action.
- Tampering changed a freshly signed amount from $100 to $200 while preserving the original timestamp, nonce and signature. Both amounts fit the fake starting balance, avoiding an insufficient-funds confound. The hardened build rejected the changed signed field. The published demo HMAC key is not production sender authentication.
- Matrix trials retain initial UI dumps/screenshots as well as post-action UI, raw Logcat, commands, verification state, source commit and device fingerprint. The older priority harness asserts login setup but labels its metadata as operator-reported and retains no initial-state screenshot; that evidence limit remains unchanged.
- Intent redirection has no implemented inbound-intent forwarding sink. Four cells are explicitly excluded from the evaluated runtime scope, not marked Resistant and not counted as executed tests. This narrows the original 16-cell software plan to 12 applicable cells.
- This is agent-initiated automated runtime validation. It does not replace the independent human teammate sign-off in #5/#8, and it does not establish any new physical NFC result or the handset's domain state. Isha's one-flavor phone comparison is a separately collected evidence set, now integrated by merged PRs #13–#15.
- Each matrix condition ran once. These are bounded observations in a synthetic testbed, not prevalence measurements or universal Android security claims.

## Evidence and remaining gates

Raw evidence is preserved under [experiments/evidence/closeout-43107646565](../experiments/evidence/closeout-43107646565/), including the complete downloaded run artifact and SHA256SUMS. Raw reports keep their original runner-workspace evidence_dir paths; shared results.csv maps these to the archived folders. Log/UI/screenshot content is retained unchanged.

Remaining: review/merge the software validation PR #16; a teammate personally reproduces and attests the vulnerable/hardened/positive-control sequence for #5/#8. Hardened physical NFC and the other supplementary NFC flavors are optional extensions to #6's one-flavor minimum. Phone domain verification remains unmeasured. No issue is automatically closed by this report.

## Subsequent infrastructure-only failure

[PR run 43117515706](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/actions/runs/43117515706), source a9f865e, passed public-host verification/routing preflight but then displayed “System UI isn’t responding” while the priority harness tried to establish the initial signed-out UI. The priority status contains zero completed cases, and the new matrix did not start. This is a setup failure / Not run for the affected authorization and matrix trials, not evidence of either vulnerability or resistance. The complete raw failed-attempt artifact is retained under experiments/evidence/infrastructure-43117515706. It is separate from the completed twelve-cell evidence in run 43107646565; no passing result is substituted for the failed attempt. Final PR checks must pass before merge.

The same setup dialog recurred in final-revision run 43129821221 (PR head 06f31f0); its complete 17-file failed artifact is also retained under experiments/evidence/infrastructure-43129821221, with no completed priority/matrix outcome. The priority-only check on that revision passed. To handle this emulator condition without bypassing assertions, the setup helper now captures the exact System UI dialog and selects its visible Wait button at most twice. It never dismisses a BankDemo ANR or disables ANR reporting, and proceeds only after the expected signed-out UI is observed (and login confirmed when required). Persistent failure still fails the run. The archived primary data and their tested source remain unchanged.
