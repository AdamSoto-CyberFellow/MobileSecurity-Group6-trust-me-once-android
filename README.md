# Trust Me Once: Android Deep-Link Security

**Mobile Security Final Project — Group 6**

**Team:** Adam Soto · Isha Dave · Ashley Samuda

**Research focus:** Android deep-link routing, domain verification, and application-level authorization.

## Project Status

The testbed is implemented and the [software validation closeout](docs/software-validation-closeout-2026-11-11.md) records 12 applicable software matrix trials and four priority controls passing on a fresh API 33 emulator. Four intent-redirection cells are excluded because the target has no forwarding sink. See the [canonical results matrix](experiments/README.md) and [raw run evidence](experiments/evidence/closeout-43107646565/). Independent human teammate sign-off remains open. Isha's one-flavor NFC/software comparison is integrated from PRs #13–#15; it satisfies #6's experimental minimum without claiming hardened NFC or phone domain verification.

## Presentation and release preparation

See [Outputs](Outputs/README.md) for the timed software narration, historical evidence viewer, case index, scope/report corrections, reproduction guide and curated release packager. Human narration/recording, independent teammate runtime attestation, shared-document integration and team publication decisions remain explicit acceptance gates.

## Overview

This project investigates how trust assumptions fail across the Android deep-link pipeline, from external link delivery and operating-system resolution to application routing and authorization.

A controlled Android testbed will compare four progressively hardened link-handling configurations against five planned attack vectors. Repeatable intent delivery and telemetry will help distinguish controls that protect link routing from application checks that prevent unauthorized actions.

The project examines two separate security decisions:

1. **Routing:** Which application receives the link?
2. **Authorization:** Should that application allow the requested action?

Successful routing to the intended application does not establish that the incoming payload or requested action is authorized.

## Research Question

> How effectively do Android domain-verification mechanisms and application-level authorization controls isolate unauthenticated or malicious deep-link intents from privileged application functionality?

## Security Configurations

BankDemo will use one shared codebase with four Gradle product flavors.

| Configuration | Proposed flavor | Link handling | Application controls |
|---|---|---|---|
| Custom URI schemes | `customScheme` | `bankdemo://...` | Deliberately vulnerable baseline |
| Unverified web links | `unverifiedWeb` | HTTPS links without domain verification | Same baseline application behavior |
| Verified Android App Links | `verifiedLinks` | HTTPS links with `android:autoVerify="true"` and Digital Asset Links | Same baseline application behavior |
| Hardened App Links | `hardenedLinks` | Verified HTTPS App Links | Authentication, input validation, authorization, and safe navigation |

Shared screens, fake data, and action behavior will remain consistent across configurations so comparisons focus on the security controls.

## Deep-Link Contract

