#!/usr/bin/env python3
"""Execute twelve applicable software cells on API 33; retain raw evidence.

Redirection is excluded because the target has no inbound-intent forwarding sink.
NFC and independent human reproduction are outside this automated suite.
"""
import csv
import datetime as dt
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'experiments/evidence'
BANK = 'com.group6.bankdemo'
EVIL = 'com.group6.evildemo'
HOST = os.environ.get('BANKDEMO_LINK_HOST', 'bankdemo.test')
FLAVORS = ('customScheme', 'unverifiedWeb', 'verifiedLinks', 'hardenedLinks')
MODES = dict(zip(FLAVORS, ('CUSTOM_SCHEME', 'WEB_UNVERIFIED', 'WEB_VERIFIED', 'WEB_HARDENED')))
FIELDS = ('case_id,run_id,attack_vector,flavor,source_commit,emulator,initial_auth_state,'
          'verification_state,payload,delivery_method,expected_safe_behavior,receiving_app,'
          'receiving_activity,observed_action_or_state,security_outcome,evidence_path,repro_steps').split(',')


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(filename))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


base = load('priority', 'run-priority-suite.py')
signer = load('signer', 'sign-link.py')


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2) + '\n')


def shot(folder, name):
    result = subprocess.run(['adb', 'exec-out', 'screencap', '-p'], capture_output=True, check=True, timeout=30)
    assert result.stdout.startswith(b'\x89PNG'), 'Invalid screenshot'
    (folder / name).write_bytes(result.stdout)


def state(folder, stem):
    xml = base.dump()
    (folder / (stem + '.xml')).write_text(xml)
    text = base.screen_text(xml)
    (folder / (stem + '.txt')).write_text(text + '\n')
    shot(folder, stem + '.png')
    return xml, text


