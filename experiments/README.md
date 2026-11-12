# Experiments — Results & Evidence

Single source of truth for every attack run in this project. If a result is not
in `results.csv` with matching proof in `evidence/`, it did not happen.

- **Raw data:** `results.csv` — one row per run
- **Proof:** `evidence/` — logs + screenshots, one set per run (see `evidence/README.md`)
- **Summary view:** the matrix below

Owner: Ashley (@ans711-tech). Runs are handed over by Adam / Isha — recorded here as
reported, never invented. If a row is ambiguous, ask the person who ran it first.

## Results matrix

Flavors across the top, the five attack vectors down the side.
Cells start as "Not run" and change only when a valid run with saved evidence exists.

| Attack vector | customScheme | unverifiedWeb | verifiedLinks | hardenedLinks |
|---|---|---|---|---|
| Interception / competing-handler routing | Vulnerable [d] | Resistant [d][e] | Resistant [d] | Resistant [d] |
| Unauthenticated access | Vulnerable [a][d] | Vulnerable [d] | Vulnerable [d] | Resistant [a][d] |
| Parameter tampering | Vulnerable [d] | Vulnerable [d] | Vulnerable [d] | Resistant [a][b][d] |
| Intent redirection | Excluded [f] | Excluded [f] | Excluded [f] | Excluded [f] |
| Physical NFC injection | Not run | Not run | Vulnerable [c] | Not run |

**Notes:**
- **[a]** Results from the API 33 CI run of 2026-10-27 (source commit `b6d801f`). These
  cases target `com.group6.bankdemo/.ui.DeepLinkActivity` explicitly, so they test
  **application-layer authorization**, not Android App Links routing/interception.
- **[b]** INTEG-01 tested a forged HMAC signature (tampering with the link's integrity
  envelope); the hardened app rejected it with `reason=bad_signature`.


- **[d]** [Fresh software closeout](../docs/software-validation-closeout-2026-11-11.md), run 43107646565, source `0ec4924`: 12 matrix trials and 4 priority controls passed. Routing is implicit; authorization/tampering delivery is explicit. Custom-scheme capture used EvilDemo in the OS chooser, not a forced attacker component.
- **[e]** The unverified HTTPS link resolved to Chrome FirstRunActivity; no completed browser navigation is claimed. Resistant applies only to attacker interception in that default routing trial, not application authorization.
- **[f]** No inbound-intent forwarding sink exists in DeepLinkActivity. These four cells are excluded from the evaluated runtime scope, not security outcomes. Twelve software cells are applicable.

The public-host API 33 runs establish real OS verification and implicit BankDemo routing for both verified flavors. The earlier `bankdemo.test: legacy_failure` is historical and does not describe the public host or the physical phone. Issue #4 is closed. The phone's domain state remains unmeasured. Isha's separately collected phone comparison and its two CSV rows are now integrated through merged PRs #13–#15. The verifiedLinks phone transfer executed through both NFC and EvilDemo; no hardened NFC or measured phone verification is claimed.

- **[c]** The November 11 same-phone verifiedLinks comparison executed a signed-out simulated $5,000 transfer through both Flipper NFC and EvilDemo, ending at $0. [Phone evidence](../docs/nfc-comparison-2026-11-11/README.md) distinguishes screenshots from operator-reported device/OS and physical interaction. Phone verification and exact activity were not captured.

### Legend

- **Vulnerable** — the attack caused unintended routing or an unauthorized privileged action, shown by evidence.
- **Resistant** — the attack was delivered but failed to cause the prohibited behavior, shown by evidence (e.g. a logged `DECISION=BLOCK` with no action executed).
- **Excluded** — no applicable forwarding sink; static scope exclusion, no measured security conclusion.
- **Not run** — no valid run yet, OR the case was blocked by a setup/infrastructure failure. Gets **no** security conclusion. Record any operational failure in the row's observed-action and evidence fields, not as a security outcome.

> Opening an activity alone is **not** a bypass. A cell only leaves "Not run" when the
> evidence shows protected data accessed, the protected action executed, or the attack
> delivered and denied.

## results.csv columns

One row per run, in this order:

`case_id`, `run_id`, `attack_vector`, `flavor`, `source_commit`, `emulator`,
`initial_auth_state`, `verification_state`, `payload`, `delivery_method`,
`expected_safe_behavior`, `receiving_app`, `receiving_activity`,
`observed_action_or_state`, `security_outcome`, `evidence_path`, `repro_steps`

A positive functional control (e.g. POS-01, a legitimate signed transfer that is
allowed) is recorded in `results.csv` to confirm the controls don't break normal use,
but it is not an attack case and does not occupy a matrix cell.

## How a run gets recorded

1. Adam or Isha hands over the Logcat capture(s) + screenshot for a run.
2. Save the evidence into `evidence/` using the naming rule (see `evidence/README.md`).
3. Add one row to `results.csv` with every field filled in, pointing `evidence_path`
   at that run's evidence folder.
4. Update the matching cell in the matrix above (or add a note for a non-attack control).
5. If anything is unclear, ask the person who ran it before recording it.
