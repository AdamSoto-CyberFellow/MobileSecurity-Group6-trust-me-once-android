#!/usr/bin/env python3
"""Create a frozen, allowlisted source/evidence export; never publishes it."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
FROZEN = '66f4298050693714a1bd335b46123c10d4cbbca8'
# Post-packaging records: written after the ZIP exists, so never packaged (no recursion).
POST_PACKAGE = ('Outputs/release/', 'Outputs/validation-report.md')
OUTPUTS_SPEC = ['--', 'Outputs', ':!Outputs/release', ':!Outputs/validation-report.md']


def included(path):
    if path.startswith('experiments/evidence/'):
        return path.startswith(('experiments/evidence/closeout-43107646565/',
                                'experiments/evidence/NFC-01-PHYSICAL_',
                                'experiments/evidence/NFC-01-SOFTWARE_')) or path in (
            'experiments/evidence/README.md', 'experiments/evidence/BUILD-VERIFICATION_ashley.md')
    return path.startswith(('android/', 'automation/', 'docs/', 'domain/', 'hardware/', '.github/workflows/')) or path in ('.gitattributes', '.gitignore', 'README.md', 'experiments/README.md', 'experiments/results.csv', 'experiments/test-plan.md')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--destination', type=Path, default=Path('work/submission-release'))
    args = parser.parse_args()
    dest = args.destination.resolve()
    assert not dest.is_relative_to(ROOT / 'Outputs'), 'Write release ZIPs outside Outputs to prevent nesting'
    inventory = json.loads((ROOT / 'Outputs/source-inventory.json').read_text())
    assert inventory['source_commit'] == FROZEN
    data = {}
    for entry in inventory['files']:
        path = entry['path']
        if not included(path):
            continue
        payload = subprocess.check_output(['git', 'show', f'{FROZEN}:{path}'], cwd=ROOT)
        digest = hashlib.sha1(b'blob ' + str(len(payload)).encode() + b'\0' + payload).hexdigest()
        assert digest == entry['sha'] and len(payload) == entry['size'], path
        data[path] = (payload, entry['mode'])
    # Include only authored deliverables, never generated caches or recordings of unknown provenance.
    for path in sorted((ROOT / 'Outputs').rglob('*')):
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith(POST_PACKAGE):
            continue
        if path.is_file() and not path.is_symlink() and '__pycache__' not in path.parts and path.suffix in ('.md', '.json', '.csv', '.html', '.py'):
            data[rel] = (path.read_bytes(), '100644')
    assert 'android/gradle/wrapper/gradle-wrapper.jar' in data
    assert 'android/app-signing/bankdemo-shared-debug.keystore' in data
    provenance = {'source_snapshot': FROZEN, 'tree_sha': inventory['tree_sha'],
                  'measured_source': '0ec4924d79abd7720aaa91a604771ca96dd85d89',
                  'run_id': '43107646565', 'status': 'candidate pending team acceptance',
                  'outputs_commit': subprocess.check_output(['git','log','-1','--format=%H',*OUTPUTS_SPEC],cwd=ROOT,text=True).strip(),
                  'outputs_dirty': bool(subprocess.check_output(['git','status','--porcelain',*OUTPUTS_SPEC],cwd=ROOT,text=True).strip()),
                  'access': 'private; approved course submission or team-approved access required'}
    data['RELEASE-PROVENANCE.json'] = ((json.dumps(provenance, indent=2) + '\n').encode(), '100644')
    manifest = ''.join(f'{hashlib.sha256(payload).hexdigest()}  {path}\n' for path,(payload,_) in sorted(data.items()))
    data['RELEASE-SHA256SUMS'] = (manifest.encode(), '100644')
    dest.mkdir(parents=True, exist_ok=True)
    archive = dest / 'trust-me-once-reviewed-candidate.zip'
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for path,(payload,mode) in sorted(data.items()):
            info = zipfile.ZipInfo(path, (2026,11,18,0,0,0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = int(mode,8) << 16
            z.writestr(info, payload)
    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(archive) as z:
            assert z.testzip() is None
            z.extractall(tmp)
        for path,(payload,_) in data.items():
            assert (Path(tmp)/path).read_bytes() == payload, path
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    (dest/'SHA256SUMS').write_text(f'{digest}  {archive.name}\n')
    (dest/'RELEASE-SHA256SUMS').write_bytes(manifest.encode())
    print(json.dumps({'archive': str(archive), 'sha256': digest, 'files': len(data),
                      'validation': 'Git objects and extracted bytes checked; runtime and human acceptance separate'},indent=2))


if __name__ == '__main__':
    main()
