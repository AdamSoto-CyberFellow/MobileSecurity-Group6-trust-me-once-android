#!/usr/bin/env python3
"""Observe real OS verification and unrestricted implicit routing; never force success."""
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import time
import urllib.request

ROOT = Path(__file__).resolve().parents[2]
HOST = os.environ.get('BANKDEMO_LINK_HOST', 'bankdemo.test')
BANK = 'com.group6.bankdemo'
OUT = ROOT / 'experiments/evidence/app-links'


def cmd(*args):
    p = subprocess.run(args, capture_output=True, text=True, timeout=120)
    if p.returncode:
        raise RuntimeError(f'{args}: {p.returncode}\n{p.stdout}\n{p.stderr}')
    return p.stdout


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    report = {'host': HOST, 'source_commit': cmd('git', 'rev-parse', 'HEAD').strip(),
              'timestamp_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
              'run_url': os.environ.get('GITHUB_SERVER_URL', 'https://github.com')+'/'+os.environ.get('GITHUB_REPOSITORY', '')+'/actions/runs/'+os.environ.get('GITHUB_RUN_ID', ''),
              'scope': 'CI device observation; not independent human teammate sign-off', 'status': 'FAILED', 'flavors': []}
    try:
        assert cmd('adb', 'shell', 'getprop', 'ro.build.version.sdk').strip() == '33'
        report['device_fingerprint'] = cmd('adb', 'shell', 'getprop', 'ro.build.fingerprint').strip()
        with urllib.request.build_opener(NoRedirect).open(f'https://{HOST}/.well-known/assetlinks.json', timeout=30) as response:
            assert response.status == 200
            assert response.headers.get_content_type() == 'application/json'
            data = response.read()
            (OUT/'served-assetlinks.json').write_bytes(data)
            (OUT/'https-headers.txt').write_text(str(response.headers))
        assert json.loads(data) == json.loads((ROOT/'domain/.well-known/assetlinks.json').read_text())
        cmd('adb', 'install', '-r', str(ROOT/'android/evildemo/build/outputs/apk/debug/evildemo-debug.apk'))
        for flavor in ('verifiedLinks', 'hardenedLinks'):
            folder = OUT/flavor
            folder.mkdir(exist_ok=True)
            subprocess.run(['adb', 'uninstall', BANK], capture_output=True)
            apk = ROOT/f'android/bankdemo/build/outputs/apk/{flavor}/debug/bankdemo-{flavor}-debug.apk'
            report['flavors'].append({'flavor': flavor, 'apk_sha256': hashlib.sha256(apk.read_bytes()).hexdigest(), 'verified': False})
            cmd('adb', 'install', str(apk))
            cmd('adb', 'shell', 'pm', 'set-app-links', '--package', BANK, '0', 'all')
            cmd('adb', 'shell', 'pm', 'verify-app-links', '--re-verify', BANK)
            states = []
            for _ in range(36):
                state = cmd('adb', 'shell', 'pm', 'get-app-links', BANK)
                states.append(state)
                (folder/'verification-poll.txt').write_text('\n---\n'.join(states))
                if re.search(r'^\s*'+re.escape(HOST)+r': verified\s*$', state, re.M):
                    break
                time.sleep(5)
            else:
                raise AssertionError(f'{flavor}: domain did not become verified')
            (folder/'app-links.txt').write_text(state)
            cmd('adb', 'logcat', '-c')
            # No -n or -p: the OS must select BankDemo with EvilDemo installed.
            argv = ['adb', 'shell', 'am', 'start', '-W', '-a', 'android.intent.action.VIEW', '-c', 'android.intent.category.BROWSABLE', '-d', f'https://{HOST}/transfer?to=A-2001\&amount=100\&memo=routing']
            (folder/'implicit-command.json').write_text(json.dumps(argv, indent=2)+'\n')
            launch = cmd(*argv)
            (folder/'implicit-launch.txt').write_text(launch)
            assert re.search(r'Activity: com\.group6\.bankdemo/.*DeepLinkActivity', launch), launch
            time.sleep(2)
            logs = cmd('adb', 'logcat', '-d', '-s', 'BankDemo:V', 'EvilDemo:V', '*:S')
            (folder/'logcat.txt').write_text(logs)
            assert 'DECISION=' in logs and 'INTERCEPT' not in logs, logs
            expected = 'reason=not_authenticated' if flavor == 'hardenedLinks' else 'ACTION=EXECUTED'
            assert expected in logs, logs
            image = subprocess.run(['adb', 'exec-out', 'screencap', '-p'], capture_output=True, check=True, timeout=30).stdout
            assert image.startswith(b'\x89PNG')
            (folder/'screenshot.png').write_bytes(image)
            report['flavors'][-1].update(verified=True, implicit_bankdemo_routing=True, expected_behavior=True)
        report['status'] = 'PASSED'
    except Exception as exc:
        report['error'] = str(exc)
        raise
    finally:
        (OUT/'status.json').write_text(json.dumps(report, indent=2)+'\n')


if __name__ == '__main__':
    main()
