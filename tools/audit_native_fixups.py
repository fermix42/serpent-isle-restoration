"""Bind reviewed native SI loading and hatch fixups to original root records.

Curated technical findings only; no original payloads or source excerpts emitted.
Candidate binding deliberately ignores quality, to avoid confusing encoded IREG
quality bytes with class-specific native quality semantics.
"""
import argparse
import hashlib
import json
from pathlib import Path

SPECS = [
    ('pirate-egg', [647, 1899, 0], 275, 7, 'REMOVE_ONE', None),
    ('monitor-carpet-high', [1035, 2572, 8], 483, 1, 'REMOVE_ALL', None),
    ('monitor-carpet-middle', [1034, 2571, 6], 483, 1, 'REMOVE_ONE', None),
    ('monitor-carpet-low', [1034, 2571, 5], 483, 1, 'REMOVE_ALL', None),
    ('neyobi-fur', [1012, 873, 0], 867, 13, 'MOVE_ONE', [1013, 873, 1]),
    ('moonshade-bread', [2381, 1896, 2], 377, 1, 'REMOVE_ONE', None),
    ('moonshade-flour', [2378, 1890, 2], 863, 16, 'REMOVE_ONE', None),
    ('moonshade-dough', [2369, 1896, 2], 863, 17, 'REMOVE_ONE', None),
    ('skullcrusher-instrument-a', [35, 1942, 0], 690, 0, 'REMOVE_ONE', None),
    ('skullcrusher-instrument-b', [35, 1954, 0], 692, 0, 'REMOVE_ONE', None),
    ('skullcrusher-spider-egg', [60, 1937, 0], 275, 0, 'REMOVE_ONE', None),
    ('thoxa-dock-weather', [406, 2548, 0], 275, 4, 'REMOVE_ONE', None),
    ('silver-seed-lever', [2936, 2726, 0], 787, 5, 'MOVE_ONE', [2937, 2727, 2]),
]

HATCH_RULES = [
    ([1287, 2568, 0], 'CLEAR_HATCHED_SERPENT_STAFF', False),
    ([2844, 2934, 2], 'FORCE_AUTO_RESET_SILVER_SEED_STAIR', True),
    ([2843, 2934, 1], 'FORCE_AUTO_RESET_SILVER_SEED_STAIR', True),
    ([3015, 2840, 0], 'FORCE_AUTO_RESET_SILVER_SEED_STAIR', True),
    ([2950, 2887, 0], 'FORCE_AUTO_RESET_SILVER_SEED_STAIR', True),
    ([2859, 3048, 2], 'FORCE_AUTO_RESET_SILVER_SEED_STAIR', True),
    ([2884, 3047, 2], 'FORCE_AUTO_RESET_SILVER_SEED_STAIR', True),
    ([2983, 2887, 0], 'FORCE_AUTO_RESET_SILVER_SEED_STAIR', True),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--records', type=Path, required=True)
    parser.add_argument('--engine', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    roots = [r for r in json.loads(args.records.read_text())['records']
             if r['parent_id'] is None]
    rows = []
    for name, xyz, shape, frame, action, destination in SPECS:
        matches = [r for r in roots if r['world_xyz'][:2] == xyz[:2] and
                   r['shape'] == shape and r['frame'] == frame]
        rows.append({'id': 'NF-'+name, 'source_xyz': xyz, 'shape': shape,
                     'frame': frame, 'action': action, 'destination_xyz': destination,
                     'initial_candidate_ids': [r['id'] for r in matches],
                     'initial_candidate_xyz': [r['world_xyz'] for r in matches],
                     'search_geometry': 'NATIVE_RADIUS_ZERO_FILTERS_XY_NOT_Z',
                     'quality_filter': 'NATIVE_FILTER_MUST_BE_PRESERVED; NOT_APPLIED_TO_RAW_CANDIDATE_BINDING',
                     'current_registration': 'IREG_LOAD_FIXUP_ANY_MAP' if name == 'silver-seed-lever' else 'INITIAL_ACTIVE_MAP_PATCH_COLLECTION',
                     'destination_map_binding': 'FOLLOW_APPROVED_ROOT_OWNER',
                     'implementation': 'NOT_STARTED'})
    hatch_rows = []
    for xyz, effect, type7_only in HATCH_RULES:
        matches = [r for r in roots if r['world_xyz'] == xyz and 'egg_type' in r]
        hatch_rows.append({'source_xyz': xyz, 'effect': effect,
                           'initial_egg_ids': [r['id'] for r in matches],
                           'initial_egg_types': [r['egg_type'] for r in matches],
                           'requires_native_type7': type7_only,
                           'map_filter': 'NONE_IN_NATIVE_RULE',
                           'treatment': ('Retain same-map type7 when endpoints share Map1. If any is converted to11, explicitly preserve effective auto_reset because the native type7-only workaround no longer applies.' if type7_only else 'Preserve original instance and repeated-hatch semantics on its approved map; no coordinate repair.'),
                           'validation': 'Repeated hatch and save/load on approved map; unrelated eggs at identicalXYZ on another map must not inherit restoration fixup intent.'})
    paths = ['gamemgr/sigame.cc', 'objs/mappatch.cc', 'gamemap.cc', 'objs/chunks.cc', 'objs/egg.cc']
    result = {'scope': 'Native SI world-loading dependencies; source-reviewed, not runtime-tested on separated maps',
              'source_sha256': {p: hashlib.sha256((args.engine/p).read_bytes()).hexdigest() for p in paths},
              'original_fixture_sha256': hashlib.sha256(args.records.read_bytes()).hexdigest(),
              'count': len(rows), 'fixups': rows,
              'hatch_rule_count': len(hatch_rows), 'hatch_rules': hatch_rows}
    args.output.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({'load_fixups': len(rows), 'hatch_rules': len(hatch_rows),
                      'candidate_counts': {r['id']: len(r['initial_candidate_ids']) for r in rows},
                      'hatch_candidate_counts': [len(r['initial_egg_ids']) for r in hatch_rows]}))


if __name__ == '__main__':
    main()
