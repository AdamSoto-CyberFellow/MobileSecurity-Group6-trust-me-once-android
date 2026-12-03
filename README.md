# Trust Me Once: Android Deep-Link Security

**Mobile Security Final Project — Group 6**

**Team:** Adam Soto · Isha Dave · Ashley Samuda

**Research focus:** Android deep-link routing, domain verification, and application-level authorization.

## Findings at a glance

**Verified link delivery and transfer authorization are separate decisions.** Android selected BankDemo for both verified builds, but only the hardened build rejected the tested signed-out and altered transfer requests. A valid signed-in transfer still succeeded.

A deep link is an address that opens a particular screen or requests an action in an app. **We change BankDemo's build configuration, link format, and website association. We do not modify Android.** The software comparison uses Android 13 (API 33). NFC is a separate delivery-channel comparison on one phone.

| Test area | Custom scheme | Unverified HTTPS | Verified links | Hardened links |
|---|---|---|---|---|
| Competing-handler routing | Vulnerable | Inconclusive | Resistant | Resistant |
| Signed-out transfer | Vulnerable | Vulnerable | Vulnerable | Resistant |
| Amount tampering | Vulnerable | Vulnerable | Vulnerable | Resistant |
| Physical NFC delivery | Not run | Not run | Vulnerable | Not run |

Outcomes apply to the documented test conditions. The unverified HTTPS routing run stopped at Chrome's setup screen. Routing trials use implicit intents; application-enforcement trials explicitly target BankDemo and make no routing claim.

## Evidence and review materials

