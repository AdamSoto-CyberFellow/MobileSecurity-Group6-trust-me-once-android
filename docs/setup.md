# Getting our Android test environment ready

I'm using this guide to keep our setup consistent before we start testing deep links. Our baseline is Android 13 (API 33), with one BankDemo flavor installed alongside EvilDemo.

## Current status

The setup instructions and verification script are in place. Check the validation section below for what has actually been run. App build and install checks will be added when the Android modules are available.

## 1. Install Android Studio

Download Android Studio from https://developer.android.com/studio and complete the Standard setup wizard. On a Mac, check About This Mac first: Apple Silicon needs the Apple Silicon download; Intel needs a supported Intel download.

Open SDK Manager from More Actions on the welcome screen, or Tools from an open project. Record the SDK Location. Under SDK Platforms, install Android 13 / API 33. Under SDK Tools, install Android SDK Platform-Tools, Android Emulator, and Android SDK Build-Tools. We'll record the exact project build-tools version when the apps exist.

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
| Project Gradle JDK | Pending — Android project configuration |
| Android Gradle plugin and Gradle wrapper | Pending — committed project files |
| Source commit | Recorded by the check script |

The JDK bundled with Android Studio isn't automatically proof of which JDK our project uses. We'll record the selected Gradle JDK once the Android project is committed.

## 6. Have a teammate repeat it

A second teammate should clone the repo, follow this guide, and run the setup check. Record their date, host architecture, source commit, and result. If their hardware requires a different image architecture, note that in the evidence.

## 7. Finish the app checks when the modules are ready

Once BankDemo and EvilDemo are committed:

- Open android/ in Android Studio and synchronize the project.
- Record the actual Gradle JDK, wrapper, and Android Gradle plugin versions.
- Build and install both apps using the committed Gradle wrapper / Android Studio.
- Confirm both launch on the API 33 emulator.
- Add the validated build commands here.
- Have a teammate repeat the build and install steps.

I'm leaving the build commands pending until we have real modules to verify them against.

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

Repository checks: the verification script passes Bash syntax checking, and the changes pass `git diff --check`. Issue #1 remains open pending actual emulator validation, teammate reproduction, and app build/install checks.

## References

- [Install Android Studio](https://developer.android.com/studio/install)
- [Create and manage virtual devices](https://developer.android.com/studio/run/managing-avds)
- [Android Debug Bridge](https://developer.android.com/tools/adb)
- [Logcat command-line tool](https://developer.android.com/tools/logcat)
