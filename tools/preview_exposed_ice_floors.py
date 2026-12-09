"""Prepare, never install, an exact-tile exposed iceberg-floor cleanup preview.

Inputs and native output stay private. Shared terrain templates are immutable.
Retained ice artwork, objects, story locality and large land components are guards.
The old barrier margin is a search area, not an automatically cleared selection.
"""
import argparse
from array import array
from collections import Counter, deque
import hashlib
import json
from pathlib import Path
import shutil
import struct

from refine_native_coastline import grid, W


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ('base', 'static', 'removed', 'placements', 'rotated', 'water', 'records', 'owners', 'output'):
        p.add_argument('--'+key, type=Path, required=True)
    a = p.parse_args()
    if a.output.exists() or not a.output.resolve().is_relative_to(Path(__file__).resolve().parents[3]/'test-output'):
        raise ValueError('Fresh private workspace output required')
    manifest = json.loads((a.base/'candidate-manifest.json').read_text())
    for name, digest in manifest['output_sha256'].items():
        if sha((a.base/'patch'/name).read_bytes()) != digest:
            raise ValueError('Baseline mismatch: '+name)
    md = (a.base/'patch/u7map').read_bytes()
    chunks = (a.base/'patch/u7chunks').read_bytes()
    before = grid(md, chunks)
    after = array('H', before)
    water = array('H'); water.frombytes(a.water.read_bytes())
    if len(water) != W*W:
        raise ValueError('Wrong water field')
    original_vga = (a.static/'shapes.vga').read_bytes()
    patch_vga = (a.base/'patch/shapes.vga').read_bytes()
    def resource(shape, patched=False):
        source = patch_vga if patched else original_vga
        off, n = struct.unpack_from('<II', source, 128+8*shape)
        return source[off:off+n]
    def is_rle(shape):
        b = resource(shape)
        return len(b) >= 8 and struct.unpack_from('<I', b)[0] == len(b)
    def bounds(x, y, frame, patched=False):
        b = resource(234, patched)
        off = struct.unpack_from('<I', b, 4+4*frame)[0]
        right, left, above, below = struct.unpack_from('<4h', b, off)
        return ((x*8+7-left)//8, (y*8+7-above)//8,
                (x*8+7+right)//8, (y*8+7+below)//8)
    corridor = set()
    removed = json.loads(a.removed.read_text())
    for r in removed:
        x, y, _ = r['world_xyz']
        x0, y0, x1, y1 = bounds(x, y, r['frame'])
        for yy in range(max(0, y0-8), min(W, y1+9)):
            for xx in range(max(0, x0-8), min(W, x1+9)):
                corridor.add(yy*W+xx)
    # Preserve the full bounding tiles of every surviving native iceberg.
    covered = set()
    for i, word in enumerate(before):
        if word & 1023 != 234:
            continue
        x0, y0, x1, y1 = bounds(i%W, i//W, (word>>10)&31, True)
        covered.update(yy*W+xx for yy in range(y0, y1+1) for xx in range(x0, x1+1))
    # Whole rings require interior flat artwork even where every individual
    # sprite is transparent. Sprite bounds alone are not assembly protection.
    from iceberg_assemblies import assemblies
    for group in assemblies({(i%W,i//W) for i,v in enumerate(before) if v&1023 == 234}):
        covered.update(y*W+x for x,y in group['core'])
    placements = json.loads(a.placements.read_text())
    for q in json.loads(a.rotated.read_text()):
        covered.update(yy*W+xx for yy in range(q['y'], q['y']+q['height'])
                       for xx in range(q['x'], q['x']+q['width']))
    donor_area = set()
    for q in placements:
        donor_area.update(yy*W+xx for yy in range(q['y'], q['y']+q['height'])
                          for xx in range(q['x'], q['x']+q['width']))
    # The old corridor includes mixed snow/land floor tiles, not just shapes11/12.
    # Whole floor components connected to a substantial landmass are ambiguous.
    tfa = (a.static/'tfa.dat').read_bytes()
    land_shapes = {s for s in range(1024) if not is_rle(s) and not(tfa[s*3]&16)}
    candidates = {i for i in corridor|donor_area if before[i]&1023 in land_shapes and i not in covered}
    owners = json.loads(a.owners.read_text())
    protected = set()
    records = json.loads(a.records.read_text())['records']
    for r in records:
        if r.get('parent_id') is not None or not r.get('world_xyz') or owners.get(r['id']) != 0:
            continue
        if r['source'] == 'TERRAIN':
            continue
        x, y, _ = r['world_xyz']
        w, h = r.get('barge_dimensions_xy', r['dimensions_xy'])
        protected.update(yy*W+xx for yy in range(max(0, y-h-1), min(W, y+3))
                         for xx in range(max(0, x-w-1), min(W, x+3)))
    protected.update(y*W+x for y in range(584,681) for x in range(922,1018))
    visited = bytearray(W*W); changes = {}; ambiguous = []
    for seed in sorted(candidates):
        if visited[seed]:
            continue
        queue = deque([seed]); chosen = {seed}; visited[seed]=1
        count=0; touches_protected=False
        while queue:
            i = queue.popleft(); x, y = i%W, i//W
            count+=1; touches_protected |= i in protected
            if i in candidates:chosen.add(i)
            for j in (i-1 if x else i, i+1 if x<W-1 else i, i-W if y else i, i+W if y<W-1 else i):
                if not visited[j] and before[j]&1023 in land_shapes and j not in covered:
                    visited[j]=1;queue.append(j)
        if count>1024 or touches_protected:
            ambiguous.append({'seed':[seed%W,seed//W], 'search_cells':len(chosen),
                              'reason':'large land component or other object/story footprint'})
            continue
        # Explicit exact cells only; component exploration never expands the edit.
        for i in chosen:
            replacement = water[i]
            if replacement&1023 not in (2,3,6,8,65):
                # Water field predates new bergs but retains old floor remnants.
                # Select nearby existing water of the same local continuity field.
                found = None
                for radius in range(1,33):
                    for dy in range(-radius,radius+1):
                        for dx in (-radius,radius):
                            xx, yy = i%W+dx, i//W+dy
                            if 0<=xx<W and 0<=yy<W and water[yy*W+xx]&1023 in (3,6,8):
                                found=water[yy*W+xx];break
                        if found is not None:break
                    if found is not None:break
                if found is None:raise ValueError('No local water donor')
                replacement=found
            after[i]=replacement;changes[i]=[before[i],replacement]
    pool=[chunks[i:i+512]for i in range(0,len(chunks),512)]
    indices={b:i for i,b in enumerate(pool)};out=bytearray(md)
    for i in range(36864):
        sc,ci=divmod(i,256);x=sc%12*256+ci%16*16;y=sc//12*256+ci//16*16
        tile=array('H')
        for dy in range(16):tile.extend(after[(y+dy)*W+x:(y+dy)*W+x+16])
        b=tile.tobytes()
        if b not in indices:indices[b]=len(pool);pool.append(b)
        struct.pack_into('<H',out,i*2,indices[b])
    a.output.mkdir();shutil.copytree(a.base/'patch',a.output/'patch')
    (a.output/'patch/u7map').write_bytes(out)
    (a.output/'patch/u7chunks').write_bytes(b''.join(pool))
    hashes={n:sha((a.output/'patch'/n).read_bytes())for n in manifest['output_sha256']}
    assert sorted(n for n in hashes if hashes[n]!=manifest['output_sha256'][n])==['u7chunks','u7map']
    assert all(after[i]==before[i]for i in covered|protected)
    report={'classification':'EXPOSED_ICE_FLOOR_CORRECTION_PREVIEW_NOT_INSTALLED',
            'changed_tiles':len(changes),'old_barrier_tiles':sum(i in corridor for i in changes),
            'new_donor_tiles':sum(i in donor_area for i in changes),
            'removed_floor_shapes':dict(Counter(v[0]&1023 for v in changes.values())),
            'appended_templates':len(pool)-len(chunks)//512,
            'retained_artwork_and_protected_cells_unchanged':True,
            'other_payloads_unchanged':len(hashes)-2,'ambiguous_components':ambiguous,
            'WP7':'OPEN','WP8':'HELD','production_engine_changes':False}
    manifest.update(stage=report['classification'],installable_for_compatibility_testing=False,output_sha256=hashes)
    (a.output/'candidate-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    (a.output/'private-tile-changes.json').write_text(json.dumps({str(i):v for i,v in changes.items()}))
    (a.output/'proposal-receipt.json').write_text(json.dumps(report,indent=2)+'\n')
    (a.output/'.incomplete').write_text('Review-only floor cleanup preview. Do not install.\n')
    print(json.dumps(report))


if __name__=='__main__':
    main()
