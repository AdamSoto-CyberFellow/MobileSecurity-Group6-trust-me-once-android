# Independent teammate verification

This form is deliberately unfilled. A second human teammate completes and posts their own attestation to #8 and #20, linking #5. Adam's automation or another AI-started CI run does not supply their identity or personal verification.

## Runtime evidence to collect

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

If the teammate only dispatches a hosted run, record that fact and personally inspect its raw evidence, but do not call it independent clean-machine runtime sign-off unless the team explicitly accepts that route in #20. The current open #8 requirement is a second teammate runtime reproduction.
