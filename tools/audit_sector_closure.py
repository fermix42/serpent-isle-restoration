"""Audit proposed low-layer root closure; do not write game resources.

Small (at most three-cell) stencil fragments touching the same root footprint or
orthogonal perimeter inherit the proposed sector. Larger neighbors are reported,
not silently absorbed. Raw-TFA footprints are a research model, not native proof.
"""
import argparse
from array import array
from collections import Counter
import hashlib
import json
from pathlib import Path

N = 3072


def contacts(record, labels):
    x, y, _ = record['world_xyz']
    w, h = record.get('barge_dimensions_xy', record['dimensions_xy'])
    found = set()
    for yy in range(max(0, y-h), min(N, y+2)):
        for xx in range(max(0, x-w), min(N, x+2)):
            if xx in (x-w, x+1) and yy in (y-h, y+1):
                continue
            value = labels[yy*N+xx]
            if value:
                found.add(value)
    return found


def audit(entrance, chambers, labels, records):
    numbers = {c['id']: i for i, c in enumerate(chambers, 1)}
    wanted = {numbers[c] for c in entrance['floor_component_seeds']}
    original = set(wanted)
    low, high = entrance['proposed_low_layer']
    roots = [r for r in records if r['parent_id'] is None and low <= r['world_xyz'][2] <= high]
    cache = {}
    passes = 0
    while True:
        passes += 1
        bounds = [min(chambers[n-1]['bounds'][0] for n in wanted),
                  min(chambers[n-1]['bounds'][1] for n in wanted),
                  max(chambers[n-1]['bounds'][2] for n in wanted),
                  max(chambers[n-1]['bounds'][3] for n in wanted)]
        selected, neighboring = [], set()
        for record in roots:
            x, y, _ = record['world_xyz']
            w, h = record.get('barge_dimensions_xy', record['dimensions_xy'])
            if x+1 < bounds[0] or y+1 < bounds[1] or x-w > bounds[2] or y-h > bounds[3]:
                continue
            if record['id'] not in cache:
                cache[record['id']] = contacts(record, labels)
            touched = cache[record['id']]
            if touched & wanted:
                selected.append(record)
                neighboring |= touched-wanted
        additions = {n for n in neighboring if chambers[n-1]['floor_tiles'] <= 3}
        if not additions:
            break
        wanted |= additions
    selected_ids = {r['id'] for r in selected}
    descendants = [r['id'] for r in records if r['parent_id'] is not None and r['root_id'] in selected_ids]
    shared = [{'root_id': r['id'], 'other_component_ids': [chambers[n-1]['id'] for n in sorted(cache[r['id']]-wanted)]}
              for r in selected if cache[r['id']]-wanted]
    crossing = [{'root_id': r['id'], 'base_lift': r['world_xyz'][2], 'height': r['height']}
                for r in selected if r['world_xyz'][2]+r['height'] > high+1]
    report = {'entrance': entrance['id'],
              'base_component_seeds': entrance['floor_component_seeds'],
              'inherited_fragment_seeds': [chambers[n-1]['id'] for n in sorted(wanted-original)],
              'base_floor_cells': sum(chambers[n-1]['floor_tiles'] for n in original),
              'closed_floor_cells': sum(chambers[n-1]['floor_tiles'] for n in wanted),
              'closure_passes': passes, 'low_root_candidates': len(selected),
              'contained_descendants': len(descendants),
              'candidate_kinds': dict(Counter(r['kind'] for r in selected)),
              'shared_larger_component_contacts': shared,
              'crossing_upper_lift_plane': crossing,
              'root_id_set_sha256': hashlib.sha256(('\n'.join(sorted(selected_ids))+'\n').encode()).hexdigest(),
              'status': 'DETERMINISTIC_LOW_LAYER_PROPOSAL; NATIVE_METADATA_ROOF_AND_TERRAIN_CLOSURE_PENDING'}
    return report, {'root_ids': sorted(selected_ids), 'contained_ids': sorted(descendants)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--records', type=Path, required=True)
    parser.add_argument('--inventory', type=Path, required=True)
    parser.add_argument('--cuts', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--private-roots', type=Path, required=True)
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    private = args.private_roots.resolve()
    if private.is_relative_to(repo) and not private.is_relative_to(repo/'local'):
        raise ValueError('Complete root selections must stay private/local')
    records = json.loads(args.records.read_text())['records']
    original = json.loads(args.inventory.read_text())
    chambers = original['chambers']
    labels = array('H', [0])*(N*N)
    for number, chamber in enumerate(chambers, 1):
        for y, x0, x1 in chamber['floor_spans']:
            labels[y*N+x0:y*N+x1+1] = array('H', [number])*(x1-x0+1)
    cuts = json.loads(args.cuts.read_text())
    reports, raw = [], {}
    for entrance in cuts['entrances']:
        report, roots = audit(entrance, chambers, labels, records)
        reports.append(report)
        raw[entrance['id']] = roots
    private.write_text(json.dumps(raw, indent=2)+'\n', encoding='utf-8')
    result = {'scope': 'Proposed structural XY/root closure, not implementation or native geometry certification',
              'cut_definitions_semantic_sha256': hashlib.sha256(json.dumps(cuts, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
              'source_sha256': {k: hashlib.sha256(p.read_bytes()).hexdigest()
                                for k, p in [('records', args.records), ('inventory', args.inventory), ('cuts', args.cuts)]},
              'sectors': reports}
    args.output.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps([{k: r[k] for k in ('entrance', 'closed_floor_cells', 'low_root_candidates', 'contained_descendants', 'shared_larger_component_contacts', 'crossing_upper_lift_plane')} for r in reports]))


if __name__ == '__main__':
    main()