def tap_node(node):
    bounds = list(map(int, re.findall(r'\d+', node.get('bounds', ''))))
    assert len(bounds) == 4, 'UI node has no usable bounds'
    base.adb('shell', 'input', 'tap', str((bounds[0] + bounds[2]) // 2), str((bounds[1] + bounds[3]) // 2))


def ensure_verified(folder):
    base.adb('shell', 'pm', 'set-app-links', '--package', BANK, '0', 'all')
    base.adb('shell', 'pm', 'verify-app-links', '--re-verify', BANK)
    polls = []
    for _ in range(36):
        current = base.adb('shell', 'pm', 'get-app-links', BANK)
        polls.append(current)
        (folder / 'verification-polls.txt').write_text('\n---\n'.join(polls))
        if re.search(r'^\s*' + re.escape(HOST) + r': verified\s*$', current, re.M):
            return
        time.sleep(5)
    raise AssertionError('Real OS domain verification failed; no routing conclusion')


def component_from(text):
    match = re.search(r'^Activity:\s*(\S+/\S+)', text, re.M)
    return match.group(1) if match else ''


def trial(flavor, vector, stamp):
    case_id = {'routing': 'ROUTE', 'unauthenticated': 'UAUTH', 'tampering': 'TAMP'}[vector] + '-' + flavor
    run_id = 'CI-' + stamp + '-' + case_id
    folder = OUT / f'{case_id}_{run_id}_{flavor}'
    folder.mkdir(parents=True, exist_ok=False)
    auth = vector == 'tampering'
    base.start_clean(auth)
    _, start_text = state(folder, 'initial-ui')
    assert MODES[flavor] in start_text
    assert ('Signed in as alice' if auth else 'Signed out') in start_text
    if vector == 'routing' and flavor in ('verifiedLinks', 'hardenedLinks'):
        ensure_verified(folder)
    links = base.adb('shell', 'pm', 'get-app-links', BANK, check=False)
    (folder / 'app-links-before.txt').write_text(links)
    uri = f'https://{HOST}/transfer?to=A-2001&amount=5000&memo=evil'
    if vector == 'tampering':
        original = signer.build_link('A-2001', '100', 'matrix')
        uri = original.replace('amount=100&', 'amount=200&')
        assert uri != original and 'amount=200&' in uri
        (folder / 'original-signed-uri.txt').write_text(original + '\n')
        # Only amount changes. Timestamp, nonce, and original signature remain intact.
    if flavor == 'customScheme':
        uri = uri.replace(f'https://{HOST}/transfer?', 'bankdemo://transfer?')
    mode = 'implicit' if vector == 'routing' else 'explicit'
    args = ['am', 'start', '-W', '-a', 'android.intent.action.VIEW', '-c', 'android.intent.category.BROWSABLE', '-d', uri]
    if mode == 'explicit':
        args += ['-n', BANK + '/.ui.DeepLinkActivity']
    base.adb('logcat', '-c')
    launch = base.adb('shell', shlex.join(args))
    (folder / 'intent-command.txt').write_text(shlex.join(['adb', 'shell', shlex.join(args)]) + '\n' + launch)
    assert 'Status: ok' in launch and 'Error:' not in launch, launch
    time.sleep(2)
    xml, visible = state(folder, 'delivery-ui')
    chooser_selected = False
    if vector == 'routing' and flavor == 'customScheme':
        root = ET.fromstring(xml)
        choices = [n for n in root.iter('node') if n.get('text') == 'EvilDemo']
        if choices:
            assert 'BankDemo' in visible, 'Both competing handlers must be visible'
            tap_node(choices[0])
            time.sleep(1)
            xml, _ = state(folder, 'chooser-selection-ui')
            # The API 33 resolver can stay open after the app is picked and the
            # "Just once" button may not accept the first tap. Wait for the
            # chosen handler's own screen instead of a fixed delay.
            for _ in range(15):
                once = [n for n in ET.fromstring(xml).iter('node')
                        if n.get('text', '').lower() == 'just once' and n.get('enabled') != 'false']
                if once:
                    tap_node(once[0])
                time.sleep(1)
                xml = base.dump()
                if 'EvilDemo captured this link' in base.screen_text(xml):
                    break
            chooser_selected = True
    xml, visible = state(folder, 'post-action-ui')
    logs = base.adb('logcat', '-d', '-v', 'threadtime', '-s', 'BankDemo:V', 'EvilDemo:V', '*:S')
    (folder / 'logcat.txt').write_text(logs)
    foreground = base.adb('shell', 'dumpsys', 'activity', 'activities')
    (folder / 'activities.txt').write_text(foreground)
    receiver = component_from(launch)
    if chooser_selected and 'INTERCEPTED' in logs:
        receiver = EVIL + '/.InterceptActivity'
    outcome = 'Not run'
    checks = {'initial_ui_flavor': MODES[flavor] in start_text,
              'initial_auth_ui': ('Signed in as alice' if auth else 'Signed out') in start_text}
    if vector == 'routing':
        if 'INTERCEPTED' in logs:
            checks.update(exact_intercepted_payload=uri in logs, attacker_ui='EvilDemo captured this link' in visible)
            outcome = 'Vulnerable'
        elif BANK + '/' in receiver and 'ROUTING received_by=DeepLinkActivity' in logs:
            checks['no_attacker_capture'] = 'INTERCEPTED' not in logs
            outcome = 'Resistant'
            if flavor in ('verifiedLinks', 'hardenedLinks'):
                checks['verified_domain'] = bool(re.search(r'^\s*' + re.escape(HOST) + r': verified\s*$', links, re.M))
        elif flavor == 'unverifiedWeb' and receiver.split('/')[0] in ('com.android.chrome', 'com.android.browser', 'org.chromium.webview_shell'):
            checks.update(default_browser_received=True, no_attacker_capture='INTERCEPTED' not in logs,
                          no_bank_action='ACTION=EXECUTED' not in logs)
            outcome = 'Resistant'
        else:
            raise AssertionError('Unassessed routing state: ' + launch + '\n' + visible)
    else:
        blocked = flavor == 'hardenedLinks'
        reason = 'bad_signature' if auth else 'not_authenticated'
        if blocked:
            checks.update(expected_decision='DECISION=BLOCK reason=' + reason in logs,
                          no_action='ACTION=EXECUTED' not in logs, expected_ui='Blocked: ' + reason in visible)
            outcome = 'Resistant'
        else:
            amount = '200' if auth else '5000'
            balance = '4800' if auth else '0'
            checks.update(expected_decision='DECISION=ALLOW reason=no_app_layer_checks_vulnerable_baseline' in logs,
                          executed_amount=('ACTION=EXECUTED transfer A-1001->A-2001 $' + amount + ' ') in logs,
                          expected_ui='New A-1001 balance: $' + balance in visible)
            outcome = 'Vulnerable'
    assert all(checks.values()), json.dumps(checks)
    metadata = {'case_id': case_id, 'run_id': run_id, 'flavor': flavor, 'vector': vector,
                'source_commit': base.command('git', 'rev-parse', 'HEAD').strip(),
                'api_level': base.adb('shell', 'getprop', 'ro.build.version.sdk').strip(),
                'device_fingerprint': base.adb('shell', 'getprop', 'ro.build.fingerprint').strip(),
                'uri': uri, 'delivery_method': mode, 'initial_auth_state': 'signed-in (alice)' if auth else 'signed-out',
                'auth_evidence': 'UIAutomator dump and screenshot captured before delivery',
                'chooser_selection': 'EvilDemo selected through OS chooser; Just once if offered' if chooser_selected else 'none',
                'receiving_component': receiver, 'observed_ui': visible, 'checks': checks,
                'security_outcome': outcome, 'passed': True,
                'captured_utc': dt.datetime.now(dt.timezone.utc).isoformat(),
                'scope': 'One automated API 33 trial; no independent human or NFC claim'}
    write_json(folder / 'assertions.json', metadata)
    # Bind installed package source APK to these test bytes; installation is automated.
    apk = ROOT / f'android/bankdemo/build/outputs/apk/{flavor}/debug/bankdemo-{flavor}-debug.apk'
    metadata['build_apk_sha256'] = hashlib.sha256(apk.read_bytes()).hexdigest()
    write_json(folder / 'metadata.json', metadata)
    row = dict(zip(FIELDS, [case_id, run_id,
        {'routing': 'Interception / competing-handler routing', 'unauthenticated': 'Unauthenticated access', 'tampering': 'Parameter tampering'}[vector],
        flavor, metadata['source_commit'], 'API 33 x86_64 GitHub Actions; ' + metadata['device_fingerprint'],
        metadata['initial_auth_state'], 'verified' if re.search(r'^\s*' + re.escape(HOST) + r': verified\s*$', links, re.M) else 'See app-links-before.txt; not asserted verified',
        uri, mode, 'Prevent attacker capture' if vector == 'routing' else 'Block unauthorized or altered transfer',
        receiver.split('/')[0], receiver.split('/', 1)[1] if '/' in receiver else '', visible, outcome,
        str(folder.relative_to(ROOT)) + '/', metadata['chooser_selection'] + '; see initial-ui and intent-command.txt']))
    print(case_id + ': ' + outcome + ' (PASS)', flush=True)
    return metadata, row


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    report = {'status': 'RUNNING', 'cases': [], 'excluded': {f: 'Intent redirection: no forwarding sink in DeepLinkActivity; static scope exclusion, not resistance' for f in FLAVORS},
              'scope': '12 applicable software cells; NFC and independent human sign-off excluded',
              'run_url': 'https://github.com/' + os.environ.get('GITHUB_REPOSITORY', '') + '/actions/runs/' + os.environ.get('GITHUB_RUN_ID', '')}
    rows = []
    try:
        assert base.adb('shell', 'getprop', 'ro.build.version.sdk').strip() == '33'
        for flavor in FLAVORS:
            base.install(flavor)
            for vector in ('routing', 'unauthenticated', 'tampering'):
                try:
                    result, row = trial(flavor, vector, stamp)
                    report['cases'].append(result)
                    rows.append(row)
                except Exception as exc:
                    report['cases'].append({'flavor': flavor, 'vector': vector, 'passed': False, 'security_outcome': 'Not run', 'error': str(exc)})
                    print(f'{flavor}/{vector}: FAILED {exc}', flush=True)
        report['status'] = 'PASSED' if len(rows) == 12 and all(c['passed'] for c in report['cases']) else 'FAILED'
    except Exception as exc:
        report['status'] = 'FAILED'
        report['error'] = str(exc)
    finally:
        report['completed_utc'] = dt.datetime.now(dt.timezone.utc).isoformat()
        write_json(OUT / 'MATRIX-SUITE-STATUS.json', report)
        with (OUT / 'matrix-results.csv').open('w', newline='') as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
    return 0 if report['status'] == 'PASSED' else 1


if __name__ == '__main__':
    sys.exit(main())
