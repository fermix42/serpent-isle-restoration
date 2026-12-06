"""Link every indexed spatial intrinsic to a bounded implementation contract.

Coverage is not a claim every site needs modification or every branch is resolved.
"""
from collections import Counter
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def main():
    source = json.loads((ROOT/'inventory/spatial-intrinsic-sites.json').read_text())
    policy = json.loads((ROOT/'inventory/spatial-dependency-rules-proposal.json').read_text())
    by_name = {}
    for rule in policy['rules']:
        for name in rule['intrinsics']:
            if name in by_name:
                raise ValueError('Duplicate intrinsic rule: '+name)
            by_name[name] = rule['id']
    rows = []
    for site in source['sites']:
        if site['intrinsic'] not in by_name:
            raise ValueError('Missing intrinsic treatment: '+site['intrinsic'])
        rows.append({'id':site['id'],'intrinsic':site['intrinsic'],'rule':by_name[site['intrinsic']],
                     'coverage':'DESIGN_TREATMENT_ASSIGNED; NOT_RUNTIME_OR_BRANCH_CERTIFICATION'})
    report = {'schema_version':1,'approval':'PENDING','source_sha256':source['source_sha256'],
              'source_index_semantic_sha256':digest(source),'rule_policy_semantic_sha256':digest(policy),
              'scope':'Every indexed site has conservative design treatment/implementation/validation; not defect count or runtime/branch certification',
              'design_contract':'docs/SPATIAL_OPERATION_REWRITE_CONTRACT.md',
              'counts':dict(Counter(r['rule'] for r in rows)),'sites':rows}
    out = json.dumps({k:v for k,v in report.items() if k!='sites'},indent=2)[:-2]+',\n  "sites": [\n'
    out += ',\n'.join('    '+json.dumps(r) for r in rows)+'\n  ]\n}\n'
    (ROOT/'inventory/spatial-dependency-dispositions-proposal.json').write_text(out,encoding='utf-8')
    print(json.dumps({'sites':len(rows),'rules':len(policy['rules']),'counts':report['counts']}))


if __name__ == '__main__':
    main()