This is the published contract that EvilDemo (#3), the HTTPS host (#4), the Flipper NFC payloads (#6), and the experiments (#5) all build on.

**Package name:** `com.group6.bankdemo`
**Signing certificate SHA-256** (shared demo debug key, committed):
`2F:3F:5D:A5:5A:96:AE:37:19:A3:2D:F3:61:1E:1C:0C:E4:84:46:FD:33:2E:48:52:96:F3:2B:F4:BD:53:37:22`

**Canonical routes:**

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

A controlled test application that will:

- Register competing intent filters.
- Attempt to receive links intended for BankDemo.
- Send crafted intents.
- Modify deep-link parameters.
- Exercise defined intent-redirection scenarios.

### Domain Association Server

The runtime-validated public HTTPS host is `adamsoto-cyberfellow.github.io`; the default `bankdemo.test` configuration remains a separate local setup whose original verification failed. See [domain setup](domain/README.md).

It will serve:

```text
https://adamsoto-cyberfellow.github.io/.well-known/assetlinks.json
```

The local hosting approach must be validated on the emulator before it is treated as working infrastructure. The installed application's package name and signing certificate fingerprint must match the domain association file.

Actual Android domain-verification status will be retained as evidence. Manually selecting a preferred handler will not be treated as proof of verification.

### Tools

| Tool | Planned purpose |
|---|---|
| Android Studio | Application development and emulator management |
| API 33 Android Virtual Device | Primary experimental environment |
| ADB | App installation, intent delivery, and device-state inspection |
| Logcat | Activity, routing, and application-decision evidence |
| Python | Repeatable test execution and evidence collection |
| JADX | Static inspection of compiled applications |
| Frida | Runtime observation where additional instrumentation is needed |
| Flipper Zero and an NFC-capable Android device | Supplementary physical NFC delivery, if included |

## Planned Repository Structure

The following structure will be created as implementation progresses:

```text
.
├── README.md
├── .gitignore
├── android/
│   ├── gradle/
│   ├── gradlew
│   ├── gradlew.bat
│   ├── settings.gradle.kts
│   ├── build.gradle.kts
│   ├── bankdemo/
│   └── evildemo/
├── automation/
│   ├── scripts/
│   ├── payloads/
│   └── frida/
├── domain/
│   ├── .well-known/
│   │   └── assetlinks.json
│   └── README.md
├── experiments/
│   ├── test-plan.md
│   ├── results.csv
│   └── evidence/
└── docs/
    ├── setup.md
    ├── architecture.md
    └── demo-outline.md
```

## Getting Started

Start with our [development environment setup guide](docs/setup.md). It covers the API 33 emulator, ADB, Logcat, and a repeatable setup check. App build instructions will be added after the Android modules are available.

### 1. Clone the Repository

```bash
git clone https://github.com/AdamSoto-CyberFellow/MobileSecurity-Group6-trust-me-once-android.git
cd MobileSecurity-Group6-trust-me-once-android
```

### 2. Prepare the Development Environment

- Install Android Studio.
- Install the Android SDK and platform tools.
- Create an API 33 Android Virtual Device.
- Record the emulator image and configuration.
- Record the JDK, Android Gradle plugin, and SDK versions used by the project.
- Use the committed Gradle wrapper for builds.

### 3. Open the Android Project

Once the Android project is committed, open the `android/` directory in Android Studio and synchronize the project.

Install one BankDemo configuration at a time alongside EvilDemo to avoid competing BankDemo installations affecting routing comparisons.

### 4. Configure Domain Verification

Follow the hosting instructions that will be added to `domain/README.md`.

Confirm:

- The emulator can resolve and securely reach the selected host.
- The association file matches the installed package and signing certificate.
- Android reports the domain as verified.
- Verification and user link-handling state are recorded for each relevant test.

### 5. Run the First Experiment

Follow the procedure that will be added to `experiments/test-plan.md`.

The first experiment will compare a logged-out request for a protected action against the vulnerable and hardened configurations.

## Attack Vectors

| Vector | Test objective |
|---|---|
| Scheme interception / competing-handler routing | Determine whether EvilDemo can receive a link intended for BankDemo |
| Unauthenticated access | Determine whether a logged-out user can access protected data or execute a protected action |
| Parameter tampering | Determine whether modified account, recipient, or amount parameters cause unauthorized behavior |
| Intent redirection | Determine whether attacker-controlled navigation reaches an unintended component |
| Physical NFC injection | Deliver a defined payload through NFC and observe routing and authorization behavior |

For HTTPS configurations, the interception row will test competing web-link handlers rather than a custom URI scheme.

NFC changes the delivery channel. Its results must be interpreted alongside the routing and authorization behavior of the delivered payload.

## Planned Test Matrix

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

Equivalent logical payloads will be used across configurations, with URI formats adjusted where necessary.

Routing experiments will use implicit intents without forcing the destination package or activity. Explicit intents may be used in separately identified component-access tests.

Legitimate authorized requests will also be tested to confirm that security controls preserve intended functionality.

## Outcomes and Evidence

Completed, valid tests will receive one of two security outcomes:

- **Vulnerable:** The defined attack causes unintended routing or unauthorized privileged behavior.
- **Resistant:** The defined attack fails to cause the prohibited behavior under the documented test conditions.

Tests that have not run or are blocked by setup failures will not receive a security outcome.

Opening an activity alone does not demonstrate authorization bypass. Evidence must show access to protected data or execution of the protected action.

Each result will record:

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

## First Technical Milestone

The initial milestone is complete when:

- [ ] All three teammates can clone and build the project.
- [ ] BankDemo and EvilDemo run on the API 33 emulator.
- [ ] BankDemo supports simulated login/logout and one protected action.
- [ ] A crafted logged-out request executes the action in a vulnerable configuration.
- [ ] The hardened configuration blocks the equivalent request.
- [ ] A legitimate authorized request still succeeds.
- [ ] Android App Links verification is independently confirmed.
- [ ] Logs show the receiving activity and whether the action executed.
- [ ] A second teammate reproduces the results using the repository instructions.

## Team Workflow

- Keep `main` as the shared working version.
- Create a short-lived branch for each task.
- Link changes to a GitHub issue.
- Submit a pull request describing the change and its validation.
- Have another teammate review changes before merging.
- Update setup instructions when environment requirements change.
- Retain evidence connecting experimental results to the tested source commit.

Proposed initial responsibilities, subject to team agreement:

| Team member | Initial focus |
|---|---|
| Adam Soto | Repository, environment setup, domain verification, and integration |
| Isha Dave | BankDemo, build flavors, and application security checks |
| Ashley Samuda | EvilDemo, payloads, test procedures, and evidence collection |

All team members will contribute to testing, analysis, writing, and the demonstration.

## Schedule

| Milestone | Target | Primary output |
|---|---|---|
| Proposal | Week 7 | Approved research scope and experimental plan |
| Interim draft | Week 11 | Implemented testbed and preliminary results |
| Final report and presentation | Week 15 | Completed analysis, report, repository, and demonstration |

## Final Deliverables

- BankDemo with four security configurations.
- EvilDemo with controlled attack scenarios.
- Python test automation; Frida is optional and not required for the reported results.
- HTTPS and Digital Asset Links configuration.
- Results matrix supported by reproducible evidence.
- A 10-page analytical report.
- A 20–25 minute video demonstration.
- Reviewed source/evidence with build and reproduction instructions. Public publication or an approved private submission alternative remains a team decision; see [release/access checklist](Outputs/reproduction-and-release.md).

## Planned Report Outline

1. Introduction, objective, and research question.
2. Problem statement and trust boundaries.
3. Background and related work.
4. Experimental architecture.
5. Methodology and test design.
6. Results and supporting telemetry.
7. Analysis of routing and authorization controls.
8. Limitations and remediation guidance.
9. Conclusion.
10. References.

## Scope and Limitations

This is a controlled comparative experiment using purpose-built applications. It does not measure the prevalence of deep-link vulnerabilities in production Android applications.

Results will apply to the tested configurations, payloads, device environment, and initial state. Differences across Android versions and user link-handling settings may affect routing behavior.

NFC is a supplementary delivery mechanism, subject to the final scope decision.

## References

1. Android Developers. [Create Deep Links to App Content](https://developer.android.com/training/app-links/create-deeplinks).
2. Android Developers. [Verify Android App Links](https://developer.android.com/training/app-links/verify-applinks).
3. OWASP Foundation. [MASTG-TEST-0393: Use of Unverified App Links](https://mas.owasp.org/MASTG/tests/android/MASVS-PLATFORM/MASTG-TEST-0393/).
