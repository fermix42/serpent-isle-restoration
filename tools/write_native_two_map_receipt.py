"""Execute structural/design validation against an exact tracked source revision."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--private', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    a = p.parse_args()
    if not a.output.resolve().is_relative_to(ROOT / 'validation'):
        raise ValueError('Receipt must be under validation')
    def git(*args):
        return subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()
    if git('status', '--porcelain', '--untracked-files=no'):
        raise ValueError('Commit tracked design changes first')
    untracked = git('ls-files', '--others', '--exclude-standard').splitlines()
    # User research is preserved, excluded from source, and must remain byte-identical.
    allowed = {'inventory/owner-directed-context-resolution.json', 'tools/context_view_coverage.py', 'tools/review_visible_context.py'}
    if not set(untracked) <= allowed:
        raise ValueError('Unexpected untracked paths; review before exact-source validation')
    fingerprints = {n: hashlib.sha256((ROOT / n).read_bytes()).hexdigest() for n in untracked}
    commit, tree = git('rev-parse', 'HEAD'), git('rev-parse', 'HEAD^{tree}')
    reports = []
    for cmd in [['tools/validate_project.py'], ['tools/validate_native_two_map_design.py', '--private', str(a.private)]]:
        result = subprocess.run([sys.executable, *cmd], cwd=ROOT, capture_output=True, text=True, encoding='utf-8')
        report = json.loads(result.stdout)
        reports.append({'validator': cmd[0], 'returncode': result.returncode, 'pass': report['pass'],
                        'stdout_sha256': hashlib.sha256(result.stdout.encode()).hexdigest(), 'checks': report['checks']})
    if (git('rev-parse', 'HEAD') != commit or git('status', '--porcelain', '--untracked-files=no')
        or git('ls-files', '--others', '--exclude-standard').splitlines() != untracked
        or any(hashlib.sha256((ROOT / n).read_bytes()).hexdigest() != sha for n, sha in fingerprints.items())):
        raise ValueError('Source or preserved user research changed during checks')
    receipt = {'schema_version': 1, 'tested_commit': commit, 'tested_tree': tree,
               'tested_at_utc': datetime.now(timezone.utc).isoformat(),
               'scope': 'Structural/provenance and retained private-selector design validation; no native candidate gameplay',
               'tracked_worktree_clean_before_and_after': True,
               'preserved_untracked_research': {'paths': untracked, 'unchanged': True, 'excluded_from_tested_source': True},
               'pass': all(r['pass'] and r['returncode'] == 0 for r in reports),
               'checks_total': sum(len(r['checks']) for r in reports),
               'checks_passed': sum(c['pass'] for r in reports for c in r['checks']), 'reports': reports,
               'architecture_sha256': hashlib.sha256((ROOT / 'inventory/native-two-map-architecture.json').read_bytes()).hexdigest(),
               'not_tested': ['Map conversion and initial ocean output', 'Native rendering/collision/scenery', 'Natural opening and access', 'NPC/schedule/camera/save runtime', 'Original SI and Silver Seed campaigns', 'Sailing', 'Owner acceptance'],
               'receipt_commit_rule': 'Receipt-only successor is not the tested source; tested_commit/tree name execution',
               'historical_evidence': 'Prior native and cropped-design receipts retain their original scopes; no envelope research repeated'}
    a.output.write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k: receipt[k] for k in ['tested_commit','pass','checks_total','checks_passed']}))
    return int(not receipt['pass'])

if __name__ == '__main__':
    raise SystemExit(main())
