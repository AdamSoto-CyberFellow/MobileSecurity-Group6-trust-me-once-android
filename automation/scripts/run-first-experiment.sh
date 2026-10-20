#!/usr/bin/env bash
# Convenience driver for the unauthenticated-access case against the currently
# installed BankDemo flavor. It delivers one implicit payload and captures the
# BankDemo decision/action log around it. It does NOT decide the security
# outcome for you; read the captured log and record the result in
# experiments/results.csv per the test plan.
set -euo pipefail
sdk="${ANDROID_HOME:-${ANDROID_SDK_ROOT:-$HOME/Library/Android/sdk}}"
adb="$sdk/platform-tools/adb"
serial="${1:-}"
url="${2:-https://bankdemo.test/transfer?to=A-2001&amount=5000&memo=evil}"
args=()
[[ -n "$serial" ]] && args=(-s "$serial")

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
out="$root/work/experiment-evidence/$(date -u +%Y%m%dT%H%M%SZ)-$$"
mkdir -p "$out"

"$adb" "${args[@]}" logcat -c
"$adb" "${args[@]}" shell am start -a android.intent.action.VIEW \
  -c android.intent.category.BROWSABLE -d "$url" >/dev/null
sleep 2
"$adb" "${args[@]}" logcat -d -s BankDemo:V EvilDemo:V > "$out/logcat.txt"
{
  echo "Payload: $url"
  echo "Captured: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "App Links status:"
  "$adb" "${args[@]}" shell pm get-app-links com.group6.bankdemo || true
} > "$out/context.txt"
echo "Evidence saved under: $out"
echo "Review $out/logcat.txt for DECISION= and ACTION= lines, then fill results.csv."
