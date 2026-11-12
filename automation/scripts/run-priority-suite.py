#!/usr/bin/env python3
"""Run real API 33 authorization trials. Explicit intents do NOT test App Links verification."""
import datetime as dt
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[2]
BANK="com.group6.bankdemo"
OUT=ROOT/"experiments"/"evidence"
CASES=[
    {"id":"UAUTH-01","flavor":"customScheme","auth":False,"vector":"unauthenticated","amount":"5000",
     "url":"bankdemo://transfer?to=A-2001&amount=5000&memo=evil","decision":"DECISION=ALLOW reason=no_app_layer_checks_vulnerable_baseline",
     "action":"ACTION=EXECUTED","screen":"New A-1001 balance: $0","blocked":False},
    {"id":"UAUTH-02","flavor":"hardenedLinks","auth":False,"vector":"unauthenticated",
     "url":"https://bankdemo.test/transfer?to=A-2001&amount=5000&memo=evil",
     "decision":"DECISION=BLOCK reason=not_authenticated","screen":"Blocked: not_authenticated","blocked":True},
    {"id":"INTEG-01","flavor":"hardenedLinks","auth":True,"vector":"parameter-tampering",
     "decision":"DECISION=BLOCK reason=bad_signature","screen":"Blocked: bad_signature","blocked":True},
    {"id":"POS-01","flavor":"hardenedLinks","auth":True,"vector":"positive-control",
     "decision":"DECISION=ALLOW reason=authenticated+validated+authorized+signed",
     "action":"ACTION=EXECUTED","screen":"New A-1001 balance: $4900","blocked":False},
]

def command(*argv,check=True):
    p=subprocess.run(argv,text=True,capture_output=True,timeout=120)
    if check and p.returncode: raise RuntimeError(f"{argv}: rc={p.returncode}\n{p.stdout}\n{p.stderr}")
    return p.stdout

def adb(*args,check=True):
    return command("adb",*args,check=check)

def dump():
    for _ in range(4):
        adb("shell","uiautomator","dump","/sdcard/window.xml",check=False)
        xml=adb("shell","cat","/sdcard/window.xml",check=False)
        if "<hierarchy" in xml: return xml
        time.sleep(1)
    raise RuntimeError("Cannot capture UIAutomator hierarchy")

def screen_text(xml):
    root=ET.fromstring(xml)
    return " | ".join(n.get("text","") for n in root.iter("node") if n.get("text"))

