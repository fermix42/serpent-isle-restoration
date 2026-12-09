"""Compose the three owner-approved WP7 layers without overwriting shared terrain.

Staging only; installation and preservation checks are separate. Input hashes
must match the review receipts, and every layer is compared to the same baseline.
"""
import argparse
from array import array
import hashlib
import json
from pathlib import Path
import shutil
import struct

from refine_native_coastline import grid, W


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load(p):
    return json.loads(p.read_text())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('base','southern','ice','dock','output'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--owner-approved',action='store_true')
    a = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    if not a.owner_approved:
        raise ValueError('This composition requires explicit owner implementation approval')
    if a.output.exists() or not a.output.resolve().is_relative_to(root.parents[1]/'test-output'):
        raise ValueError('Fresh private test-output destination required')
    if sha(a.base/'candidate-manifest.json') != '9b9c29a29215ca5de55552e6fe9ebf294e5e01e0685885f32a0ec3f2f2fb691b':
        raise ValueError('Expected shared review baseline')
    manifest = load(a.base/'candidate-manifest.json')
    for name,h in manifest['output_sha256'].items():
        if sha(a.base/'patch'/name)!=h: raise ValueError('Baseline changed: '+name)
    chunks = (a.base/'patch/u7chunks').read_bytes()
    md0 = (a.base/'patch/u7map').read_bytes()
    before = grid(md0,chunks)
    after = array('H',before)
    reviewed = [
        ('southern_cap',a.southern,1,load(root/'validation/wp7-cliff-profile-review.json')['private_proposal_manifest_sha256']),
        ('connected_icy_bank',a.ice,768,load(root/'validation/wp7-ice-cliff-review.json')['proposal_manifest_sha256']),
        ('dock_caps',a.dock,12,load(root/'validation/wp7-dock-cliff-review.json')['private_proposal_manifest_sha256']),
    ]
    edits = {};layers = []
    for name,p,count,expected in reviewed:
        if sha(p/'candidate-manifest.json')!=expected: raise ValueError('Unreviewed layer: '+name)
        m = load(p/'candidate-manifest.json')
        for n,h in m['output_sha256'].items():
            if sha(p/'patch'/n)!=h: raise ValueError('Layer payload changed: '+name+'/'+n)
        allowed = {'u7map','u7chunks'}|({'shapes.vga'} if name=='connected_icy_bank' else set())
        if any(h!=manifest['output_sha256'][n] and n not in allowed for n,h in m['output_sha256'].items()):
            raise ValueError('Unexpected resource change in '+name)
        if not (p/'patch/u7chunks').read_bytes().startswith(chunks):
            raise ValueError('Shared terrain prefix changed in '+name)
        world = grid((p/'patch/u7map').read_bytes(),(p/'patch/u7chunks').read_bytes())
        delta = {i:int(y)for i,(x,y)in enumerate(zip(before,world))if x!=y}
        if len(delta)!=count or edits.keys()&delta.keys(): raise ValueError('Layer size/conflict: '+name)
        for i,w in delta.items(): after[i]=w
        edits.update(delta)
        layers.append({'name':name,'manifest_sha256':sha(p/'candidate-manifest.json'),'exact_tiles':count})
    assert len(edits)==781
    pool = [chunks[i:i+512]for i in range(0,len(chunks),512)]
    lookup = {b:i for i,b in enumerate(pool)};md = bytearray(md0)
    for i in range(36864):
        sc,ci = divmod(i,256);x,y = sc%12*256+ci%16*16,sc//12*256+ci//16*16
        tile = array('H')
        for yy in range(16): tile.extend(after[(y+yy)*W+x:(y+yy)*W+x+16])
        b = tile.tobytes()
        if b not in lookup:
            if len(pool)>=65536: raise ValueError('Terrain pool exhausted')
            lookup[b]=len(pool);pool.append(b)
        struct.pack_into('<H',md,i*2,lookup[b])
    a.output.mkdir(parents=True);shutil.copytree(a.base/'patch',a.output/'patch')
    (a.output/'patch/u7map').write_bytes(md)
    (a.output/'patch/u7chunks').write_bytes(b''.join(pool))
    shutil.copy2(a.ice/'patch/shapes.vga',a.output/'patch/shapes.vga')
    manifest.update(stage='WP7_OWNER_APPROVED_COMBINED_GEOGRAPHIC_CORRECTIONS',installable_for_compatibility_testing=True)
    manifest['WP7_approved_batch']={'date':'2026-12-08','owner_approved_implementation':True,'layers':layers,'exact_tiles':781,'WP7':'OPEN','WP8':'HELD'}
    manifest['output_sha256']={n:sha(a.output/'patch'/n)for n in manifest['output_sha256']}
    (a.output/'candidate-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    (a.output/'.incomplete').write_text('Combined native checks required before installation.\n')
    print(json.dumps({'exact_tiles':781,'appended_templates':len(pool)-len(chunks)//512,
                      'manifest_sha256':sha(a.output/'candidate-manifest.json')}))


if __name__=='__main__':
    main()
