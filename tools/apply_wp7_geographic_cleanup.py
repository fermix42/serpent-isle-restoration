"""Apply the owner-reviewed WP7 cleanup to a fresh private candidate only.

Reuse native terrain/FLEX primitives; preserve original ordering, complete roots,
shared terrain, Map01 terrain, actors, duties and Usecode. No installation here.
"""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import shutil
import struct
from native_resources import read_flex, write_flex, ocean_terrain, partition_ifix
from read_world_records import WorldRecords

ROOT = Path(__file__).resolve().parents[1]

def digest(b): return hashlib.sha256(b).hexdigest()

def move_trap(files, static):
    """Move exactly the original local missile egg; accept an already-correct copy."""
    parsed = []
    for name in ('u7ireg47', 'map01/u7ireg47'):
        w = WorldRecords(static)
        w.ireg_list(files[name], 0, 0x47, 'u7ireg47', None, None)
        matches = [r for r in w.records if r['parent_id'] is None and
                   r.get('world_xyz') == [2935,1426,1] and r['shape'] == 200 and r['frame'] == 4]
        parsed.append(matches)
    if list(map(len, parsed)) == [0,1]: return files, False
    if list(map(len, parsed)) != [1,0]: raise ValueError('Ambiguous/missing original missile trap; no speculative repair')
    r = parsed[0][0]
    if (r.get('egg_type'),r.get('data1'),r.get('data2'),r.get('probability')) != (6,676,10244,100):
        raise ValueError('Missile trap state differs from original; explicit review required')
    start,end = r['record_offset'],r['subtree_end']
    payload = files['u7ireg47'][start:end]
    if len(payload) != 13: raise ValueError('Unexpected trap subtree')
    result = dict(files)
    result['u7ireg47'] = files['u7ireg47'][:start]+files['u7ireg47'][end:]
    result['map01/u7ireg47'] = files['map01/u7ireg47']+payload
    # Top-level native separators do not change object chunk ownership. Parse
    # the appended record through the original reader before accepting it.
    after,changed = move_trap(result, static)
    if changed: raise ValueError('Trap migration is not idempotent')
    return result, True

