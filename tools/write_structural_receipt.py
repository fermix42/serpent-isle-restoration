"""Run structural validation on a clean exact revision and retain its receipt.

Commit the receipt separately; its tested_commit is the immutable tested parent,
not a claim that a receipt-containing successor was itself executed.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    target = args.output.resolve()
    if not target.is_relative_to(root / 'validation') or target.suffix != '.json':
        raise ValueError('Receipt must be JSON under this repository validation directory')
    git = lambda *a: subprocess.check_output(['git', *a], cwd=root, text=True, encoding='utf-8').strip()
    if git('status', '--porcelain'):
        raise ValueError('Commit reviewed research changes before testing the exact clean revision')
    commit = git('rev-parse', 'HEAD')
    tree = git('rev-parse', 'HEAD^{tree}')
    command = [sys.executable, 'tools/validate_project.py']
    result = subprocess.run(command, cwd=root, capture_output=True, text=True, encoding='utf-8')
    report = json.loads(result.stdout)
    if git('rev-parse', 'HEAD') != commit or git('status', '--porcelain'):
        raise ValueError('Revision/worktree changed during execution; do not issue an exact-revision receipt')
    receipt = {
        'schema_version': 1,
        'scope': 'Executed structural/provenance checks only; not native gameplay, conversion, owner approval or M1 acceptance',
        'tested_commit': commit, 'tested_tree': tree,
        'tested_at_utc': datetime.now(timezone.utc).isoformat(),
        'worktree_clean_before_and_after': True,
        'command': ['python', 'tools/validate_project.py'],
        'python_version': sys.version.split()[0],
        'returncode': result.returncode,
        'pass': result.returncode == 0 and report['pass'],
        'checks_total': len(report['checks']),
        'checks_passed': sum(r['pass'] for r in report['checks']),
        'files_checked': report['files_checked'],
        'stdout_sha256': hashlib.sha256(result.stdout.encode('utf-8')).hexdigest(),
        'check_results': report['checks'],
        'receipt_commit_rule': 'Receipt may be committed as a receipt-only successor; tested_commit/tree identify the executed revision. Never relabel successor as tested without execution.',
        'not_tested': ['Separated candidate generation/runtime', 'Campaign fidelity', 'Engine implementation', 'Ocean restoration or sailing'],
    }
    target.write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k: receipt[k] for k in ('tested_commit', 'pass', 'checks_total', 'checks_passed')}))
    return 0 if receipt['pass'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
