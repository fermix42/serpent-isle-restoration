"""Build a private exact-cell terrain correction from a reviewed black-gap ledger.

No engine, object, script or installation writes. Original shared templates remain
immutable. The full-map native-render audit and ledger review precede this step.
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
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('base', 'cells', 'output'):
        p.add_argument('--'+name, type=Path, required=True)
    for name in ('baseline-manifest-sha256', 'cells-sha256'):
        p.add_argument('--'+name, required=True)
    a = p.parse_args()
    if a.output.exists() or not a.output.resolve().is_relative_to(Path(__file__).resolve().parents[3]/'test-output'):
        raise ValueError('Fresh private workspace test-output destination required')
    raw = (a.base/'candidate-manifest.json').read_bytes()
    if sha(raw) != a.baseline_manifest_sha256 or sha(a.cells.read_bytes()) != a.cells_sha256:
        raise ValueError('Reviewed baseline/ledger hash mismatch')
    manifest = json.loads(raw)
    for name, digest in manifest['output_sha256'].items():
        if sha((a.base/'patch'/name).read_bytes()) != digest:
            raise ValueError('Changed baseline payload: '+name)
    md = (a.base/'patch/u7map').read_bytes()
    chunks = (a.base/'patch/u7chunks').read_bytes()
    before = grid(md, chunks)
    after = array('H', before)
    ledger = json.loads(a.cells.read_text())
    seen = set()
    for cell in ledger:
        x,y,old,new = (cell[k] for k in ('x','y','before','after'))
        if not(0<=x<W and 0<=y<W) or y*W+x in seen:
            raise ValueError('Invalid/duplicate exact tile')
        if before[y*W+x] != old or old not in (48+4*1024,48+5*1024) or new&1023 not in (2,3,6,8,65):
            raise ValueError('Expected void/black floor48/frame4/5 and native water replacement')
        seen.add(y*W+x);after[y*W+x]=new
    if not seen:
        raise ValueError('Empty correction')
    pool=[chunks[i:i+512]for i in range(0,len(chunks),512)]
    indices={b:i for i,b in enumerate(pool)};out=bytearray(md)
    for i in range(36864):
        sc,ci=divmod(i,256);x=sc%12*256+ci%16*16;y=sc//12*256+ci//16*16
        tile=array('H')
        for dy in range(16):tile.extend(after[(y+dy)*W+x:(y+dy)*W+x+16])
        b=tile.tobytes()
        if b not in indices:
            if len(pool)>=65536:raise ValueError('Native terrain pool exhausted')
            indices[b]=len(pool);pool.append(b)
        struct.pack_into('<H',out,i*2,indices[b])
    a.output.mkdir();shutil.copytree(a.base/'patch',a.output/'patch')
    (a.output/'patch/u7map').write_bytes(out)
    (a.output/'patch/u7chunks').write_bytes(b''.join(pool))
    hashes={name:sha((a.output/'patch'/name).read_bytes())for name in manifest['output_sha256']}
    assert sorted(n for n,h in hashes.items()if manifest['output_sha256'][n]!=h)==['u7chunks','u7map']
    assert {i for i,(x,y)in enumerate(zip(before,after))if x!=y}==seen
    report={'classification':'BLACK_OCEAN_GAP_CORRECTION_PREVIEW_NOT_INSTALLED',
            'baseline_manifest_sha256':a.baseline_manifest_sha256,'cells_sha256':a.cells_sha256,
            'exact_cells':len(seen),'shared_terrain_prefix_unchanged':True,
            'appended_templates':len(pool)-len(chunks)//512,
            'other_payloads_unchanged':len(hashes)-2,'WP7':'OPEN','WP8':'HELD',
            'production_engine_changes':False}
    manifest.update(stage=report['classification'],installable_for_compatibility_testing=False,output_sha256=hashes)
    (a.output/'candidate-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    (a.output/'correction-receipt.json').write_text(json.dumps(report,indent=2)+'\n')
    (a.output/'.incomplete').write_text('Native visual/runtime validation required. Do not install.\n')
    print(json.dumps(report))


if __name__=='__main__':
    main()
