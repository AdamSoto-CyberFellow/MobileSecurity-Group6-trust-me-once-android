#!/usr/bin/env python3
"""Offline integrity and semantic checks for retained historical evidence."""
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / 'experiments/evidence/closeout-43107646565'


def check_manifest(directory):
    count = 0
    for line in (directory / 'SHA256SUMS').read_text().splitlines():
        if not line.strip():
            continue
        digest, name = line.split(maxsplit=1)
        name = name.lstrip('*')
        target = (directory / name).resolve()
        assert target.is_relative_to(directory.resolve()), name
        assert target.is_file(), f'Missing evidence: {target}'
        actual = hashlib.sha256(target.read_bytes()).hexdigest()
        assert actual == digest, f'Hash mismatch: {target}'
        count += 1
    return count


def main():
    checked = check_manifest(ARCHIVE)
    phone = check_manifest(ROOT / 'docs/nfc-comparison-2026-11-11')
    matrix = json.loads((ARCHIVE / 'MATRIX-SUITE-STATUS.json').read_text())
    priority = json.loads((ARCHIVE / 'PRIORITY-SUITE-STATUS.json').read_text())
    assert matrix['status'] == priority['status'] == 'PASSED'
    assert len(matrix['cases']) == 12 and len(priority['cases']) == 4
    expected_source = '0ec4924d79abd7720aaa91a604771ca96dd85d89'
    for case in matrix['cases'] + priority['cases']:
        assert case['passed'] and all(case['checks'].values()), case['case_id']
        assert case['source_commit'] == expected_source
    assert len(matrix['excluded']) == 4
    cases = {c['case_id']: c for c in matrix['cases']}
    for flavor in ('customScheme', 'unverifiedWeb', 'verifiedLinks', 'hardenedLinks'):
        assert cases['ROUTE-' + flavor]['delivery_method'] == 'implicit'
        for vector in ('UAUTH', 'TAMP'):
            c = cases[vector + '-' + flavor]
            assert c['delivery_method'] == 'explicit'
            assert c['security_outcome'] == ('Resistant' if flavor == 'hardenedLinks' else 'Vulnerable')
    assert 'LOGGED_OUT' in '\n'.join(priority['cases'][0]['action_lines'])
    assert 'not_authenticated' in '\n'.join(priority['cases'][1]['decision_lines'])
    assert 'bad_signature' in '\n'.join(priority['cases'][2]['decision_lines'])
    assert '$4900' in priority['cases'][3]['observed_ui_text']
    assert 'FirstRunActivity' in cases['ROUTE-unverifiedWeb']['receiving_component']
    assert 'chooser' in cases['ROUTE-customScheme']['chooser_selection']
    for flavor in ('verifiedLinks', 'hardenedLinks'):
        assert cases['ROUTE-' + flavor]['checks']['verified_domain']
    print(json.dumps({'status': 'PASS', 'archive_files_hashed': checked,
                      'phone_files_hashed': phone, 'matrix_cases': 12,
                      'priority_controls': 4, 'excluded_cells': 4,
                      'scope': 'offline historical evidence integrity; no new runtime or human sign-off'}, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (AssertionError, OSError, ValueError, KeyError) as error:
        print(f'FAIL: {error}', file=sys.stderr)
        sys.exit(1)
