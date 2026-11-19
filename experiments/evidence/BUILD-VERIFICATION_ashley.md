# Build Verification — Issue #8 (compile stage)

**Verified by:** Ashley Samuda (@ans711-tech)
**Date:** 2026-10-25
**Source commit:** d8b1b84884861a7a63d7fd9db4c306020f968522
**Branch built from:** main

## Result

`./gradlew assembleDebug` — **BUILD SUCCESSFUL**. All four BankDemo flavors and
EvilDemo compiled cleanly from main. This satisfies the first definition-of-done
item for #8 ("All four flavors compile from main"), independently verified by a
second teammate (not the code author) on a clean machine.

## APKs produced

- bankdemo/build/outputs/apk/customScheme/debug/bankdemo-customScheme-debug.apk
- bankdemo/build/outputs/apk/hardenedLinks/debug/bankdemo-hardenedLinks-debug.apk
- bankdemo/build/outputs/apk/unverifiedWeb/debug/bankdemo-unverifiedWeb-debug.apk
- bankdemo/build/outputs/apk/verifiedLinks/debug/bankdemo-verifiedLinks-debug.apk
- evildemo/build/outputs/apk/debug/evildemo-debug.apk

## Environment

- OS: Windows 11 on ARM (Qualcomm Snapdragon X / Oryon)
- JDK: Microsoft OpenJDK 17.0.21 (aarch64)
- Gradle: 8.9 (committed wrapper)
- compileSdk 34, build-tools 34.0.0

## Note on scope

The emulator smoke-tests (#8 Steps 3-7) were NOT run on this machine: the Android
Studio emulator is not supported on Windows-on-ARM, so those steps are handed off
to a teammate with x86 hardware. See the hand-off note on the PR / issue #8.
