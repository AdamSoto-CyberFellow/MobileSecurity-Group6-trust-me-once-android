> **October 27 update:** Real public-host App Links verification and a fresh API 33 runtime run passed. See [current reproduction evidence and teammate next steps](applinks-runtime-reproduction-2026-10-27.md). Earlier `bankdemo.test` results below remain historical; independent human runtime sign-off remains pending.

# Getting our Android test environment ready

I'm using this guide to keep our setup consistent before we start testing deep links. Our baseline is Android 13 (API 33), with one BankDemo flavor installed alongside EvilDemo.

## Current status

The setup instructions and verification script are in place, and the Android modules (BankDemo and EvilDemo) are now committed under `android/`. Build and install steps are in section 7. Check the validation section below for what has actually been run on hardware.

## Cloud validation on Windows ARM

If your PC cannot run the API 33 emulator, use GitHub Actions instead. These
cloud runs do not require Android Studio, a local emulator, or your phone.

1. Open the repository's **Actions** tab.
2. Choose **API 33 deep-link priority experiments** for the four authorization
   cases, or **Fresh API 33 App Links and authorization reproduction** to also
   check public-host domain verification and implicit link routing.
3. Select **Run workflow** and the branch to test. Use the PR branch for changes
   that are not yet merged into `main`.
4. Open the completed run's summary and download its **Artifacts**:
   `issue-5-api33-evidence-<run-id>` or `fresh-api33-<run-id>-<attempt>`.

Both workflows upload evidence even on failure and retain artifacts for 90 days.
They do not commit evidence or push branches. Review the captured source commit,
logs, screenshots and assertions before manually preserving selected evidence in
the repository. Cloud CI is not independent human teammate sign-off or physical
NFC evidence. The local setup below is optional when using this cloud workflow.

## 1. Install Android Studio

Download Android Studio from https://developer.android.com/studio and complete the Standard setup wizard. On a Mac, check About This Mac first: Apple Silicon needs the Apple Silicon download; Intel needs a supported Intel download.

Open SDK Manager from More Actions on the welcome screen, or Tools from an open project. Record the SDK Location. Under SDK Platforms, install Android 13 / API 33 (the emulator baseline) **and Android 14 / API 34** (the project `compileSdk`). Under SDK Tools, install Android SDK Platform-Tools, Android Emulator, and Android SDK Build-Tools 34.0.0. The apps compile against API 34 and still install and run on the API 33 emulator because `minSdk` is 24.

## 2. Create our emulator

Open Device Manager and create a virtual device with these settings:

| Setting | Baseline |
|---|---|
| AVD name | BankDemo_API_33 |
| Device profile | Pixel 6 |
| Android version | Android 13 |
| API level | 33 |
| Image type | Google APIs |
| Apple Silicon architecture | arm64-v8a |
| Intel architecture | x86_64 |
| Memory, storage, graphics | Start with the defaults; record actual values |

Download the selected image, finish creating the device, and press Play. Wait for the Android home screen. I want us to record the actual image and configuration rather than assume everyone's defaults match.

## 3. Make ADB available

On macOS, the default SDK location is below. If SDK Manager shows another location, use that instead.

```bash
export ANDROID_HOME="$HOME/Library/Android/sdk"
export PATH="$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator:$PATH"
adb version
adb devices -l
```

These exports apply to this Terminal session. Save them in your shell profile only if you want them available in future sessions.

The emulator should appear with the status `device`. With only one device connected, check:

```bash
adb shell getprop ro.build.version.release
adb shell getprop ro.build.version.sdk
```

Expected output: `13`, followed by `33`.

## 4. Run the setup check

From the repository root:

```bash
bash automation/scripts/check-android-setup.sh
```

If more than one device is connected, specify the emulator serial shown by `adb devices`:

```bash
bash automation/scripts/check-android-setup.sh emulator-5554
```

The script checks API 33 and boot completion, writes a unique Logcat message, and confirms the message was captured. It saves the environment and filtered log under `work/setup-evidence/`. That folder is ignored by Git so we can review local evidence before publishing it. It does not wipe the emulator or clear its logs.

On Windows, use Git Bash with ANDROID_HOME set to the SDK location, or perform the ADB and Logcat checks manually in your preferred terminal. The emulator system-image architecture should match the host.

## 5. Record our versions

Copy this table into the issue or a reviewed evidence note, filling in observed values:

| Item | Observed value |
|---|---|
| Check date | Pending |
| Host OS and processor | Pending |
| Android Studio version | Pending — About Android Studio |
| Android SDK location | Pending — SDK Manager |
| Platform-tools version | Pending — adb version |
| Emulator version | Pending — emulator -version |
| AVD name and device profile | Pending |
| Image package, revision, and ABI | Pending — SDK Manager / Device Manager |
| Emulator RAM, storage, and graphics | Pending — Device Manager |
| Android version and API | Pending — getprop checks |
| Project Gradle JDK | 17 (Android Studio bundled JDK 17 recommended) |
| Android Gradle plugin and Gradle wrapper | AGP 8.6.1 · Gradle wrapper 8.9 (committed) |
| Source commit | Recorded by the check script |

The JDK bundled with Android Studio isn't automatically proof of which JDK our project uses. We'll record the selected Gradle JDK once the Android project is committed.

## 6. Have a teammate repeat it

A second teammate should clone the repo, follow this guide, and run the setup check. Record their date, host architecture, source commit, and result. If their hardware requires a different image architecture, note that in the evidence.