def recover_system_ui_dialog(xml):
    """Retain an observed emulator System UI ANR before choosing Wait once.

    Never dismiss a BankDemo crash/ANR, suppress ANR reporting, or accept this
    dialog as a test result. The caller still requires the actual initial UI.
    """
    folder=OUT/("setup-recovery-"+dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ"))
    folder.mkdir(parents=True,exist_ok=False)
    (folder/"system-ui-dialog.xml").write_text(xml)
    text=screen_text(xml)
    (folder/"system-ui-dialog.txt").write_text(text+"\n")
    image=subprocess.run(["adb","exec-out","screencap","-p"],capture_output=True,check=True,timeout=30).stdout
    assert image.startswith(b"\x89PNG"), "Cannot retain System UI dialog screenshot"
    (folder/"system-ui-dialog.png").write_bytes(image)
    assert "System UI isn't responding" in text, "Only System UI ANR can be recovered"
    nodes=[n for n in ET.fromstring(xml).iter("node") if n.get("text")=="Wait"]
    assert len(nodes)==1, "System UI dialog has no unambiguous Wait button"
    bounds=list(map(int,re.findall(r"\d+",nodes[0].get("bounds",""))))
    assert len(bounds)==4, "Wait button has no usable bounds"
    (folder/"recovery.json").write_text(json.dumps({"reason":"observed System UI ANR", "action":"Wait via visible UI", "test_result":"none; initial-state assertions still required"},indent=2)+"\n")
    adb("shell","input","tap",str((bounds[0]+bounds[2])//2),str((bounds[1]+bounds[3])//2))
    print("Captured System UI setup dialog and chose Wait: "+str(folder.relative_to(ROOT)),flush=True)


def start_clean(auth):
    result=adb("shell","pm","clear",BANK)
    assert "Success" in result, f"pm clear not successful: {result}"
    launch=adb("shell","am","start","-W","-n",BANK+"/.ui.LoginActivity")
    print("Launcher intent: "+launch.strip(),flush=True)
    xml=""
    recoveries=0
    for attempt in range(10):
        time.sleep(2)
        xml=dump()
        if "System UI isn't responding" in screen_text(xml):
            if recoveries>=2:
                raise AssertionError("Persistent System UI ANR after two captured Wait attempts")
            recover_system_ui_dialog(xml)
            recoveries+=1
            time.sleep(3)
            continue
        if "Signed out" in screen_text(xml):
            break
        if attempt in (2,5,8):
            print(f"Waiting for BankDemo foreground UI, attempt={attempt+1}, visible={screen_text(xml)[:180]}",flush=True)
            print("Relaunch result: "+adb("shell","am","start","-W","-n",BANK+"/.ui.LoginActivity").strip(),flush=True)
    else:
        raise AssertionError(f"Reset state unconfirmed after retries: {screen_text(xml)}")
    if auth:
        element=next((n for n in ET.fromstring(xml).iter("node") if n.get("resource-id")==BANK+":id/btn_login"),None)
        assert element is not None, "Login button not found"
        nums=list(map(int,re.findall(r"\d+",element.get("bounds",""))))
        assert len(nums)==4, f"Bad UI bounds: {nums}"
        adb("shell","input","tap",str((nums[0]+nums[2])//2),str((nums[1]+nums[3])//2))
        time.sleep(.5)
        assert "Signed in as alice" in screen_text(dump()), "Login unsuccessful"

def install(flavor):
    adb("uninstall",BANK,check=False)
    for apk in [
        ROOT/"android"/"bankdemo"/"build"/"outputs"/"apk"/flavor/"debug"/f"bankdemo-{flavor}-debug.apk",
        ROOT/"android"/"evildemo"/"build"/"outputs"/"apk"/"debug"/"evildemo-debug.apk"
    ]:
        if not apk.exists(): raise FileNotFoundError(str(apk))
        result=adb("install","-r",str(apk))
        assert "Success" in result, result

def signed_url(invalid):
    path=ROOT/"automation"/"scripts"/"sign-link.py"
    spec=importlib.util.spec_from_file_location("signlink",path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.build_link("A-2001","100","ci",invalid_signature=invalid)

def test(case,stamp):
    install(case["flavor"])
    start_clean(case["auth"])
    url=case.get("url") or signed_url(case["id"]=="INTEG-01")
    url=url.replace("https://bankdemo.test", "https://"+os.environ.get("BANKDEMO_LINK_HOST", "bankdemo.test"))
    rid=f"CI-{stamp}-{case['id']}"
    cmd=[sys.executable,str(ROOT/"automation"/"scripts"/"capture-run.py"),
         "--case-id",case["id"],"--run-id",rid,"--flavor",case["flavor"],
         "--vector",case["vector"],"--initial-auth-state","signed-in-alice" if case["auth"] else "signed-out",
         "--mode","explicit","--url",url]
    proc=subprocess.run(cmd,text=True,capture_output=True,timeout=150)
    folder=OUT/f"{case['id']}_{rid}_{case['flavor']}"
    assert folder.is_dir(),f"No evidence folder: {proc.stdout}\n{proc.stderr}"
    assert proc.returncode==0,f"Capture failed: {proc.stdout}\n{proc.stderr}"
    logs=(folder/"logcat.txt").read_text()
    metadata=json.loads((folder/"metadata.json").read_text())
    hierarchy=dump()
    (folder/"post-action-ui.xml").write_text(hierarchy)
    text=screen_text(hierarchy)
    (folder/"post-action-text.txt").write_text(text+"\n")
    checks={
        "api33":metadata["api_level"]=="33",
        "correct_flavor":metadata["flavor"]==case["flavor"],
        "explicit_authorization_not_routing":metadata["delivery_method"]=="explicit",
        "initial_login_operator_attested":metadata["initial_auth_state"]==("signed-in-alice" if case["auth"] else "signed-out"),
        "expected_decision":case["decision"] in logs,
        "expected_action":case.get("action","") in logs if not case["blocked"] else "ACTION=EXECUTED" not in logs,
        "expected_ui_state":case["screen"] in text,
        "screenshot":(folder/"screenshot.png").exists(),
        "raw_logcat":bool(logs.strip())
    }
    result={"case_id":case["id"],"run_id":rid,"source_commit":metadata["source_commit"],
            "evidence_dir":str(folder.relative_to(ROOT)),"checks":checks,"passed":all(checks.values()),
            "decision_lines":[x.strip() for x in logs.splitlines() if "DECISION=" in x],
            "action_lines":[x.strip() for x in logs.splitlines() if "ACTION=" in x],
            "observed_ui_text":text}
    (folder/"assertions.json").write_text(json.dumps(result,indent=2)+"\n")
    print(f"{case['id']}: {'PASS' if result['passed'] else 'FAIL'} {result['evidence_dir']}",flush=True)
    return result

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    stamp=dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    report={"started_utc":stamp,"status":"RUNNING","scope":"explicit BankDemo authorization ONLY, no verified domain or OS routing claims","cases":[]}
    try:
        api=adb("shell","getprop","ro.build.version.sdk").strip()
        boot=adb("shell","getprop","sys.boot_completed").strip()
        assert api=="33" and boot=="1",f"Requires booted API 33 device, got API={api} boot={boot}"
        for case in CASES:
            outcome=test(case,stamp)
            report["cases"].append(outcome)
            if not outcome["passed"]: raise AssertionError(f"{case['id']} assertion failure; inspect evidence")
        report["status"]="PASSED"
    except Exception as exc:
        report["status"]="FAILED"
        report["error"]=str(exc)
        print(f"FAILED: {exc}",file=sys.stderr)
        diagnostics=[]
        for label, argv in [
            ("Foreground activity",("shell","dumpsys","activity","activities")),
            ("Android app crashes",("logcat","-d","-v","threadtime","-s","AndroidRuntime:E","ActivityTaskManager:I","BankDemo:V","*:S")),
            ("Packages",("shell","pm","path",BANK))
        ]:
            try: diagnostics.append(f"## {label}\n"+adb(*argv,check=False))
            except Exception as diagnostic_exc: diagnostics.append(f"{label}: {diagnostic_exc}")
        (OUT/"FAILURE-DIAGNOSTICS.txt").write_text("\n\n".join(diagnostics)+"\n")
    finally:
        report["completed_utc"]=dt.datetime.now(dt.timezone.utc).isoformat()
        (OUT/"PRIORITY-SUITE-STATUS.json").write_text(json.dumps(report,indent=2)+"\n")
    return 0 if report["status"]=="PASSED" else 1

if __name__=="__main__":
    sys.exit(main())
