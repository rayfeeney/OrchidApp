"""Prepare CI event inputs and prevent a change from expanding its own exceptions."""
import argparse
from collections import Counter
import json
from pathlib import Path
import subprocess


BOOTSTRAP = '2ed94455cf7f5e03d8947ff244d1209e7ad85ad3'
BASELINES = ('structural-baseline.json', 'secret-baseline.json', 'quality-baseline.json')
BASELINE_DIR = 'tests/Governance.Checks/'


def git(root, *args):
    return subprocess.check_output(['git', *args], cwd=root, text=True).strip()


def identities(record):
    exceptions = record['exceptions']
    if isinstance(exceptions, dict):
        return Counter(json.dumps([check, row], sort_keys=True) for check, rows in exceptions.items() for row in rows)
    return Counter(json.dumps(row, sort_keys=True) for row in exceptions)


def assert_nonexpanding(old, new):
    if new.get('format') != 1 or not new.get('owner_approval'):
        raise ValueError('Invalid exception record')
    if identities(new) - identities(old):
        raise ValueError('Exception record expanded; separate approved control change required')


def prepare(root, event_path, event_name, out):
    event = json.loads(event_path.read_text(encoding='utf-8'))
    revision = git(root, 'rev-parse', 'HEAD')
    body = None
    if event_name == 'pull_request':
        base = event['pull_request']['base']['sha']
        body = event['pull_request'].get('body') or ''
    elif event_name == 'push':
        base = event['before']
    elif event_name == 'workflow_dispatch':
        base = git(root, 'rev-parse', 'HEAD^')
    else:
        raise ValueError('Unsupported CI event')
    base = git(root, 'rev-parse', '--verify', '--end-of-options', base + '^{commit}')
    # Use the current records, but only after checking that they cannot add
    # exceptions compared with the already accepted base. The one approved
    # programme bootstrap has no previous exception records.
    for filename in BASELINES:
        path = BASELINE_DIR + filename
        new = json.loads(git(root, 'show', revision + ':' + path))
        prior = subprocess.run(['git', 'show', base + ':' + path], cwd=root, capture_output=True, text=True)
        if prior.returncode:
            if base != BOOTSTRAP or new.get('revision') != BOOTSTRAP or not new.get('owner_approval'):
                raise ValueError('Missing previous accepted exception record: ' + path)
        else:
            assert_nonexpanding(json.loads(prior.stdout), new)
    out.mkdir(parents=True, exist_ok=True)
    (out / 'base.txt').write_text(base, encoding='utf-8')
    if body is not None:
        (out / 'pr-body.txt').write_text(body, encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=Path.cwd())
    parser.add_argument('--event', type=Path, required=True)
    parser.add_argument('--event-name', required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    prepare(args.repo.resolve(), args.event, args.event_name, args.out)
