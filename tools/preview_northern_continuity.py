"""Prepare a private, NONINSTALLABLE native northern-water review fixture.

Uses existing custom-terrain packing; never writes an installation or save.
Icebergs are complete original terrain assemblies, including solid underlays.
"""
import argparse
from array import array
from collections import deque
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
    for n in ('base', 'static', 'groups', 'world-records', 'owners', 'seam-ledger', 'output'):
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
    for s in (2, 3, 6, 8, 65):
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
    # Final native-render qualification must also audit ice-floe seams after
    # donor joins and preserved floor masks. Full donor chunks alone do not
    # certify visible texture components: use audit_ice_floe_seams.ps1 and
    # repair_ice_floe_seams.py, repeating native export until zero matches.
    # Copy actual original arrangements and encoded words. Frame numbering is
    # not a spatial atlas and must not be treated as one.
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
        if not pos or r['source']=='TERRAIN' or r.get('parent_id') or pos[1]>1100: continue
        if owners.get(r['root_id']) != 0: continue
        x,y,_=pos
        for by in range(max(0,(y-32)//16),min(82,(y+32)//16)+1):
            for bx in range(max(0,(x-32)//16),min(191,(x+32)//16)+1): forbidden.add((bx,by))
    # Normalize complete ocean water patterns on BOTH sides of the previous
    # rectangular allocation. Earlier per-frame seam restoration is not a
    # protected pattern: it produced the inherited isolated dark markings.
    H=1400
    seam={r[1]*W+r[0] for r in json.loads(a.seam_ledger.read_text())
          if r[4]=='native_water_seam' and r[1]<H and before[r[1]*W+r[0]]==r[3]}
    allowed=bytearray(W*H)
    for i,v in enumerate(before[:W*H]):
        sh=v&1023;frame=(v>>10)&31
        allowed[i]=sh in (3,6) or (sh==8 and (frame<=8 or frame==14)) or i in seam
    # Only ocean-connected water is eligible. Inland pools/caves are not
    # inferred to be sea merely because they happen to use a water tile.
    ocean=bytearray(W*H);queue=deque()
    for i in list(range(W))+[y*W+x for y in range(H)for x in (0,W-1)]:
        if allowed[i] and not ocean[i]: ocean[i]=1;queue.append(i)
    while queue:
        i=queue.popleft();x=i%W
        for j in (i-W if i>=W else -1,i+W if i+W<W*H else -1,
                  i-1 if x else -1,i+1 if x<W-1 else -1):
            if j>=0 and allowed[j] and not ocean[j]: ocean[j]=1;queue.append(j)
    # The cold-water edge follows retained northern snow/ice coasts as well as
    # latitude. This removes the old rectangular water border without shifting
    # any natural shoreline or existing iceberg assembly.
    # Integer chamfer distance (3 orthogonal /4 diagonal) gives a rounded
    # coast-following field. Four-way distances would leave diamond halos.
    distance=array('H',[765])*(W*H);buckets=[deque()for _ in range(409)]
    for i,v in enumerate(before[:W*1200]):
        if v&1023 not in (31,73,234): continue
        x=i%W
        for j in (i-W if i>=W else -1,i+W if i+W<W*H else -1,
                  i-1 if x else -1,i+1 if x<W-1 else -1):
            if j>=0 and ocean[j] and distance[j]>3: distance[j]=3;buckets[3].append(j)
    for d,bucket in enumerate(buckets):
        while bucket:
            i=bucket.popleft()
            if distance[i]!=d: continue
            x,y=i%W,i//W
            for dx,dy,cost in ((-1,0,3),(1,0,3),(0,-1,3),(0,1,3),(-1,-1,4),(1,-1,4),(-1,1,4),(1,1,4)):
                nx,ny=x+dx,y+dy;nd=d+cost
                if 0<=nx<W and 0<=ny<H and nd<409:
                    j=ny*W+nx
                    if ocean[j] and distance[j]>nd: distance[j]=nd;buckets[nd].append(j)
    def eligible(x, y):
        return 0<=x<W and 0<=y<H and not (922 <= x <= 1017 and 584 <= y <= 680) and ocean[y*W+x]
    water_changes = 0
    for y in range(H):
        for x in range(W):
            if not eligible(x, y): continue
            front = 716+57*math.sin(x/181)+29*math.sin(x/67)
            jitter=12*math.sin(x/53+y/71)+9*math.sin(x/109-y/47)
            t=min((y-front+64)/160,(distance[y*W+x]/3-24+jitter)/112)
            if t<=0:
                donor=water_donors[((x//16)*73+(y//16)*151)%len(water_donors)]
                word=donor[(y%16)*16+x%16]
            elif t<1:
                # Fade through original blue-water ripples of increasing warm
                # background coverage, rather than an abrupt dark/bright edge.
                target=0.13+0.87*t
                nearest=sorted(transition,key=lambda q:abs(q[0]-target))[:3]
                word=nearest[((x*73)^(y*151))%len(nearest)][1]
            else:
                # Remove isolated inherited fragments outside the icy sea too.
                # Genuine ocean ripple/shore donor sites outside this field
                # retain their previous treatment unless they are the traced
                # partial seam fragments themselves.
                if y>=900 and y*W+x not in seam: continue
                word=8200
            result[y*W+x] = word
            water_changes += word != before[y*W+x]
    # Deterministic irregular placements, not rows or a new enclosing wall.
    # A donor rectangle is a search envelope, not ownership of every floor in it.
    # Native floor12/frame0 is a palette-cycling placeholder: copying its exposed
    # neighbours produced the owner-reported flashing squares. Keep floor cells
    # only beneath the complete selected assembly's actual graphic bounds.
    water_before_ice = result.tobytes()
    ice_offset,ice_size=struct.unpack_from('<II',shapes,128+234*8)
    ice=shapes[ice_offset:ice_offset+ice_size]
    donors = []
    for g in json.loads(a.groups.read_text()):
        xs = [r['world_xyz'][0] for r in g]; ys = [r['world_xyz'][1] for r in g]
        x0, y0, x1, y1 = min(xs)-5, min(ys)-5, max(xs)+3, max(ys)+3
        if x0 < 0 or y0 < 0 or x1-x0 > 28 or y1-y0 > 28: continue
        cells = [original[y*W+x] for y in range(y0,y1+1) for x in range(x0,x1+1)]
        if set(v&1023 for v in cells) <= {3,6,8,11,12,234} and sum(v&1023 == 234 for v in cells) == len(g):
            donors.append((g,x0,y0,x1,y1,cells))
    assert donors
    rng = random.Random(20261208)
    placements = []
    for attempt in range(2500):
        if len(placements)>=85: break
        x, y = rng.randrange(48,3024), rng.randrange(32,800)
        if result[y*W+x]&1023 not in (3,6): continue
        if rng.random() > (1-y/1200)*0.8: continue
        if any((x-q['x'])**2+(y-q['y'])**2 < 90**2 for q in placements): continue
        g,x0,y0,x1,y1,cells = donors[rng.randrange(len(donors))]
        w,h = x1-x0+1,y1-y0+1
        assembly_floor=set()
        for r in g:
            ax,ay,_=r['world_xyz'];fo=struct.unpack_from('<I',ice,4+r['frame']*4)[0]
            right,left,above,below=struct.unpack_from('<4h',ice,fo)
            assembly_floor.update((xx-x0,yy-y0)
                for yy in range((ay*8+7-above)//8,(ay*8+7+below)//8+1)
                for xx in range((ax*8+7-left)//8,(ax*8+7+right)//8+1))
        # Terrain resources retain five frame bits. Generic object reflection
        # is not a supported terrain rotation: the first native prototype
        # demonstrated its loss at load. Vary complete authored orientations.
        # >=24 clear tiles on every side, measured against baseline, and a
        # protected broad east-west passage at Y256 and north-south at X1536.
        if abs(x-(1536+48*math.sin(y/120)))<42 or abs(y-(256+30*math.sin(x/270)))<30: continue
        if any((xx//16,yy//16)in forbidden for yy in range(y-24,y+h+24,8)for xx in range(x-24,x+w+24,8)): continue
        if not all(eligible(xx,yy) for yy in range(y-24,y+h+24) for xx in range(x-24,x+w+24)): continue
        for dy in range(h):
            for dx in range(w):
                v=cells[dy*w+dx]
                # Surrounding donor water is matched to the new cold sea.
                if v&1023 == 234 or (v&1023 in (11,12) and (dx,dy) in assembly_floor):
                    result[(y+dy)*W+x+dx]=v
        anchors=[[x+r['world_xyz'][0]-x0,y+r['world_xyz'][1]-y0,r['frame']] for r in g]
        placements.append({'x':x,'y':y,'width':w,'height':h,
            'source_bounds':[x0,y0,x1,y1], 'pieces':len(g),
            'anchors':anchors})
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
        'revision':'OWNER_WATER_MARKINGS_RECTANGLE_AND_ICE_SCATTER_REVIEW',
        'orientation_method':'Complete original authored assemblies; no unsupported terrain reflection',
        'old_partial_seam_sites_normalized':sum(result[i]!=before[i]for i in seam),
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
    (a.output/'private-water-before-ice.bin').write_bytes(water_before_ice)
    (a.output/'proposal-receipt.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report))

if __name__ == '__main__': main()
