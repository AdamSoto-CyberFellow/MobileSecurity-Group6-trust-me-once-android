# Real HTTPS App Links reproduction

The public test host is `adamsoto-cyberfellow.github.io`. Its dedicated user Pages
repository serves `https://adamsoto-cyberfellow.github.io/.well-known/assetlinks.json`
with HTTPS and no redirect. Hosting source:
https://github.com/AdamSoto-CyberFellow/adamsoto-cyberfellow.github.io

## Why this host

`bankdemo.test` remains the default local experiment hostname. The prior API 33
run reported `legacy_failure`; the local HTTPS outline was never validated.
A reserved `.test` host needs custom DNS and a CA trusted by the OS verifier.
Installing a user CA alone is not demonstrated to satisfy that verifier.
A project GitHub Pages path cannot serve a host-root association file. The user
Pages repository supplies the required root path without changing emulator trust
or forcing a verified state. No paid domain is required.

## Reproduce on a fresh API 33 device

Use JDK 17, compile SDK 34 and build-tools 34.0.0. From repository root:

```sh
export BANKDEMO_LINK_HOST=adamsoto-cyberfellow.github.io
(cd android && bash gradlew assembleDebug -PlinkHost="$BANKDEMO_LINK_HOST" --no-daemon)
python3 automation/scripts/verify-app-links.py
python3 automation/scripts/run-priority-suite.py
```

The first script uninstalls BankDemo, installs EvilDemo and each of verifiedLinks
and hardenedLinks in turn, resets verification to **0** (never forces success),
requests re-verification and polls for exact `verified`. It saves HTTPS response,
device fingerprint, APK digest, state polls, unrestricted implicit command,
resolved activity, Logcat and screenshots. It fails if verification or routing
fails. Both flavors must resolve to BankDemo with EvilDemo present. The verified
flavor executes the synthetic logged-out transfer; hardened blocks it.
The second script runs the four existing explicit authorization controls.
These scripts clear/uninstall synthetic demo app data on the selected ADB device.
Use a dedicated emulator; connect only the intended device.

The `Fresh API 33 App Links and authorization reproduction` workflow uses a fresh
Pixel 2 profile on Ubuntu 24.04, no emulator snapshot, and no evidence from prior
runs. Artifacts include failures and remain available for 90 days. CI uses a clean
checkout of the tested commit. Re-running CI is infrastructure reproduction, not
a second person's independent runtime verification. A teammate must personally
run these steps, review the evidence and attest their own identity and environment
before #8's independent-human gate can close. Nobody signs off as Ashley.

## Signing and consistency

Both apps, all web manifests, EvilDemo payloads and link-signing helpers use the
same selected hostname. Gradle takes `-PlinkHost=...`; Python takes
`BANKDEMO_LINK_HOST`. Defaults remain `bankdemo.test`.
The association covers `com.group6.bankdemo` and the committed shared demo signing
key. Every teammate using that key has the same fingerprint. For a different key,
extract its SHA-256 signing certificate fingerprint, add it to the association
in BOTH repositories, publish, and reinstall/reverify. Never associate EvilDemo.
The shared key and HMAC are public demonstration material, never production keys.

## Failure handling

Inspect `experiments/evidence/app-links/status.json` and flavor poll files.
Confirm HTTP 200, application/json, no redirects, identical association contents,
correct APK certificate, network access and matching manifest host. Do not use
`pm set-app-links ... 1`, user selections, `-n`, or `-p` as routing evidence.
An observed `verified` on an emulator is device proof for that image, not a
physical-handset run or independent teammate attestation.

Android requirements: https://developer.android.com/training/app-links/verify-applinks