def transform_initgame(data, static):
    outer=read_flex(data);files={};map_index=None;inner=None
    for i,m in enumerate(outer):
        name=m[:13].split(b'\0')[0]
        if name==b'u7ireg47': files['u7ireg47']=m[13:];outer_index=i
        if name==b'map01':
            map_index=i;inner=read_flex(m[13:])
            for j,n in enumerate(inner):
                if n[:13].split(b'\0')[0]==b'u7ireg47': files['map01/u7ireg47']=n[13:];inner_index=j
    result,changed=move_trap(files,static)
    if not changed: raise ValueError('Base candidate already corrected')
    outer[outer_index]=outer[outer_index][:13]+result['u7ireg47']
    inner[inner_index]=inner[inner_index][:13]+result['map01/u7ireg47']
    prior=outer[map_index]
    outer[map_index]=prior[:13]+write_flex(inner,prior[13:141])
    return write_flex(outer,data[:128])

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('base','proposal','owner-selection','selectors','fixtures','static','output'): p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();out=a.output.resolve()
    if out.exists() or not out.is_relative_to(ROOT.parents[1]/'test-output'): raise ValueError('Fresh private output required')
    load=lambda p:json.loads(p.read_text(encoding='utf-8'))
    manifest=load(a.base/'candidate-manifest.json');proposal=load(a.proposal)
    approval=load(ROOT/'inventory/approved-wp7-painted-cleanup.json')
    if not approval['implementation_authorized'] or digest(a.proposal.read_bytes())!=approval['proposal_sha256']:
        raise ValueError('This proposal is not the owner-approved cleanup')
    if digest((a.base/'candidate-manifest.json').read_bytes())!=proposal['baseline_manifest_sha256']: raise ValueError('Wrong baseline')
    for n,h in manifest['output_sha256'].items():
        if digest((a.base/'patch'/n).read_bytes())!=h: raise ValueError('Base changed: '+n)
    before={r['id']:r['map'] for r in load(a.selectors)};owners=dict(before)
    if digest(json.dumps(load(a.selectors),sort_keys=True,separators=(',',':')).encode())!=manifest['selector_sha256']['canonical']: raise ValueError('Wrong original ownership')
    fixture=load(a.fixtures);records={r['id']:r for r in fixture['records']};mask=bytearray(3072**2);moves=set()
    for area in proposal['areas']:
        for y,lo,hi in area['terrain_spans']: mask[y*3072+lo:y*3072+hi+1]=b'\1'*(hi-lo+1)
        moves.update(r['id'] for r in area['proposed_root_moves'])
    if len(moves)!=72 or sum(mask)!=14150: raise ValueError('Approved cleanup extent differs')
    # Native export demonstrated that this painted flat has water TFA but
    # non-ocean artwork. Do not infer visual ocean from collision flags alone.
    selection=load(a.owner_selection)
    if digest(a.owner_selection.read_bytes())!=proposal['owner_selection_sha256']: raise ValueError('Wrong owner paint')
    x,y=2896,1434
    if not any(yy==y and lo<=x<=hi and bits==1 for yy,lo,hi,bits in selection['spans']): raise ValueError('Frame correction outside approved paint')
    mapdata=(a.base/'patch/u7map').read_bytes();chunkdata=(a.base/'patch/u7chunks').read_bytes()
    index=(y//256*12+x//256)*256+(y%256//16)*16+x%256//16
    pointer=struct.unpack_from('<H',mapdata,index*2)[0]
    word=struct.unpack_from('<H',chunkdata,pointer*512+(y%16*16+x%16)*2)[0]
    if word!=57*1024 or mask[y*3072+x]: raise ValueError('Painted native artwork artifact fingerprint differs')
    mask[y*3072+x]=1
    for rid in moves:
        if before[rid]!=0 or records[rid]['parent_id'] is not None: raise ValueError('Not a unique original Map00 root')
        owners[rid]=1
    resources,terrain=ocean_terrain((a.base/'patch/u7map').read_bytes(),(a.base/'patch/u7chunks').read_bytes(),mask)
    resources.pop('map01/u7map')  # Map01 retains its existing original pointer grid.
    for source in sorted({records[r]['source'] for r in moves if records[r]['kind']=='IFIX'}):
        original=(a.static/source).read_bytes()
        previous,_=partition_ifix(original,source,before);updated,_=partition_ifix(original,source,owners)
        for m in (0,1):
            name=source if m==0 else 'map01/'+source
            if (a.base/'patch'/name).read_bytes()!=previous[m]: raise ValueError('IFIX base differs from original partition')
            resources[name]=updated[m]
    resources['initgame.dat']=transform_initgame((a.base/'patch/initgame.dat').read_bytes(),a.static)
    out.mkdir(parents=True);shutil.copytree(a.base/'patch',out/'patch')
    for n,data in resources.items(): (out/'patch'/n).write_bytes(data)
    hashes={n:digest((out/'patch'/n).read_bytes())for n in manifest['output_sha256']}
    changed=[n for n,h in hashes.items()if h!=manifest['output_sha256'][n]]
    report={'scope':'OWNER_APPROVED_PAINTED_CLEANUP; ICE_ENCLOSURE_AND_SAILING_EXCLUDED','base_manifest_sha256':proposal['baseline_manifest_sha256'],'proposal_sha256':digest(a.proposal.read_bytes()),'moved_canonical_roots':72,'terrain_cells':sum(mask),'painted_non_ocean_art_with_water_TFA':[2896,1434,0,57],'terrain':terrain,'changed_resources':changed,'Usecode_unchanged':hashes['usecode']==manifest['output_sha256']['usecode'],'Map01_pointer_grid_unchanged':hashes['map01/u7map']==manifest['output_sha256']['map01/u7map'],'moved_missile_traps':1,'all_other_resource_bytes_unchanged':True,'native_runtime_validation':'PENDING','owner_original_save_archives_changed':False}
    manifest['output_sha256']=hashes;manifest['WP7_approved_cleanup']=report
    (out/'candidate-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    (out/'cleanup-stage.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    (out/'private-updated-root-owners.json').write_text(json.dumps(owners),encoding='utf-8')
    (out/'private-terrain-mask.bin').write_bytes(mask)
    print(json.dumps(report))

if __name__=='__main__': main()
