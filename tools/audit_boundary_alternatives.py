"""Bound a Monitor retention alternative using existing low-root contact evidence.

This produces selectors/aggregates, never maps or a claim of native reachability.
"""
import argparse
import hashlib
import json
from pathlib import Path

from reproduce_floor_model import MOUNTAINS


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('records', 'contacts', 'inventory', 'output'):
        parser.add_argument('--' + name, type=Path, required=True)
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    read = lambda p: json.loads(p.read_text(encoding='utf-8'))
    rows = {r['id']: r for r in read(args.records)['records'] if r['parent_id'] is None}
    contacts = read(args.contacts)['roots']
    original = read(args.inventory)
    sectors = read(repo / 'inventory/monitor-sector-closure-proposal.json')['sectors']
    seeds = {c for s in sectors for c in s['base_component_seeds'] + s['inherited_fragment_seeds']}
    selected = set(seeds)
    edges = [r['component_ids'] for r in contacts if len(r['component_ids']) > 1
             and not r['barge_assembly'] and rows[r['root_id']]['world_xyz'][2] < 5
             and rows[r['root_id']]['shape'] not in MOUNTAINS]
    passes = 0
    while True:
        additions = {c for edge in edges if selected.intersection(edge) for c in edge} - selected
        if not additions:
            break
        selected.update(additions)
        passes += 1
    chambers = [c for c in original['chambers'] if c['id'] in selected]
    spans = [s for c in chambers for s in c['floor_spans']]
    if len(chambers) != len(selected):
        raise ValueError('Unknown component in retention closure')
    result = {
        'schema_version': 1, 'status': 'BOUNDED_ALTERNATIVE_PROPOSAL; NOT_APPLIED',
        'scope': 'Counterfactual retention of Monitor continuous approaches; no conversion or native traversal certification',
        'input_sha256': {k: hashlib.sha256(getattr(args, k).read_bytes()).hexdigest()
                         for k in ('records', 'contacts', 'inventory')},
        'rule': 'Fixed point of existing low(<5), non-mountain, non-barge whole-root contact adjacency; conservative grouping, not proof all contacts are traversable',
        'initial_component_ids': sorted(seeds), 'retained_component_ids': sorted(selected),
        'retained_component_ids_sha256': digest(sorted(selected)),
        'closure_passes': passes, 'floor_cells': sum(x1-x0+1 for y, x0, x1 in spans),
        'bounds_for_review_only': [min(x0 for y,x0,x1 in spans), min(y for y,x0,x1 in spans),
                                   max(x1 for y,x0,x1 in spans), max(y for y,x0,x1 in spans)],
        'preferred_treatment': 'Retain the complete connected allocation and overhead/native context onMap0 up to original authored teleport/stair boundaries; do not use review bounds as a retention rectangle',
        'benefit': 'Avoids both new Monitor mouth seams, preserving native walking, nonparty/pursuit/callback/interaction behavior there and removing Harnna crypt-vs-Monitor map split if whole allocation is retained',
        'cost': 'Retains this coastal/mountain/cave footprint onMap0; may constrain later ocean/coastline design. Native atlas is not proof it is all canonical mainland. No claim all boat routes are freed.',
        'fallback': 'Retain the full seam contract wherever required relocation cuts a genuinely continuous original route; shifting a cut to an opening door does not remove that requirement',
        'validation_gate': 'Before applying the alternative, regenerate full ownership/transition/actor/schedule/mask reports and verify no unlisted continuous boundary is introduced. If closure expands materially or conflicts with required ocean footprint, revise the choice or retain the seam.',
        'unchanged_baseline': 'Existing322-row matrices remain the executed full-separation proposal; this alternative is not silently substituted into their counts.'
    }
    args.output.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'components': len(selected), 'floor_cells': result['floor_cells'],
                      'bounds': result['bounds_for_review_only']}))


if __name__ == '__main__':
    main()