## 7. Build and install the apps

The Android project lives in `android/` and uses the committed Gradle wrapper, so
you do not install Gradle yourself. Open `android/` in Android Studio and let it
sync, or use the wrapper from the command line.

### Project toolchain (committed)

| Item | Value |
|---|---|
| Gradle wrapper | 8.9 |
| Android Gradle plugin | 8.6.1 |
| Kotlin | 1.9.24 |
| compileSdk / targetSdk | 34 |
| minSdk | 24 |
| Gradle JDK | 17 (select a JDK 17 installation explicitly) |

### VS Code: Java 25 / Gradle 8.9 import warning

Gradle 8.9 cannot run on Java 25. Keep the committed Gradle wrapper and select
JDK 17 for Gradle instead of upgrading Gradle to match the editor's Java runtime.

1. Press **Ctrl+,**, select **Workspace**, and search for
   `java.import.gradle.java.home`.
2. Set it to your installed JDK 17 directory, which contains `bin\java.exe`;
   do not select the executable itself.
3. Run **Developer: Reload Window** from the command palette.

Leave `java.jdt.ls.java.home` unchanged: VS Code's Java language server can need
a newer Java runtime than the Gradle importer.

To check the wrapper from the repository root in PowerShell, without changing
global Java settings:

```powershell
$env:JAVA_HOME = 'C:\path\to\jdk-17'
$env:Path = "$env:JAVA_HOME\bin;$env:Path"
.\android\gradlew.bat --version
```

Replace the example path with your JDK 17 directory. The output should show
Gradle 8.9 and Launcher JVM 17.

### Command-line build and install

Install **one** BankDemo flavor at a time alongside EvilDemo. The BankDemo tasks
are named per flavor and build type, e.g. `installCustomSchemeDebug`.

```bash
cd android

# Pick exactly one BankDemo flavor:
./gradlew :bankdemo:installCustomSchemeDebug
# ./gradlew :bankdemo:installUnverifiedWebDebug
# ./gradlew :bankdemo:installVerifiedLinksDebug
# ./gradlew :bankdemo:installHardenedLinksDebug

# Always install the adversary app too:
./gradlew :evildemo:installDebug
```

To switch BankDemo flavors, uninstall first so routing comparisons stay clean
(all flavors share the `com.group6.bankdemo` package):

```bash
adb uninstall com.group6.bankdemo
```

Launch BankDemo (the launcher is "BankDemo (<flavor>)") and EvilDemo from the app
drawer, or:

```bash
adb shell monkey -p com.group6.bankdemo -c android.intent.category.LAUNCHER 1
adb shell monkey -p com.group6.evildemo -c android.intent.category.LAUNCHER 1
```

### Signing

BankDemo is signed with the committed shared debug key at
`android/app-signing/bankdemo-shared-debug.keystore` (store/key password
`bankdemo`). This is a **demo key only** so that every teammate produces the same
signing fingerprint and the single `domain/.well-known/assetlinks.json` verifies
for everyone. EvilDemo uses the default per-machine debug key.

### Verify App Links (verifiedLinks / hardenedLinks)

After the HTTPS host is serving `assetlinks.json` (see `domain/README.md`):

```bash
adb shell pm verify-app-links --re-verify com.group6.bankdemo
adb shell pm get-app-links com.group6.bankdemo
```

Record the reported status. A manual handler choice is not verification.

### Have a teammate repeat it

A second teammate clones the repo, follows this section, installs one flavor plus
EvilDemo, and confirms both launch on the API 33 emulator. Record their date,
host architecture, and source commit.

## Troubleshooting

- **ADB not found:** Check the SDK Location and ANDROID_HOME. Platform-Tools must be installed.
- **No connected device:** Start the emulator and wait for its home screen, then run adb devices again.
- **Device is offline:** Wait for boot completion. If it stays offline, stop the emulator and use Cold Boot from Device Manager.
- **Wrong API:** Select the API 33 AVD. A newer Android image doesn't satisfy our baseline check.
- **More than one device:** Pass the emulator serial to the script.
- **Emulator won't start:** Check that the system-image architecture matches your processor and that enough memory and disk space are available.
- **Missing Logcat marker:** Rerun the check after boot completes and inspect the saved filtered log.

## Validation

Initial host inspection on October 6, 2026: macOS 26.5.2, arm64. Android Studio and the default Android SDK directory were absent before setup began. Android command-line tools were installed through Homebrew, with SDK root `/opt/homebrew/share/android-commandlinetools`. Android Studio installation failed with `No space left on device`. The API 33 image, emulator, ADB, and Logcat runtime checks have not been completed. Free disk space before retrying installation. These instructions alone do not count as a passed emulator test.

Repository checks: the verification script passes Bash syntax checking, and the changes pass `git diff --check`. The Android modules are committed and the build/install steps are documented in section 7. The remaining human sign-off for issue #1 is a live run on the API 33 emulator and a teammate reproduction on a clean machine; record both in this file when done.

## References

- [Gradle 8.9 Java compatibility](https://docs.gradle.org/8.9/userguide/compatibility.html)
- [Install Android Studio](https://developer.android.com/studio/install)
- [Create and manage virtual devices](https://developer.android.com/studio/run/managing-avds)
- [Android Debug Bridge](https://developer.android.com/tools/adb)
- [Logcat command-line tool](https://developer.android.com/tools/logcat)
