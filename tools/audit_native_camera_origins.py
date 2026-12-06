"""Bound native camera origin egg exposure using private original world records."""
import argparse
import hashlib
import json
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--records', type=Path, required=True)
    p.add_argument('--selectors', type=Path, required=True)
    p.add_argument('--wgtvol', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    a = p.parse_args()
    records = json.loads(a.records.read_text())['records']
    owners = {r['id']: r['map'] for r in json.loads(a.selectors.read_text())}
    world = [r for r in records if r.get('kind') == 'IREG'
             and r.get('world_xyz') and not r.get('parent_id')]
    eggs = [r for r in world if 'egg_type' in r]
    weights = a.wgtvol.read_bytes()
    origins = []
    for r in world:
        if r['shape'] not in (519, 934):
            continue
        owner = owners[r['root_id']]
        x, y, _ = r['world_xyz']
        overlaps = [e['id'] for e in eggs
                    if owners[e['root_id']] != owner
                    and max(abs(e['world_xyz'][0]-x), abs(e['world_xyz'][1]-y)) <= 36]
        origins.append({'id': r['id'], 'shape': r['shape'], 'map': owner,
                        'xyz': r['world_xyz'], 'native_weight': weights[2*r['shape']],
                        'opposite_owner_eggs_within_36': overlaps})
    result = {'scope': 'Initial placed ball/mirror origins only; not every computed camera context',
              'envelope_tiles': 36, 'envelope_basis': '32-tile cached area plus four approach tiles',
              'zero_weight_means': 'Infinite native weight; not ordinarily draggable',
              'source_sha256': {k: hashlib.sha256(v.read_bytes()).hexdigest()
                                for k, v in [('records', a.records), ('selectors', a.selectors), ('wgtvol', a.wgtvol)]},
              'origins': origins,
              'pass': len(origins) == 8 and all(r['native_weight'] == 0 and not r['opposite_owner_eggs_within_36'] for r in origins)}
    a.output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'origins': len(origins), 'pass': result['pass']}))
    return int(not result['pass'])


if __name__ == '__main__':
    raise SystemExit(main())
