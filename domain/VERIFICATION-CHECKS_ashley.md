# App Links Pre-Checks — Issue #4 (file-level verification)

**Checked by:** Ashley Samuda (@ans711-tech)
**Date:** 2026-10-25
**Source commit:** d8b1b84884861a7a63d7fd9db4c306020f968522

These are the parts of #4 that can be confirmed WITHOUT a device/emulator. They
confirm the association file and manifests are correct, so the live verification
(which needs x86 hardware) can proceed with confidence the files aren't the problem.

## assetlinks.json — correct

`domain/.well-known/assetlinks.json` checked against the published Deep-Link Contract:

- package_name: `com.group6.bankdemo` — matches
- sha256_cert_fingerprints: matches the committed shared-debug fingerprint
  `2F:3F:5D:A5:5A:96:AE:37:19:A3:2D:F3:61:1E:1C:0C:E4:84:46:FD:33:2E:48:52:96:F3:2B:F4:BD:53:37:22`
- relation: `delegate_permission/common.handle_all_urls`, namespace: `android_app` — correct

## Manifest App Links config — present and correct

- `verifiedLinks` flavor: `android:autoVerify="true"` + https host `bankdemo.test` — present
- `hardenedLinks` flavor: `android:autoVerify="true"` + https host `bankdemo.test` — present
- `unverifiedWeb` flavor: `bankdemo.test` links but no `autoVerify` — correct (intended unverified baseline)

## NOT done on this machine (handed off)

The live verification steps need a running device/emulator, which is unsupported on
this Windows-on-ARM laptop. Handed to a teammate with x86 hardware:
- Host assetlinks.json over HTTPS and validate on emulator
- `adb shell pm set-app-links` / `verify-app-links --re-verify`
- `adb shell pm get-app-links` reports domain **verified** (capture as evidence)
