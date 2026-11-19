# Adam to Ashley — #5 experiment handoff

> **Superseded historical handoff (October 27, 2026).** The status below predates the runtime evidence. Current evaluated scope: 12 applicable software matrix cases and four priority controls passed in run 43107646565, four intent-redirection cells excluded, and a one-flavor NFC/software comparison. See the [canonical results matrix](../experiments/README.md) and [scope corrections](../Outputs/scope-and-report-corrections.md).

Status on 2026-10-27: **No emulator runs executed here. No security outcomes established.** All 20 planned matrix cells remain "Not run." The independent clean-machine compilation result belongs to Ashley's PR #10; it is not device evidence.

## Locked handoff contract

Preserve the existing 17-column experiments/results.csv header unchanged. One row per successfully executed and evidenced run, not per plan. Security outcomes are Vulnerable or Resistant only after evidence is reviewed. A logged DECISION=BLOCK is an observation, not independently a matrix outcome. Unrun or environmentally blocked cases remain Not run and do not get fabricated results rows.

Adam will provide Ashley: case_id, run_id, source_commit, flavor, device/API, precondition/login/account state, App Links verification state, exact URI and delivery mode, expected safe behavior, actual receiving application/activity, observed security decision and action/balance, evidence folder and reproduction steps. Ashley owns results.csv and matrix; query any ambiguity.

## Priority cases for Issue #5

- UAUTH-01 customScheme, logged out, simulated $5,000 transfer to A-2001: expected vulnerable ACTION=EXECUTED, to be verified on device.
- UAUTH-02 hardenedLinks, logged out, equivalent HTTPS transfer: expected reason=not_authenticated, to be verified.
- INTEG-01 hardenedLinks, signed in as alice, fresh timestamp plus intentionally invalid signature: expected reason=bad_signature, to be verified.
- POS-01 hardenedLinks, signed in as alice, fresh valid signed link for $100 transfer: expected ACTION=EXECUTED, to be verified.

Generate signed or deliberately invalidly signed payloads with automation/scripts/sign-link.py. The committed capture-run.py saves metadata, Logcat, App Links status, launch output, and screenshot to experiments/evidence/<case>_<run>_<flavor>. It does not assign outcomes. Review and commit actual generated evidence, then notify Ashley with the GitHub commit and exact evidence paths.

## Execution and interpretation

Run on a booted API 33 Android emulator. Install EvilDemo plus ONE BankDemo flavor at a time; reset app between cases to restore initial balances and session. Authenticate deliberately as required; do not assume persisted login. Explicit-component ACTION_VIEW isolates BankDemo application authorization; implicit ACTION_VIEW is required for routing and interception claims. A successful activity launch alone is not a security bypass.

For App Links, bankdemo.test is reserved; live DNS and trusted HTTPS hosting remain unresolved. Save actual Android 'pm get-app-links' output and only claim verified when the device reports verified. Static JSON or manifest inspection does not establish live verification. Another teammate must independently reproduce runtime behavior to satisfy #8. Isha retains NFC ownership under #6.

The demo HMAC key is present in the APK; this is a teaching mechanism, not production sender authentication. Intent redirection has no implemented forwarding sink; classify scope honestly.

## Ashley's next steps

After receiving committed device evidence, validate that each row points to files, update the 17-column CSV and 4x5 matrix, maintain evidence naming, and summarize outcomes and limitations for the interim/final report. Keep unperformed cases marked Not run.
