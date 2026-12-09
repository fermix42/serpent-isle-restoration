"""Prepare the two WP7 dock-side cliff end caps in a fresh private candidate.

Conventional terrain only. Existing native corners/front faces replace four
unfinished end segments and eight blank anchors, preserving XYZ and footprints.
Never installs; the owner's geographic implementation hold remains in force.
"""
import argparse
from array import array
import hashlib
import json
from pathlib import Path
import shutil
import struct

from refine_native_coastline import grid, W


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('base', 'static', 'output'):
        parser.add_argument('--'+name, type=Path, required=True)
    a = parser.parse_args()
    if a.output.exists() or not a.output.resolve().is_relative_to(Path(__file__).resolve().parents[3]/'test-output'):
        raise ValueError('Fresh private test-output destination required')
    raw = (a.base/'candidate-manifest.json').read_bytes()
    if sha(raw) != '9b9c29a29215ca5de55552e6fe9ebf294e5e01e0685885f32a0ec3f2f2fb691b':
        raise ValueError('Expected unchanged installed WP7 baseline')
    manifest = json.loads(raw)
    for name, digest in manifest['output_sha256'].items():
        if sha((a.base/'patch'/name).read_bytes()) != digest:
            raise ValueError('Baseline payload mismatch: '+name)
    tfa = (a.static/'tfa.dat').read_bytes()
    if any(tfa[s*3:s*3+3] != bytes([168,0,27]) for s in (195,395)):
        raise ValueError('Expected native solid4x4, height5 mountain family')
    md0 = (a.base/'patch/u7map').read_bytes()
    chunks = (a.base/'patch/u7chunks').read_bytes()
    before = grid(md0, chunks)
    after = array('H', before)
    expected = [395+7*1024]+[48+4*1024]*4+[395+2*1024]
    faces = [(195,7),(395,4),(395,5),(395,4),(395,5),(195,4)]
    edits = []
    for start in (2063,2111):
        for offset, (shape,frame) in enumerate(faces):
            x,y = start+offset*4,1247
            i = y*W+x
            if before[i] != expected[offset]:
                raise ValueError('Unexpected original end segment/floor at '+str((x,y)))
            after[i] = shape+frame*1024
            edits.append({'xyz':[x,y,0], 'before':int(before[i]), 'after':int(after[i]),
                          'shape':shape, 'frame':frame})
    pool = [chunks[i:i+512] for i in range(0,len(chunks),512)]
    lookup = {b:i for i,b in enumerate(pool)}
    md = bytearray(md0)
    for i in range(36864):
        sc,ci = divmod(i,256)
        x,y = sc%12*256+ci%16*16, sc//12*256+ci//16*16
        tile = array('H')
        for yy in range(16):
            tile.extend(after[(y+yy)*W+x:(y+yy)*W+x+16])
        b = tile.tobytes()
        if b not in lookup:
            if len(pool) >= 65536:
                raise ValueError('Native terrain pool exhausted')
            lookup[b] = len(pool)
            pool.append(b)
        struct.pack_into('<H',md,i*2,lookup[b])
    a.output.mkdir(parents=True)
    shutil.copytree(a.base/'patch',a.output/'patch')
    (a.output/'patch/u7map').write_bytes(md)
    (a.output/'patch/u7chunks').write_bytes(b''.join(pool))
    hashes = {n:sha((a.output/'patch'/n).read_bytes()) for n in manifest['output_sha256']}
    assert sorted(n for n,h in hashes.items() if h!=manifest['output_sha256'][n]) == ['u7chunks','u7map']
    assert {i for i,(u,v) in enumerate(zip(before,after)) if u!=v} == {q['xyz'][1]*W+q['xyz'][0] for q in edits}
    manifest.update(stage='WP7_DOCK_CLIFF_ENDCAP_REVIEW_NOT_INSTALLED',
                    installable_for_compatibility_testing=False, output_sha256=hashes)
    (a.output/'candidate-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    (a.output/'private-endcap-edits.json').write_text(json.dumps(edits,indent=2)+'\n')
    (a.output/'.incomplete').write_text('Review only. Owner installation hold applies.\n')
    print(json.dumps({'exact_anchor_edits':len(edits), 'appended_templates':len(pool)-len(chunks)//512,
                      'other_payloads_unchanged':len(hashes)-2, 'installed':False}))


if __name__ == '__main__':
    main()
