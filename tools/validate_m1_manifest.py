"""Validate M1 traceability/order structure, never infer engineering readiness."""
import json
from pathlib import Path


def validate(root):
    manifest = json.loads((root / 'inventory/m1-validation-order-manifest.json').read_text(encoding='utf-8'))
    phases = manifest['phases']
    ids = [p['id'] for p in phases]
    graph = {p['id']: p['depends_on'] for p in phases}
    references_valid = len(set(ids)) == len(ids) and all(
        dep in graph and dep != node for node, deps in graph.items() for dep in deps)

    def ancestors(node, pending=frozenset()):
        if node in pending:
            raise ValueError('Cyclic phase dependency')
        result = set()
        for dep in graph[node]:
            result.add(dep)
            result.update(ancestors(dep, pending | {node}))
        return result

    acyclic = gated = False
    if references_valid:
        try:
            parents = {node: ancestors(node) for node in graph}
            acyclic = True
            gated = 'G0' in graph and not graph['G0'] and all(
                node == 'G0' or 'G0' in parents[node] for node in graph)
            required = {
                'S0': {'G0'}, 'E0': {'S0'}, 'E1': {'S0'},
                'E2': {'E0', 'E1'}, 'E3': {'E1', 'E2'},
                'D0': {'S0'}, 'D1': {'D0'}, 'V0': {'D1'},
                'U0': {'S0', 'E1', 'E2', 'E3'},
                'V1': {'E0', 'E1', 'E2', 'E3', 'U0', 'V0'}, 'V2': {'V1'},
            }
            gated = gated and all(deps <= parents.get(node, set()) for node, deps in required.items())
        except ValueError:
            pass
    deliverables = manifest['deliverables']
    tests = manifest['validation_requirements']
    test_ids = {t['id'] for t in tests}
    evidence_valid = True
    for item in deliverables:
        for name in item['evidence']:
            path = (root / name).resolve()
            evidence_valid &= root.resolve() in path.parents and path.is_file()
    return [
        {'check': 'M1 order has unique phases, valid dependencies and no cycles',
         'pass': references_valid and acyclic and len(phases) == 12},
        {'check': 'M1 review gates implementation and all candidate launch prerequisites', 'pass': bool(gated)},
        {'check': 'all11 M1 deliverables retain evidence status and explicit remaining work',
         'pass': len(deliverables) == 11 and {r['id'] for r in deliverables} == {f'R{i:02}' for i in range(1, 12)}
         and all(r['current_evidence_status'] and r['remaining'] and r['evidence'] for r in deliverables)},
        {'check': 'all M1 evidence references resolve inside the public research tree', 'pass': bool(evidence_valid)},
        {'check': 'all20 candidate validation requirements have deliverable traceability',
         'pass': len(tests) == 20 and test_ids == {f'V{i:02}' for i in range(1, 21)}
         and {v for r in deliverables for v in r['validation_ids']} == test_ids
         and all(t['scope'] and t['method'] and t['required_result'] for t in tests)},
        {'check': 'research order manifest does not claim implementation or candidate acceptance',
         'pass': manifest['m1_engineering_closure'] == 'O1_APPLIED; GEOGRAPHIC_SCOPE_REQUALIFICATION_PENDING'
         and manifest['owner_review_ready'] is False and manifest['approved_decisions']==['O1'] and manifest['geographic_justification_pending']==798 and manifest['m1_owner_acceptance']=='PENDING' and manifest['implementation_authorized'] is False
         and all(t['execution_status'] == 'NOT_TESTED_ON_SEPARATED_CANDIDATE' for t in tests)
         and all(p['state'] == 'NOT_STARTED' for p in phases if p['id'] != 'G0')},
    ]


if __name__ == '__main__':
    checks = validate(Path(__file__).resolve().parents[1])
    passed = all(c['pass'] for c in checks)
    print(json.dumps({'pass': passed, 'checks': checks}, indent=2))
    raise SystemExit(0 if passed else 1)
