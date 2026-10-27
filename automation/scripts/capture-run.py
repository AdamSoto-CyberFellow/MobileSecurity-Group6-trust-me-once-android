#!/usr/bin/env python3
"""Capture one Android deep-link test with raw, auditable evidence.

Never assigns a security outcome. An implicit VIEW tests OS routing; an explicit
component VIEW isolates BankDemo authorization, NOT domain verification.
Requires a real, booted API 33 device; does not simulate evidence.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
BANK_PACKAGE = "com.group6.bankdemo"
BANK_ACTIVITY = "com.group6.bankdemo/.ui.DeepLinkActivity"
FLAVORS = ("customScheme", "unverifiedWeb", "verifiedLinks", "hardenedLinks")
VECTORS = ("interception", "unauthenticated", "parameter-tampering", "intent-redirection", "positive-control")

def command(argv, *, binary=False):
    return subprocess.run(argv, capture_output=True, text=not binary, check=False)

def find_adb():
    found = shutil.which("adb")
    if found:
        return found
    for base in (os.environ.get("ANDROID_HOME"), os.environ.get("ANDROID_SDK_ROOT"),
                 str(Path.home() / "Library/Android/sdk"), str(Path.home() / "Android/Sdk")):
        if base:
            candidate = Path(base) / "platform-tools" / ("adb.exe" if os.name == "nt" else "adb")
            if candidate.is_file():
                return str(candidate)
    raise RuntimeError("ADB unavailable: install Android SDK Platform-Tools or set ANDROID_HOME")

def selected_serial(adb, requested):
    if requested:
        return requested
    listing = command([adb, "devices"])
    connected = [line.split()[0] for line in listing.stdout.splitlines()[1:]
                 if len(line.split()) > 1 and line.split()[1] == "device"]
    if len(connected) != 1:
        raise RuntimeError("Exactly one online device required, or pass --serial. adb devices:\n" + listing.stdout)
    return connected[0]

def safe_id(value):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,90}", value):
        raise ValueError("IDs may contain only letters, digits, _, ., and -")
    return value

def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case-id", required=True)
    parser.add_argument("--run-id", help="Unique ID, defaults to timestamp")
    parser.add_argument("--flavor", choices=FLAVORS, required=True)
    parser.add_argument("--vector", choices=VECTORS, required=True)
    parser.add_argument("--url", required=True, help="Unmodified URI to deliver")
    parser.add_argument("--mode", choices=("implicit", "explicit"), required=True,
                        help="EXPLICIT tests app-layer behavior only; never counts as verified routing")
    parser.add_argument("--initial-auth-state", choices=("signed-out", "signed-in-alice"), required=True,
                        help="Operator-observed prerequisite, not verified by the script")
    parser.add_argument("--serial")
    parser.add_argument("--wait", type=float, default=2.0)
    args = parser.parse_args()
    case = safe_id(args.case_id)
    run_id = safe_id(args.run_id or dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ"))
    if args.wait < 0 or args.wait > 30:
        parser.error("--wait must be between 0 and 30 seconds")
    adb = find_adb()
    serial = selected_serial(adb, args.serial)
    prefix = [adb, "-s", serial]

    def device(*arguments):
        return command([*prefix, *arguments])

    api = device("shell", "getprop", "ro.build.version.sdk").stdout.strip()
    boot = device("shell", "getprop", "sys.boot_completed").stdout.strip()
    if api != "33" or boot != "1":
        raise RuntimeError(f"API 33 booted device required; got API={api!r}, boot={boot!r}")
    installed = device("shell", "pm", "path", BANK_PACKAGE)
    if installed.returncode or "package:" not in installed.stdout:
        raise RuntimeError(f"{BANK_PACKAGE} is not installed")
    folder = ROOT / "experiments" / "evidence" / f"{case}_{run_id}_{args.flavor}"
    if folder.exists():
        raise RuntimeError(f"Evidence folder already exists: {folder}")
    folder.mkdir(parents=True)

    commit = command(["git", "-C", str(ROOT), "rev-parse", "HEAD"]).stdout.strip()
    dirty = command(["git", "-C", str(ROOT), "status", "--porcelain"]).stdout.strip()
    properties = {}
    for property_name in ("ro.build.version.release", "ro.product.cpu.abi", "ro.build.fingerprint"):
        properties[property_name] = device("shell", "getprop", property_name).stdout.strip()

    # Clear logs only on this dedicated test device, immediately before delivery.
    cleared = device("logcat", "-c")
    if cleared.returncode:
        raise RuntimeError(f"Unable to clear Logcat: {cleared.stderr}")
    intent_parts = ["am", "start", "-W", "-a", "android.intent.action.VIEW",
                    "-c", "android.intent.category.BROWSABLE", "-d", args.url]
    if args.mode == "explicit":
        intent_parts += ["-n", BANK_ACTIVITY]
    # Android's remote shell would otherwise treat URI '&' as a command separator.
    # Quote the complete remote command, not just the local Python argv.
    launch = [*prefix, "shell", shlex.join(intent_parts)]
    attempt = command(launch)
    time.sleep(args.wait)
    logs = device("logcat", "-d", "-v", "threadtime", "-s", "BankDemo:V", "EvilDemo:V", "*:S")
    links = device("shell", "pm", "get-app-links", BANK_PACKAGE)
    screenshot = command([*prefix, "exec-out", "screencap", "-p"], binary=True)
    (folder / "intent-command.txt").write_text(
        shlex.join(launch) + "\nexit_code=" + str(attempt.returncode) +
        "\nstdout:\n" + attempt.stdout + "\nstderr:\n" + attempt.stderr,
        encoding="utf-8")
    (folder / "logcat.txt").write_text(logs.stdout + logs.stderr, encoding="utf-8")
    (folder / "app-links.txt").write_text(links.stdout + links.stderr, encoding="utf-8")
    if screenshot.returncode == 0 and screenshot.stdout.startswith(b"\x89PNG"):
        (folder / "screenshot.png").write_bytes(screenshot.stdout)
    metadata = {
        "case_id": case, "run_id": run_id, "attack_vector": args.vector,
        "flavor": args.flavor, "source_commit": commit, "git_dirty_before_run": bool(dirty),
        "emulator": serial, "api_level": api, "device_properties": properties,
        "initial_auth_state": args.initial_auth_state,
        "auth_state_note": "Reported by operator, not independently attested",
        "uri": args.url, "delivery_method": args.mode,
        "routing_claim_permitted": args.mode == "implicit",
        "observed_result": "UNASSESSED; inspect logcat, intent result and app state",
        "captured_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "intent_exit_code": attempt.returncode,
        "logcat_sha256": hashlib.sha256(logs.stdout.encode("utf-8")).hexdigest(),
        "screenshot_saved": (folder / "screenshot.png").is_file(),
        "app_links_command_exit_code": links.returncode,
    }
    (folder / "metadata.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    print(f"Raw evidence: {folder.relative_to(ROOT)}")
    print(f"Intent exit: {attempt.returncode}; BankDemo log markers: " +
          str(sum(term in logs.stdout for term in ("ROUTING", "DECISION=", "ACTION="))) + "/3")
    print("Outcome NOT assigned. A launched activity is not proof of an authorization bypass.")
    print("Copy the evidence folder into a reviewed commit, then send the relative path to Ashley.")
    return 0 if attempt.returncode == 0 and logs.returncode == 0 else 1

if __name__ == "__main__":
    try:
        sys.exit(run())
    except (RuntimeError, ValueError, OSError) as exc:
        print("Capture failed: " + str(exc), file=sys.stderr)
        sys.exit(2)
