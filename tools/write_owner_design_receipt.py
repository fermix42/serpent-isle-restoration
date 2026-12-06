"""Execute both design validators on a clean revision; record complete results."""
import argparse
from datetime import datetime,timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('private','fixtures','static','selection','images','output'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();root=Path(__file__).resolve().parents[1]
    if not a.output.resolve().is_relative_to(root/'validation'):raise ValueError('Public receipt must be under validation')
    git=lambda *args:subprocess.check_output(['git',*args],cwd=root,text=True).strip()
    if git('status','--porcelain'):raise ValueError('Commit source and reviewed inventories first')
    commit=git('rev-parse','HEAD');tree=git('rev-parse','HEAD^{tree}')
    commands=[['tools/validate_project.py'],['tools/validate_owner_partition_design.py','--private',str(a.private),'--fixtures',str(a.fixtures),'--static',str(a.static),'--selection',str(a.selection),'--images',str(a.images)]]
    reports=[]
    for cmd in commands:
        run=subprocess.run([sys.executable,*cmd],cwd=root,text=True,capture_output=True,encoding='utf-8')
        report=json.loads(run.stdout)
        reports.append({'validator':cmd[0],'returncode':run.returncode,'pass':report['pass'],
                        'stdout_sha256':hashlib.sha256(run.stdout.encode()).hexdigest(),'checks':report['checks']})
    if git('rev-parse','HEAD')!=commit or git('status','--porcelain'):raise ValueError('Worktree/revision changed during exact-source validation')
    summary=json.loads((root/'inventory/owner-directed-partition-design.json').read_text())
    receipt={'schema_version':1,'tested_commit':commit,'tested_tree':tree,'tested_at_utc':datetime.now(timezone.utc).isoformat(),
             'scope':'Executed structural/provenance and private-selector design validation only; no converted resources, native candidate runtime or owner acceptance',
             'worktree_clean_before_and_after':True,'pass':all(r['pass'] and r['returncode']==0 for r in reports),
             'checks_total':sum(len(r['checks']) for r in reports),'checks_passed':sum(c['pass'] for r in reports for c in r['checks']),
             'partition_semantic_sha256':hashlib.sha256(json.dumps(summary,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
             'private_input_fingerprints':summary['inputs'],'owner_export_sha256':summary['selection_file_sha256'],
             'reports':reports,'not_tested':['Converted-world collision and rendering','Natural opening on separated candidate','Campaign/Silver Seed fidelity','Engine/usecode implementation','Ocean restoration/sailing','Owner acceptance'],
             'receipt_commit_rule':'Receipt-only successor is not itself relabeled as the tested source; tested_commit/tree identify actual execution',
             'prior_preliminary_failures':'Retained locally. Duplicate-shore tail/retention classification defects corrected from original terrain evidence; an obsolete fixed template-count assertion replaced by the actual native capacity invariant.'}
    a.output.write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({k:receipt[k] for k in ('tested_commit','pass','checks_total','checks_passed')}))
    return int(not receipt['pass'])


if __name__=='__main__':raise SystemExit(main())
