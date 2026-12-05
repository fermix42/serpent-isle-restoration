"""Compare proposed upper-layer roots with stored mountain-roof heights.

Native XY roof coverage is reproduced from source rules, but stored roof Z is
NOT native SI dungeon ceiling (which is forced to5). No ownership is approved.
"""
import argparse
from array import array
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path

from reproduce_floor_model import MOUNTAINS, N

NORMAL = {180, 182, 183, 324, 394, 941, 969, 983}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--records', type=Path, required=True)
    parser.add_argument('--contacts', type=Path, required=True)
    parser.add_argument('--static', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--private-output', type=Path, required=True)
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    private = args.private_output.resolve()
    if private.is_relative_to(repo) and not private.is_relative_to(repo/'local'):
        raise ValueError('Full root layer classifications must remain private/local')
    records = json.loads(args.records.read_text())['records']
    roots = {r['id']: r for r in records if r['parent_id'] is None}
    contacts = json.loads(args.contacts.read_text())['roots']
    tfa = (args.static/'tfa.dat').read_bytes()
    roof_bits = array('H', [0])*(N*N)
    roof_count = 0
    for record in roots.values():
        if record['shape_class'] != 14 or record['shape'] not in MOUNTAINS:
            continue
        roof_count += 1
        x, y, z = record['world_xyz']
        if not 0 <= z < 16:
            raise ValueError('Non-original roof lift')
        w, h = record['dimensions_xy']
        if record['shape'] in NORMAL and record['frame'] == 0 and tfa[record['shape']*3+2] & 128:
            x, y, w, h = (x//16)*16+15, (y//16)*16+15, 16, 16
        for yy in range(y-h+1, y+1):
            for xx in range(x-w+1, x+1):
                roof_bits[(yy % N)*N+(xx % N)] |= 1 << z
    counts, conditional_counts, shapes, by_component = Counter(), Counter(), defaultdict(Counter), defaultdict(Counter)
    classified, teleports = [], []
    for contact in contacts:
        if contact['layer_class'] not in ('HIGH_MAP1', 'HIGH_MIXED_MAPS'):
            continue
        record = roots[contact['root_id']]
        if record['shape_class'] == 14 and record['shape'] in MOUNTAINS:
            continue
        x, y, z = record['world_xyz']
        w, h = record['dimensions_xy']
        bits = roof_bits[y*N+x]
        above = bits >> (z+1)
        if above:
            tag = 'ANCHOR_BELOW_STORED_ROOF'
        elif bits:
            tag = 'ANCHOR_AT_OR_ABOVE_STORED_ROOF'
        else:
            tag = 'NO_MOUNTAIN_ROOF_AT_ANCHOR'
        footprint_above = sum(bool(roof_bits[(yy % N)*N+(xx % N)] >> (z+1))
                              for yy in range(y-h+1, y+1) for xx in range(x-w+1, x+1))
        row = {'root_id': record['id'], 'classification': tag,
               'stored_roof_lifts_at_anchor': [i for i in range(16) if bits & (1 << i)],
               'footprint_cells_below_stored_roof': footprint_above,
               'footprint_cell_count': w*h, 'component_ids': contact['component_ids'],
               'status': 'LAYER_EVIDENCE_ONLY; NOT_MAP_ASSIGNMENT'}
        classified.append(row)
        counts[tag] += 1
        if contact['conditional_component_ids']:
            conditional_counts[tag] += 1
        shapes[tag][(record['shape'], record['name'])] += 1
        for cid in contact['component_ids']:
            by_component[cid][tag] += 1
        if record.get('egg_type') == 7:
            teleports.append({**row, 'source_xyz': record['world_xyz']})
    private.write_text(json.dumps({'scope': 'PRIVATE_UPPER_ROOT_LAYER_FIXTURE', 'roots': classified}, separators=(',', ':'))+'\n', encoding='utf-8')
    result = {'scope': 'Stored-height evidence for upper roots contacting proposed Map1 floors; native XY coverage, not native ceiling or reachability',
              'native_si_dungeon_ceiling': 5, 'roof_records': roof_count,
              'input_sha256': {k: hashlib.sha256(p.read_bytes()).hexdigest() for k, p in [('records', args.records), ('contacts', args.contacts), ('tfa', args.static/'tfa.dat')]},
              'counts': dict(counts), 'conditional_counts': dict(conditional_counts), 'type7_sources': teleports,
              'limitations': ['Stored roof lift is not native SI ceiling5', 'Includes four initial IREG mountain roofs as stored geometry; native IFIX-time setup does not certify their later mutation/loading behavior', 'Base original TFA and known SI mountain metadata assumed; native supplemental/patch changes require reconciliation'],
              'shape_counts': {tag: [{'shape': s, 'name': name, 'count': count} for (s, name), count in values.most_common()] for tag, values in shapes.items()},
              'per_component_counts': dict(sorted(by_component.items())),
              'rule': 'Aboveground structures at actual sites remain Map0. Stored roof evidence and prior scene semantics must distinguish genuine upper underground layers from detached aboveground/special allocations; no blanket Map1 rule.'}
    args.output.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({'roof_records': roof_count, 'upper_root_counts': dict(counts),
                      'type7_sources': [(r['root_id'], r['classification'], r['stored_roof_lifts_at_anchor']) for r in teleports]}))


if __name__ == '__main__':
    main()
