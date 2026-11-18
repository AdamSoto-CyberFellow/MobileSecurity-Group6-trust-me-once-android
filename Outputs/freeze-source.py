#!/usr/bin/env python3
"""Write source-inventory.json for a reviewed commit (Git object IDs, modes, sizes).

Outputs/ is excluded: the packager reads Outputs from the working tree, so the
frozen source commit and the Outputs commit stay separate.
"""
import argparse
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('commit')
    args = parser.parse_args()
    commit = git('rev-parse', f'{args.commit}^{{commit}}').strip()
    tree = git('rev-parse', f'{commit}^{{tree}}').strip()
    files = []
    for line in git('ls-tree', '-r', '-l', '-z', commit).split('\0'):
        if not line:
            continue
        meta, path = line.split('\t', 1)
        mode, kind, sha, size = meta.split()
        if kind != 'blob' or path.startswith('Outputs/'):
            continue
        files.append({'path': path, 'mode': mode, 'sha': sha, 'size': int(size)})
    inventory = {'source_commit': commit, 'tree_sha': tree, 'files': files}
    (ROOT / 'Outputs/source-inventory.json').write_text(json.dumps(inventory, indent=2) + '\n')
    print(json.dumps({'source_commit': commit, 'tree_sha': tree, 'files': len(files)}))


if __name__ == '__main__':
    main()
