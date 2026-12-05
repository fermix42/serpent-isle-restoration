"""Classify root barriers and their exact XY stencil contacts, without conversion.

Contacts are architectural evidence, not native reachability or boundary approval.
No proprietary payloads or full room stencils are emitted.
"""
import argparse
from array import array
from collections import Counter
import hashlib
import json
from pathlib import Path

N = 3072


def role(record):
    name = record['name'].lower()
    if 'shield' in name:
        return 'DOOR_SHIELD'
    if 'frame' in name:
        return 'DOOR_FRAME'
    if 'broken' in name:
        return 'BROKEN_DOOR'
    if 'portcullis' in name:
        return 'PORTCULLIS'
    if 'sliding' in name:
        return 'SLIDING_GATE'
    if record['kind'] == 'TERRAIN_RLE':
        return 'TERRAIN_CAVE_DOOR'
    if record['door_flag']:
        return 'FLAGGED_DOOR'
    return 'OTHER_NAMED_CANDIDATE'


def build(records, original):
    labels = array('H', [0])*(N*N)
    chambers = original['chambers']
    for number, chamber in enumerate(chambers, 1):
        for y, x0, x1 in chamber['floor_spans']:
            labels[y*N+x0:y*N+x1+1] = array('H', [number])*(x1-x0+1)
    rows = []
    for record in records:
        if record['parent_id'] is not None:
            continue
        name = record['name'].lower()
        if not (record['door_flag'] or 'door' in name or 'portcullis' in name):
            continue
        x, y, z = record['world_xyz']
        width, depth = record['dimensions_xy']
        x0, y0 = x-width+1, y-depth+1
        footprint, perimeter = set(), set()
        for yy in range(max(0, y0), min(N, y+1)):
            for xx in range(max(0, x0), min(N, x+1)):
                if labels[yy*N+xx]: footprint.add(labels[yy*N+xx])
        for xx in range(max(0, x0), min(N, x+1)):
            for yy in (y0-1, y+1):
                if 0 <= yy < N and labels[yy*N+xx]: perimeter.add(labels[yy*N+xx])
        for yy in range(max(0, y0), min(N, y+1)):
            for xx in (x0-1, x+1):
                if 0 <= xx < N and labels[yy*N+xx]: perimeter.add(labels[yy*N+xx])
        ids = lambda values: [chambers[n-1]['id'] for n in sorted(values)]
        rows.append({'root_id': record['id'], 'role': role(record),
                     'raw_tfa_door_flag': record['door_flag'], 'source_lift': z,
                     'footprint_component_ids': ids(footprint),
                     'orthogonal_perimeter_component_ids': ids(perimeter),
                     'status': 'EXACT_XY_STENCIL_CONTACT; NOT_3D_TRAVERSAL_OR_APPROVED_OWNERSHIP'})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--records', type=Path, required=True)
    parser.add_argument('--inventory', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    records = json.loads(args.records.read_text())['records']
    original = json.loads(args.inventory.read_text())
    rows = build(records, original)
    counts = {'candidates': len(rows), 'roles': dict(Counter(r['role'] for r in rows)),
              'flagged': sum(r['raw_tfa_door_flag'] for r in rows),
              'zero_floor_contacts': sum(not(r['footprint_component_ids'] or r['orthogonal_perimeter_component_ids']) for r in rows),
              'multiple_floor_contacts': sum(len(set(r['footprint_component_ids']+r['orthogonal_perimeter_component_ids'])) > 1 for r in rows)}
    result = {'scope': 'Curated barrier identities/roles and XY stencil contacts; not a proprietary world extract or native collision model',
              'model_sha256': hashlib.sha256(args.inventory.read_bytes()).hexdigest(),
              'record_fixture_sha256': hashlib.sha256(args.records.read_bytes()).hexdigest(),
              'counts': counts, 'barriers': rows}
    metadata = {k: v for k, v in result.items() if k != 'barriers'}
    content = json.dumps(metadata, indent=2)[:-2]+',\n  "barriers": [\n'
    content += ',\n'.join('    '+json.dumps(row) for row in rows)
    args.output.write_text(content+'\n  ]\n}\n', encoding='utf-8')
    print(json.dumps(counts))


if __name__ == '__main__':
    main()
