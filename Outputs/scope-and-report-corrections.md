# Scope and report integration

## Evidence-backed scope

Use the following wording in the proposal revision, final report and presentation:

> We implemented four BankDemo configurations and EvilDemo, then evaluated three applicable software vectors across all four configurations: competing-handler routing, signed-out transfers and amount tampering. The twelve matrix trials and four additional priority/control runs completed in API 33 CI run 43107646565. Four intent-redirection cells were excluded because the target does not forward an attacker-supplied intent to another component. Exclusion is a scope limitation, not a passing security result. A separate one-flavor physical-phone study compared the same signed-out transfer through Flipper NFC and EvilDemo. The remaining three physical NFC flavor cells were not run.

The original 20-cell proposal is a plan, not a completion count. Twelve software cells plus one measured NFC matrix cell do not become twenty completed tests. The phone software comparison is an additional delivery control, not a second NFC flavor. The four priority runs include the legitimate positive control and overlap the matrix's security questions; they are not four additional attack-vector cells.

## Methodology replacement paragraph

> Routing trials used implicit VIEW/BROWSABLE intents without forcing the destination component. The custom-scheme case selected EvilDemo through Android's visible chooser. The unverified HTTPS trial reached Chrome FirstRunActivity and did not establish completed browser navigation. Both verified flavors had genuine OS verification for adamsoto-cyberfellow.github.io. Authorization and amount-tampering trials used explicitly addressed BankDemo intents to isolate application decisions. These explicit trials do not demonstrate OS routing. Initial and final UI, commands, Logcat, verification state and source provenance support the matrix observations.

## Results replacement paragraph

> The three vulnerable flavors executed signed-out $5,000 transfers, ending with a $0 simulated A-1001 balance. They also executed a signed-in request whose signed amount was changed from $100 to $200, ending at $4,800. HardenedLinks rejected the signed-out request with not_authenticated and the changed amount with bad_signature. A separate authenticated correctly signed $100 control succeeded, ending at $4,900. In the verified-only implicit routing trial, Android delivered the link to BankDemo and BankDemo still executed the signed-out transfer. Domain association and transaction authorization therefore protect different trust boundaries in this testbed.

## Limitations replacement paragraph

> Each matrix condition ran once in a synthetic API 33 testbed. Findings are bounded observations rather than production prevalence or universal Android guarantees. The embedded HMAC key and shared signing keystore are published demonstration material, not production sender authentication. Nonce storage is process-local. Frida is optional and was not necessary for the reported results. The historical bankdemo.test verification failure is separate from the public-host emulator verification. The physical phone's domain state, exact receiving activity and installed APK digest were not independently measured. No hardened NFC result or independent human runtime sign-off is claimed.

## Source-access wording pending team decision

Replace an unconditional public-repository promise with this proposed wording until the team approves publication:

> Source, reproduction instructions and retained evidence are available to authorized project reviewers in the project repository. A curated source/evidence export can be provided through the course's approved submission route. Public publication requires the team's explicit approval after privacy review.

This is proposed access language, not a claim that the team/instructor has already accepted a private alternative.

## Decision and integration record

| Decision | Current status | Evidence needed to close |
|---|---|---|
| Accept twelve applicable software cells and redirection exclusions | Prepared for confirmation | Team/instructor decision URL and date |
| Accept one-flavor NFC comparison | Existing measured minimum under #6 | Scope acknowledgment in #18 |
| Independent human route under #5/#8/#20 | Runtime run by a second teammate; CI alone insufficient | Their own signed attestation and raw evidence |
| Public source versus private reviewed export | No visibility change; decision pending | Explicit approval and reviewer access check |
| One-pager and shared main draft integration | Replacement text prepared here | Exact document links/revision and reviewer acknowledgment |

These decisions cannot be accepted on another person's behalf. Issue #18 remains open until the approvals and actual shared-document updates are recorded.
