"""Audit proposed detached scene boxes against original root footprints.

Emit selection fingerprints/aggregates, never a complete proprietary root fixture.
This audit does not generate or edit maps, resources or save files.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--records',type=Path,required=True)
    p.add_argument('--policy',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    a = p.parse_args()
    fixture = json.loads(a.records.read_text())
    policy = json.loads(a.policy.read_text())
    roots = [r for r in fixture['records'] if r['parent_id'] is None and r['world_xyz'] is not None]
    scenes = []
    for scene in policy['scenes']:
        x0,y0,x1,y1 = scene['anchor_xy_inclusive']
        inside = lambda x,y:x0<=x<=x1 and y0<=y<=y1
        selected,escaping,incoming = [],[],[]
        for r in roots:
            x,y,z = r['world_xyz'];w,h = r['dimensions_xy']
            cells = [( (x-i)%3072,(y-j)%3072 ) for i in range(w) for j in range(h)]
            own = inside(x,y)
            if own:
                selected.append(r)
                if not all(inside(cx,cy) for cx,cy in cells):
                    escaping.append(r['id'])
            elif any(inside(cx,cy) for cx,cy in cells):
                incoming.append(r['id'])
        ids = {r['id'] for r in selected}
        descendants = [r['id'] for r in fixture['records'] if r['parent_id'] is not None and r['root_id'] in ids]
        scenes.append({'id':scene['id'],'root_count':len(selected),
                       'root_ids_semantic_sha256':digest(sorted(ids)),
                       'contained_descendant_count':len(descendants),'descendant_ids_semantic_sha256':digest(sorted(descendants)),
                       'source_kind_counts':dict(Counter(r['id'].split(':')[0][:6] for r in selected)),
                       'stored_lift_counts':dict(Counter(str(r['world_xyz'][2]) for r in selected)),
                       'initial_type5_function_counts':dict(Counter(f"{r['data2']:03X}" for r in selected if r.get('egg_type')==5)),
                       'outgoing_footprint_roots':escaping,'incoming_footprint_roots':incoming,
                       'egg_dependencies':[{'root_id':r['id'],'native_type':r.get('egg_type'),'stored_lift':r['world_xyz'][2]} for r in selected if r['shape']==275]})
    out = {'schema_version':1,'scope':'Original raw-TFA footprint/whole-root closure; not native collision or conversion PASS',
           'records_sha256':hashlib.sha256(a.records.read_bytes()).hexdigest(),
           'policy_semantic_sha256':digest(policy),'scenes':scenes}
    a.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(scenes))


if __name__ == '__main__':
    main()
