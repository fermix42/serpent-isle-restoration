"""Prepare a private, NONINSTALLABLE native northern-water review fixture.

Uses existing custom-terrain packing; never writes an installation or save.
Icebergs are complete original terrain assemblies, including solid underlays.
"""
import argparse
from array import array
import hashlib
import json
import math
from pathlib import Path
import random
import shutil
import struct
from refine_native_coastline import grid

W = 3072
def sha(b): return hashlib.sha256(b).hexdigest()

def main():
    p = argparse.ArgumentParser(description=__doc__)
    for n in ('base', 'static', 'groups', 'world-records', 'owners', 'output'):
        p.add_argument('--'+n, type=Path, required=True)
    a = p.parse_args()
    root = Path(__file__).resolve().parents[3]
    if a.output.exists() or not a.output.resolve().is_relative_to(root/'test-output'):
        raise ValueError('Fresh private test-output destination required')
    manifest = json.loads((a.base/'candidate-manifest.json').read_text())
    if sha((a.base/'candidate-manifest.json').read_bytes()) != '2adc4775898a7daaf42804b03639839c23b768524b5935ace114fb48faf1a127':
        raise ValueError('Expected currently installed raft-opening baseline')
    for n, h in manifest['output_sha256'].items():
        assert sha((a.base/'patch'/n).read_bytes()) == h, n
    chunks = (a.base/'patch/u7chunks').read_bytes()
    mapdata = (a.base/'patch/u7map').read_bytes()
    before = grid(mapdata, chunks)
    original = grid((a.static/'u7map').read_bytes(), (a.static/'u7chunks').read_bytes())
    result = array('H', before)
    tfa = (a.static/'tfa.dat').read_bytes()
    for s in (2, 6, 8, 65):
        assert tfa[s*3:s*3+3] == tfa[24:27]
    shapes=(a.static/'shapes.vga').read_bytes()
    transition=[]
    for s in (2,65):
        off,size=struct.unpack_from('<II',shapes,128+s*8)
        flat=shapes[off:off+size]
        assert struct.unpack_from('<I',flat)[0]!=len(flat)
        for frame in range(min(32,size//64)):
            pixels=flat[frame*64:frame*64+64]
            n80=pixels.count(80);n81=pixels.count(81)
            if n80+n81>=36: transition.append((n80/(n80+n81),s+1024*frame))
    transition.extend([(0,14344),(1,8200)])
    # Copy the actual original arrangement, including reflection bits. Frame
    # numbering is not a spatial atlas and must not be treated as one.
    water_donors=[]
    for yy in range(32,800,16):
        for xx in range(256,1200,16):
            cells=[original[y*W+x]for y in range(yy,yy+16)for x in range(xx,xx+16)]
            if set(v&1023 for v in cells)<={3,6,8} and sum(v&1023 in (3,6)for v in cells)>180:
                water_donors.append(cells)
    assert water_donors
    # This proposal must not place ice over a retained Map00 object or trigger.
    owners=json.loads(a.owners.read_text())
    forbidden=set()
    for r in json.loads(a.world_records.read_text())['records']:
        pos=r.get('world_xyz')
        if not pos or r['source']=='TERRAIN' or r.get('parent_id') or pos[1]>600: continue
        if owners.get(r['root_id']) != 0: continue
        x,y,_=pos
        for by in range(max(0,(y-32)//16),min(34,(y+32)//16)+1):
            for bx in range(max(0,(x-32)//16),min(191,(x+32)//16)+1): forbidden.add((bx,by))
    # Preserve natural shores, all original ice, and the complete story locality.
    # Only plain open-water flats and earlier water-texture fringe are eligible.
    def eligible(x, y):
        return not (922 <= x <= 1017 and 584 <= y <= 680) and before[y*W+x] in (8200, 14344)
    water_changes = 0
    for y in range(900):
        for x in range(W):
            if not eligible(x, y): continue
            front = 716+57*math.sin(x/181)+29*math.sin(x/67)
            if y < front-64:
                donor=water_donors[((x//16)*73+(y//16)*151)%len(water_donors)]
                word=donor[(y%16)*16+x%16]
            elif y < front+96:
                t=(y-front+64)/160
                # Fade through original blue-water ripples of increasing warm
                # background coverage, rather than an abrupt dark/bright edge.
                target=0.13+0.87*t
                nearest=sorted(transition,key=lambda q:abs(q[0]-target))[:3]
                word=nearest[((x*73)^(y*151))%len(nearest)][1]
            else: continue
            result[y*W+x] = word
            water_changes += word != before[y*W+x]
    # Deterministic irregular placements, not rows or a new enclosing wall.
    # Native donor rectangles include the complete 234 assembly and 11/12 base.
    donors = []
    for g in json.loads(a.groups.read_text()):
        xs = [r['world_xyz'][0] for r in g]; ys = [r['world_xyz'][1] for r in g]
        x0, y0, x1, y1 = min(xs)-5, min(ys)-5, max(xs)+3, max(ys)+3
        if x0 < 0 or y0 < 0 or x1-x0 > 24 or y1-y0 > 24: continue
        cells = [original[y*W+x] for y in range(y0,y1+1) for x in range(x0,x1+1)]
        if set(v&1023 for v in cells) <= {3,6,8,11,12,234} and sum(v&1023 == 234 for v in cells) == len(g):
            donors.append((g,x0,y0,x1,y1,cells))
    assert donors
    rng = random.Random(20261208)
    placements = []
    for attempt in range(320):
        x, y = rng.randrange(48,3024), rng.randrange(32,528)
        if rng.random() > (1-y/640)*0.75: continue
        if any((x-q['x'])**2+(y-q['y'])**2 < 72**2 for q in placements): continue
        g,x0,y0,x1,y1,cells = donors[rng.randrange(len(donors))]
        w,h = x1-x0+1,y1-y0+1
        # >=24 clear tiles on every side, measured against baseline, and a
        # protected broad east-west passage at Y256 and north-south at X1536.
        if abs(x-1536)<48 or abs(y-256)<40: continue
        if any((xx//16,yy//16)in forbidden for yy in range(y-24,y+h+24,8)for xx in range(x-24,x+w+24,8)): continue
        if not all(eligible(xx,yy) for yy in range(y-24,y+h+24) for xx in range(x-24,x+w+24)): continue
        for dy in range(h):
            for dx in range(w):
                v=cells[dy*w+dx]
                # Surrounding donor water is matched to the new cold sea.
                if v&1023 in (11,12,234): result[(y+dy)*W+x+dx]=v
        placements.append({'x':x,'y':y,'width':w,'height':h,
            'source_bounds':[x0,y0,x1,y1], 'pieces':len(g),
            'anchors':[[x+r['world_xyz'][0]-x0,y+r['world_xyz'][1]-y0,r['frame']] for r in g]})
    pool=[chunks[i:i+512]for i in range(0,len(chunks),512)]
    indices={}
    for i,c in enumerate(pool): indices.setdefault(c,i)
    out=bytearray(mapdata)
    for i in range(36864):
        sc,ci=divmod(i,256);x=sc%12*256+ci%16*16;y=sc//12*256+ci//16*16
        tile=array('H')
        for dy in range(16): tile.extend(result[(y+dy)*W+x:(y+dy)*W+x+16])
        b=tile.tobytes()
        if b not in indices: indices[b]=len(pool);pool.append(b)
        struct.pack_into('<H',out,i*2,indices[b])
    assert len(pool)<65536
    a.output.mkdir(parents=True)
    shutil.copytree(a.base/'patch',a.output/'patch')
    (a.output/'patch/u7map').write_bytes(out)
    (a.output/'patch/u7chunks').write_bytes(b''.join(pool))
    hashes={n:sha((a.output/'patch'/n).read_bytes())for n in manifest['output_sha256']}
    assert sorted(n for n in hashes if hashes[n]!=manifest['output_sha256'][n])==['u7chunks','u7map']
    assert all(result[i]==v for i,v in enumerate(before) if v&1023==234)
    assert all(result[y*W+x]==before[y*W+x] for y in range(584,681)for x in range(922,1018))
    report={'classification':'PROPOSAL_ONLY_NOT_INSTALLED','water_cells':water_changes,
        'new_blocking_iceberg_groups':len(placements),'new_234_pieces':sum(q['pieces']for q in placements),
        'new_ice_max_y_exclusive':max(q['y']+q['height']for q in placements),
        'existing_ice_and_story_locality_unchanged':True,'all_other_291_resources_unchanged':True,
        'base_template_prefix_unchanged':True,'appended_templates':len(pool)-len(chunks)//512,
        'physical_navigation_qualification':'NOT_TESTED; native render and source/terrain validation only',
        'WP7':'OPEN','WP8':'HELD','production_engine_modified':False}
    manifest.update(stage='WP7_NORTHERN_CONTINUITY_PROPOSAL_RENDER_ONLY',installable_for_compatibility_testing=False,output_sha256=hashes)
    (a.output/'candidate-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    (a.output/'.incomplete').write_text('PROPOSAL ONLY - DO NOT INSTALL\n')
    (a.output/'private-placements.json').write_text(json.dumps(placements,indent=2)+'\n')
    (a.output/'proposal-receipt.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report))

if __name__ == '__main__': main()
