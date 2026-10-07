#!/usr/bin/env bash
set -euo pipefail

# I keep this check separate from the attack tests so we know the emulator works first.
sdk="${ANDROID_HOME:-${ANDROID_SDK_ROOT:-$HOME/Library/Android/sdk}}"
adb="$sdk/platform-tools/adb"
if [[ ! -x "$adb" ]]; then
  echo "I couldn't find ADB at $adb. Set ANDROID_HOME to your SDK folder and try again." >&2
  exit 1
fi
serial="${1:-}"
if [[ -z "$serial" ]]; then
  devices=( $("$adb" devices | awk 'NR > 1 && $2 == "device" {print $1}') )
  if [[ ${#devices[@]} -ne 1 ]]; then
    echo "Start one emulator, or pass its serial as the first argument." >&2
    "$adb" devices -l
    exit 1
  fi
  serial="${devices[0]}"
fi
if [[ "$serial" != emulator-* ]]; then
  echo "This setup check expects an emulator serial, such as emulator-5554." >&2
  exit 1
fi
api=$("$adb" -s "$serial" shell getprop ro.build.version.sdk | tr -d '\r')
if [[ "$api" != 33 ]]; then
  echo "This emulator reports API $api. Our baseline needs API 33." >&2
  exit 1
fi
boot=$("$adb" -s "$serial" shell getprop sys.boot_completed | tr -d '\r')
if [[ "$boot" != 1 ]]; then
  echo "The emulator is still starting. Wait for the home screen and try again." >&2
  exit 1
fi
# I save each run locally so we can review it before adding evidence to GitHub.
root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
out="$root/work/setup-evidence/$(date -u +%Y%m%dT%H%M%SZ)-$$"
mkdir -p "$out"
{
  echo "Checked at: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "Source commit: $(git -C "$root" rev-parse HEAD)"
  echo "Device serial: $serial"
  echo "Host architecture: $(uname -m)"
  "$adb" version
  for property in ro.build.version.release ro.build.version.sdk ro.product.cpu.abi ro.build.fingerprint; do
    echo "$property: $("$adb" -s "$serial" shell getprop "$property" | tr -d '\r')"
  done
  if [[ -x "$sdk/emulator/emulator" ]]; then
    "$sdk/emulator/emulator" -version
  fi
} > "$out/environment.txt"
marker="API 33 setup check $(date -u +%Y%m%dT%H%M%SZ)-$$"
"$adb" -s "$serial" shell log -p i -t BankDemoSetup "$marker"
"$adb" -s "$serial" logcat -d -v threadtime -s BankDemoSetup:I '*:S' > "$out/logcat-check.txt"
if ! grep -Fq "$marker" "$out/logcat-check.txt"; then
  echo "The API check passed, but I couldn't find this run's Logcat message." >&2
  exit 1
fi
echo "API 33, boot state, ADB, and Logcat checks passed. Evidence: $out"
