"""Reproduce bounded original mountain-roof and associated-root anchor evidence.

This is static XY/height context, not a native collision or arrival certificate.
"""
import argparse
import hashlib
import json
from pathlib import Path

from reproduce_floor_model import MOUNTAINS, N

NORMAL = MOUNTAINS-{436,437,444,448,466,477}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--records',type=Path,required=True)
    p.add_argument('--static',type=Path,required=True)
    p.add_argument('--reviews',type=Path,required=True)
    p.add_argument('--areas',nargs='+',required=True)
    p.add_argument('--output',type=Path,required=True)
    args = p.parse_args()
    fixture = json.loads(args.records.read_text())
    roots = {r['id']:r for r in fixture['records'] if r['parent_id'] is None}
    tfa = (args.static/'tfa.dat').read_bytes()
    if hashlib.sha256(tfa).hexdigest()!=fixture['source_sha256']['tfa.dat']:
        raise ValueError('TFA does not match original record fixture')
    policy = json.loads(args.reviews.read_text())
    areas = {r['id']:r for r in policy['areas']}
    roofs = []
    for r in roots.values():
        if r['shape_class']!=14 or r['shape'] not in MOUNTAINS:
            continue
        x,y,z = r['world_xyz'];w,h = r['dimensions_xy']
        if r['shape'] in NORMAL and r['frame']==0 and tfa[r['shape']*3+2]&128:
            x,y,w,h = x//16*16+15,y//16*16+15,16,16
        roofs.append((r['id'],x,y,z,w,h))
    rows = []
    selected = []
    for aid in args.areas:
        area = areas[aid]
        for x,y,z in area['points_xyz']:
            overhead = [{'root_id':rid,'stored_z':rz} for rid,rx,ry,rz,w,h in roofs
                        if z<rz and (rx-x)%N<w and (ry-y)%N<h]
            rows.append({'area':aid,'xyz':[x,y,z],'proposed_map':area['proposed_map'],
                         'overhead_stored_mountain_roofs':overhead})
        for rid in area.get('associated_root_ids',[]):
            r = roots[rid]
            selected.append({'area':aid,'root_id':rid,'shape':r['shape'],'frame':r['frame'],
                             'xyz':r['world_xyz'],'native_egg_type':r.get('egg_type')})
    result = {'schema_version':1,'scope':'Selected reviewed anchor XY/stored-height roof context and associated gate roots; not final volumes/collision/arrival',
              'records_sha256':hashlib.sha256(args.records.read_bytes()).hexdigest(),
              'review_policy_semantic_sha256':hashlib.sha256(json.dumps(policy,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
              'points':rows,'associated_roots':selected}
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'points':len(rows),'associated_roots':len(selected),
                      'points_with_roof':sum(bool(r['overhead_stored_mountain_roofs']) for r in rows)}))


if __name__ == '__main__':
    main()
