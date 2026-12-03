# Independent teammate verification

## Completed verification

Ashley Samuda initiated a fresh Android 13/API 33 hosted emulator run on November 28, 2026, at commit `a1e0103` and independently inspected the decision logs, screenshots, app text, and balance outcomes. All four priority controls matched the original results: the signed-out baseline executed and ended at $0; the hardened signed-out and forged-signature requests were blocked without a balance change; the valid signed-in $100 transfer succeeded and left $4,900. The software matrix assertions passed in the same run.

- [Workflow run 46156606376](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/actions/runs/46156606376)
- [Ashleys verification record](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/issues/20#issuecomment-7241558435)

This was a teammate-initiated CI reproduction and independent evidence inspection, not a local emulator run on Ashley's computer. The original reusable form below remains unfilled; it is a template for future reproductions, not a statement that the completed verification is pending.

## Reusable reproduction checklist

Use [the reproduction guide](reproduction-and-release.md). Save a new evidence folder instead of overwriting the November 11 archive. Record:

| Field | Teammate's observed value |
|---|---|
| Name, date, role | Pending |
| Exact source commit and clean/dirty checkout | Pending |
| Host OS/architecture and selected JDK 17 | Pending |
| API, emulator image, profile and device fingerprint | Pending |
| Workflow/run URL or exact local commands | Pending |
| All four BankDemo flavors and EvilDemo build | Pending |
| BankDemo and EvilDemo launch | Pending |
| Custom-scheme signed-out transfer and actual balance | Pending |
| Hardened signed-out rejection and no executed action | Pending |
| Signed-in forged-signature rejection | Pending |
| Signed-in amount $100 to $200 tampering rejection | Pending |
| Signed-in valid $100 control and $4,900 balance | Pending |
| Public-host OS verified state in both verified flavors | Pending |
| Implicit receiving component with EvilDemo installed | Pending |
| Evidence paths, hashes, unexpected behavior | Pending |

Inspect the actual initial UI, delivered URI/command, decision and resulting state. A received activity by itself is not authorization bypass. Check that an explicit intent is never described as implicit routing. A browser's first-run screen is not completed web navigation. Do not force domain state to success.

## Suggested attestation structure

“I personally ran [commands/workflow] against [commit] on [observed environment] on [date]. I inspected [specific raw files]. I observed [actual outcomes and balances], including [positive control]. OS domain state was [actual output]; implicit delivery resolved to [component]. Evidence is retained at [paths], with [hash manifest]. Differences/failures were [actual findings].”

If the teammate only dispatches a hosted run, record that fact and personally inspect its raw evidence, but do not call it independent clean-machine runtime sign-off unless the team explicitly accepts that route in #20. Use the linked verification record for the completed run; issue status and acceptance decisions remain separate.
