"""Build the exact owner-approved full-perimeter opening in a fresh native mod.

Only Map00 terrain changes. No world objects, Usecode, saves or installation.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
from native_resources import ocean_terrain
from refine_native_coastline import grid

ROOT=Path(__file__).resolve().parents[1]
def sha(data):return hashlib.sha256(data).hexdigest()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('base','mask','selected-roots','junctions','output'):
        parser.add_argument('--'+name,type=Path,required=True)
    a=parser.parse_args();load=lambda p:json.loads(p.read_text(encoding='utf-8'))
    approval=load(ROOT/'inventory/owner-northwest-raft-enclosure-decision.json')
    if not approval.get('implementation_authorized') or approval.get('approved_option')!='FULL_PERIMETER':
        raise ValueError('Full-perimeter implementation is not authorized')
    manifest=load(a.base/'candidate-manifest.json')
    if sha((a.base/'candidate-manifest.json').read_bytes())!=approval['approved_base_manifest_sha256']:
        raise ValueError('Wrong installed-cleanup baseline')
    for name,digest in manifest['output_sha256'].items():
        if sha((a.base/'patch'/name).read_bytes())!=digest:raise ValueError('Base payload changed: '+name)
    mask=a.mask.read_bytes();selected=load(a.selected_roots);ids=sorted(r['id']for r in selected)
    if len(mask)!=3072**2 or set(mask)-{0,1} or sum(mask)!=27754 or sha(mask)!=approval['recommended_mask_sha256']:
        raise ValueError('Not the exact approved geographic mask')
    if len(ids)!=1840 or len(set(ids))!=1840 or sha(json.dumps(ids).encode())!=approval['approved_root_ids_sha256']:
        raise ValueError('Wrong whole-floe selection')
    before_map=(a.base/'patch/u7map').read_bytes();before_chunks=(a.base/'patch/u7chunks').read_bytes()
    before=grid(before_map,before_chunks)
    for r in selected:
        x,y,z=r['world_xyz']
        if z!=0 or before[y*3072+x]&1023!=234 or not mask[y*3072+x]:raise ValueError('Ice identity mismatch')
    junctions=load(a.junctions)['retained_root_ids']
    if len(junctions)!=8 or sha(json.dumps(sorted(junctions)).encode())!=approval['retained_junction_ids_sha256']:
        raise ValueError('Wrong retained shore junctions')
    for rid in junctions:
        i=int(rid.split(':')[1],16);x,y=i%3072,i//3072
        if before[i]&1023!=234 or any(mask[yy*3072+xx]for yy in range(y-3,y+1)for xx in range(x-3,x+1)):
            raise ValueError('Protected junction touched')
    if any(mask[y*3072+x]for y in range(627,639)for x in range(964,976)):
        raise ValueError('Raft assembly touched')
    resources,terrain=ocean_terrain(before_map,before_chunks,mask)
    # ocean_terrain returns a Map01 seed for the initial converter. This stage
    # keeps the existing Map01 grid and only consumes its two Map00 resources.
    out=a.output.resolve()
    if out.exists() or not out.is_relative_to(ROOT.parents[1]/'test-output') or out.is_relative_to(a.base.resolve()) or a.base.resolve().is_relative_to(out):
        raise ValueError('Fresh private workspace output required')
    out.mkdir(parents=True);shutil.copytree(a.base/'patch',out/'patch')
    for name in ('u7map','u7chunks'):(out/'patch'/name).write_bytes(resources[name])
    hashes={name:sha((out/'patch'/name).read_bytes())for name in manifest['output_sha256']}
    changed=[name for name in hashes if hashes[name]!=manifest['output_sha256'][name]]
    if sorted(changed)!=['u7chunks','u7map']:raise ValueError('Nonterrain resource changed')
    if any(hashes[n]!=approval['approved_render_terrain_sha256'][n]for n in changed):
        raise ValueError('Output differs from the reviewed native preview')
    terrain={k:v for k,v in terrain.items()if k not in ('outputs','complete_map01_pointer_bytes_unchanged')}
    report={'scope':'APPROVED_FULL_PERIMETER_OPENING','base_manifest_sha256':approval['approved_base_manifest_sha256'],
            'mask_sha256':sha(mask),'selected_ice_instances':1840,'exact_terrain_cells':27754,
            'retained_junction_pieces':8,'terrain':terrain,'changed_resources':changed,
            'Map01_and_all_other_291_payloads_unchanged':True,'reviewed_native_terrain_reproduced':True,
            'raft_IFIX_IREG_Usecode_actors_schedules_unchanged':True,'production_engine_changes':False,
            'sailing_implementation':False,'WP7_owner_accepted':False,'native_runtime_validation':'PENDING_EXTERNAL_RECEIPT'}
    manifest['output_sha256']=hashes;manifest['WP7_raft_opening']=report
    (out/'candidate-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    (out/'raft-opening-stage.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    (out/'private-mask.bin').write_bytes(mask)
    print(json.dumps(report))

if __name__=='__main__':main()