- [Results matrix](experiments/README.md) and [primary raw evidence](experiments/evidence/closeout-43107646565/).
- [Software validation closeout](docs/software-validation-closeout-2026-11-11.md): 12 applicable software matrix trials and four priority controls.
- [Fresh teammate reproduction, November 28](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/actions/runs/46156606376) and [Ashley's independent evidence review](https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android/issues/20#issuecomment-7241558435). All four priority controls matched the original outcomes.
- [Presentation video](https://stream.nyu.edu/media/t/1_gznljf7j) and [presentation slides](https://docs.google.com/presentation/d/1yIyxsrqu8SjMS1ZpSxbhTINGg-E4TsPA/edit). The current recording is approximately 27 minutes; a version within the required 20–25 minutes is still pending.
- [Presentation, evidence viewers, and release tools](Outputs/README.md).

The repository is public. Historical planning notes and frozen release packages retain their original dates and scope; current evidence and limitations are summarized here.

## Overview

This project investigates how trust assumptions fail across the Android deep-link pipeline, from external link delivery and operating-system resolution to application routing and authorization.

A controlled Android testbed compares four progressively hardened link-handling configurations. The proposal planned five attack vectors; three software vectors apply to all four configurations, intent redirection is excluded because the target has no forwarding sink, and physical NFC delivery was measured for one configuration. Repeatable intent delivery and telemetry distinguish controls that protect link routing from application checks that prevent unauthorized actions.

The project examines two separate security decisions:

1. **Routing:** Which application receives the link?
2. **Authorization:** Should that application allow the requested action?

Successful routing to the intended application does not establish that the incoming payload or requested action is authorized.

## Research Question

> How effectively do Android domain-verification mechanisms and application-level authorization controls isolate unauthenticated or malicious deep-link intents from privileged application functionality?

## Security Configurations

BankDemo uses one shared codebase with four Gradle product flavors. All software builds use unchanged Android 13, the same package name, fake account model, and intended transfer function. The manifest intent filters select accepted links; the website association enables Android verification; the hardened application code adds enforcement before a transfer.

| Configuration | Flavor | Link handling | Application controls |
|---|---|---|---|
| Custom URI schemes | `customScheme` | `bankdemo://...` | Deliberately vulnerable baseline |
| Unverified web links | `unverifiedWeb` | HTTPS links without domain verification | Same baseline application behavior |
| Verified Android App Links | `verifiedLinks` | HTTPS links with `android:autoVerify="true"` and Digital Asset Links | Same baseline application behavior |
| Hardened App Links | `hardenedLinks` | Verified HTTPS App Links | Authentication, input validation, authorization, and safe navigation |

Shared screens, fake data, and action behavior remain consistent across configurations so comparisons focus on the security controls.

## Deep-Link Contract

This is the published contract that EvilDemo (#3), the HTTPS host (#4), the Flipper NFC payloads (#6), and the experiments (#5) all build on.

**Package name:** `com.group6.bankdemo`
**Signing certificate SHA-256** (shared demo debug key, committed):
`2F:3F:5D:A5:5A:96:AE:37:19:A3:2D:F3:61:1E:1C:0C:E4:84:46:FD:33:2E:48:52:96:F3:2B:F4:BD:53:37:22`

**Canonical routes:** default builds use `bankdemo.test`; the runtime-validated builds use `-PlinkHost=adamsoto-cyberfellow.github.io`, which substitutes that host in the HTTPS form below.

| Action | HTTPS form | Custom-scheme form |
|---|---|---|
| Transfer (protected) | `https://bankdemo.test/transfer?to=<acct>&amount=<dollars>&memo=<text>` | `bankdemo://transfer?to=<acct>&amount=<dollars>&memo=<text>` |
| View account (protected) | `https://bankdemo.test/account?id=<acct>` | `bankdemo://account?id=<acct>` |

**Hardened integrity envelope** (required by `hardenedLinks` only): add `&ts=<unixSeconds>&nonce=<random>&sig=<hex HMAC-SHA256>`, where the signature covers `transfer|to=<to>|amount=<amount>|ts=<ts>|nonce=<nonce>`. Generate a valid signed link with `automation/scripts/sign-link.py`.

Transfers debit the victim's primary account `A-1001`; `A-2001` is the attacker destination. Full details in [docs/architecture.md](docs/architecture.md); every payload has an `adb` equivalent in [automation/payloads/payloads.md](automation/payloads/payloads.md).

## Experimental Architecture

### BankDemo — Target Application

A purpose-built Android financial demonstration app containing:

- Simulated login and logout.
- Fake accounts and account ownership.
- A protected account-details screen.
- A simulated transfer action.
- An external deep-link entry point.
- Logs recording routing, security decisions, and action execution.

All accounts and transactions are simulated.

### EvilDemo — Adversary Application

A controlled test application that can:

- Register competing intent filters.
- Attempt to receive links intended for BankDemo.
- Send crafted intents.
- Modify deep-link parameters.

Intent redirection was proposed, but BankDemo has no component that forwards an attacker-supplied intent and no redirection payload was built, so the four redirection cells are excluded from the evaluated scope rather than reported as results.

### Domain Association Server

The runtime-validated public HTTPS host is `adamsoto-cyberfellow.github.io`; the default `bankdemo.test` configuration remains a separate local setup whose original verification failed. See [domain setup](domain/README.md).

It serves:

```text
https://adamsoto-cyberfellow.github.io/.well-known/assetlinks.json
```

The installed application's package name and signing certificate fingerprint match this association file. Fresh API 33 emulator runs recorded genuine `pm get-app-links` verification for both verified flavors on this host. Manually selecting a preferred handler is not treated as proof of verification, and the physical phone's domain state was not measured.

### Tools

| Tool | Purpose in this project |
|---|---|
| Android Studio | Application development and emulator management |
| API 33 Android Virtual Device | Primary experimental environment |
| ADB | App installation, intent delivery, and device-state inspection |
| Logcat | Activity, routing, and application-decision evidence |
| Python | Repeatable test execution and evidence collection |
| JADX | Static inspection of compiled applications |
| Frida | Optional; not used for the reported results |
| Flipper Zero and an NFC-capable Android device | One-flavor physical NFC delivery comparison (#6) |

## Repository Structure

```text
.
├── README.md
├── .github/workflows/      # API 33 emulator validation, fresh reproduction, Outputs checks
├── android/                # Gradle project: bankdemo (4 flavors), evildemo, demo signing key
├── automation/
│   ├── scripts/            # setup check, link signing, App Links check, priority and matrix suites
│   └── payloads/           # adb equivalents of every EvilDemo payload
├── domain/                 # assetlinks.json and hosting notes
├── hardware/               # Flipper NFC payload and phone procedure (#6)
├── experiments/
│   ├── test-plan.md
│   ├── results.csv         # one row per evidenced run
│   └── evidence/           # raw logs, screenshots, UI dumps and archived run sets
├── docs/                   # setup, architecture, closeout records, reproduction notes
└── Outputs/                # presentation, scope corrections, reproduction guide, release package
```

## Getting Started

The simplest route needs no local Android toolchain: with repository access, run **Actions → Fresh API 33 App Links and authorization reproduction → Run workflow**. For a local build, follow [docs/setup.md](docs/setup.md) with JDK 17 and the committed Gradle wrapper. Both routes are documented with exact commands in [Outputs/reproduction-and-release.md](Outputs/reproduction-and-release.md).

```bash
git clone https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android.git
cd MobileSecurity-Group6-trust-me-once-android
export BANKDEMO_LINK_HOST=adamsoto-cyberfellow.github.io
(cd android && bash gradlew assembleDebug -PlinkHost="$BANKDEMO_LINK_HOST" --no-daemon)
```

Install one BankDemo configuration at a time alongside EvilDemo; all flavors share the package name `com.group6.bankdemo`. Domain hosting is described in [domain/README.md](domain/README.md) and the experiment procedure in [experiments/test-plan.md](experiments/test-plan.md). Historical evidence can be checked offline with `python3 Outputs/verify-evidence.py`.

## Attack Vectors

| Vector | Test objective |
|---|---|
| Scheme interception / competing-handler routing | Determine whether EvilDemo can receive a link intended for BankDemo |
| Unauthenticated access | Determine whether a logged-out user can access protected data or execute a protected action |
| Parameter tampering | Determine whether modified account, recipient, or amount parameters cause unauthorized behavior |
| Intent redirection | Determine whether attacker-controlled navigation reaches an unintended component |
| Physical NFC injection | Deliver a defined payload through NFC and observe routing and authorization behavior |

For HTTPS configurations, the interception row tests competing web-link handlers rather than a custom URI scheme. Intent redirection is listed because it was proposed; it is excluded from the evaluated scope (no forwarding sink).

NFC changes the delivery channel. Its results must be interpreted alongside the routing and authorization behavior of the delivered payload.

## Test Matrix Scope

The original proposal displayed 20 cells. The evaluated scope is 12 applicable software cases (routing, unauthenticated access and amount tampering across four flavors), four explicit intent-redirection exclusions (no forwarding sink), and four supplementary NFC delivery cells. The [canonical results matrix](experiments/README.md) holds the current outcomes and evidence links. Excluded cells are not executed tests or Resistant results; unperformed supplementary cases remain Not run. Issue #6 requires a physical/software comparison for at least one flavor.

## Experimental Procedure

For each case:

1. Install the selected BankDemo configuration and EvilDemo.
2. Establish the defined login state and fake account state.
3. Reset relevant app and link-handling state.
4. Record domain-verification status where applicable.
5. Deliver the specified payload using the documented method.
6. Record the receiving application and activity.
7. Capture application decisions and resulting state.
8. Determine whether the prohibited behavior occurred.
9. Save the reproduction steps and supporting evidence.
10. Repeat according to the agreed test plan.

Equivalent logical payloads are used across configurations, with URI formats adjusted where necessary.

Routing experiments use implicit intents without forcing the destination package or activity. Authorization and amount-tampering trials use explicitly addressed BankDemo intents to isolate application decisions; they make no routing claim.

Legitimate authorized requests are also tested to confirm that security controls preserve intended functionality.

## Outcomes and Evidence

Completed, valid tests receive one of two security outcomes:

- **Vulnerable:** The defined attack causes unintended routing or unauthorized privileged behavior.
- **Resistant:** The defined attack fails to cause the prohibited behavior under the documented test conditions.

Tests that have not run or are blocked by setup failures receive no security outcome. Excluded cells are scope limitations, not passing results.

Opening an activity alone does not demonstrate authorization bypass. Evidence must show access to protected data or execution of the protected action.

Each result records:

- Test case ID and run ID.
- Source commit and BankDemo configuration.
- Emulator or device details.
- Initial authentication and account state.
- Verification and link-handling state.
- Payload and delivery method.
- Expected safe behavior.
- Receiving application and activity.
- Observed action or state change.
- Security outcome.
- Evidence location and reproduction steps.

## Team Workflow

- Keep `main` as the shared working version and the only long-lived branch.
- Create a short-lived branch for each task and delete it after merge ([branch record](docs/branch-reconciliation.md)).
- Link changes to a GitHub issue.
- Submit a pull request describing the change and its validation.
- Have another teammate review changes before merging.
- Update setup instructions when environment requirements change.
- Retain evidence connecting experimental results to the tested source commit.

Team contributions:

| Team member | Main contributions |
|---|---|
| Adam Soto | Repository, environment setup, domain verification, and integration |
| Isha Dave | BankDemo, build flavors, application security checks, and physical-phone NFC/software comparison |
| Ashley Samuda | EvilDemo, payloads, test procedures, report review, and independent CI reproduction/evidence inspection |

The final report includes a Team Participation section describing each member's contributions.

## Submission status

The final report is six pages including references. The presentation slides and video are linked above; the video still needs trimming to the 20–25 minute requirement. Team review of the final report and presentation remains part of submission preparation.

## Scope and Limitations

**This is an educational research testbed, not production banking software.** Accounts and transactions are simulated, several flavors are deliberately vulnerable, and the committed signing key and embedded HMAC key are demonstration credentials only. Do not reuse them for a real service.

This is a controlled comparative experiment using purpose-built applications. It does not measure the prevalence of deep-link vulnerabilities in production Android applications.

Results apply to the tested configurations, payloads, device environment, and initial state. Differences across Android versions and user link-handling settings may affect routing behavior.

NFC is a supplementary delivery mechanism measured for one flavor (`verifiedLinks`) on one phone. No hardened NFC result is claimed. Account-ownership, freshness, and nonce checks were implemented but not independently isolated in trials. Four proposed intent-redirection cases were excluded because BankDemo has no forwarding sink.

## References

1. Android Developers. [Create Deep Links to App Content](https://developer.android.com/training/app-links/create-deeplinks).
2. Android Developers. [Verify Android App Links](https://developer.android.com/training/app-links/verify-applinks).
3. OWASP Foundation. [MASTG-TEST-0393: Use of Unverified App Links](https://mas.owasp.org/MASTG/tests/android/MASVS-PLATFORM/MASTG-TEST-0393/).
