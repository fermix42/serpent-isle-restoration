"""Prepare a continuous native-water preview without rectangular donor patches.

Preserve land, cold water, gameplay resources and existing shared templates.
Only original warm-water flats are selected; no engine or artwork changes.
"""
import argparse
from array import array
from collections import Counter, deque
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path
import shutil
import struct
from refine_native_coastline import grid, W
from read_world_records import WorldRecords
from owner_surface_protection import NATURAL


def sha(data):
    return hashlib.sha256(data).hexdigest()


def water_distance(allowed, seeds, limit):
    """Eight-neighbor 3/4 chamfer distance, constrained to native water."""
    n = len(allowed)
    distance = array('H', [65535]) * n
    buckets = [deque() for _ in range(limit + 1)]
    for i in seeds:
        if allowed[i] and distance[i] != 0:
            distance[i] = 0
            buckets[0].append(i)
    for value, bucket in enumerate(buckets):
        while bucket:
            i = bucket.popleft()
            if distance[i] != value:
                continue
            x, y = i % W, i // W
            for dx, dy, cost in ((-1,0,3),(1,0,3),(0,-1,3),(0,1,3),
                                 (-1,-1,4),(1,-1,4),(-1,1,4),(1,1,4)):
                nx, ny, new = x + dx, y + dy, value + cost
                if 0 <= nx < W and 0 <= ny < W and new <= limit:
                    j = ny * W + nx
                    if allowed[j] and new < distance[j]:
                        distance[j] = new
                        buckets[new].append(j)
    return distance


def smooth(value):
    value = min(1., max(0., value))
    return value * value * (3 - 2 * value)


def moonshade_join_weight(x, y):
    """Local water-art join, with a rounded feather and an unchanged harbor."""
    radius = math.hypot((x-2450)/620, (y-2330)/570)
    if radius >= 1:
        return 0.
    east = smooth((x-2440)/64) * smooth((y-1940)/64)
    south = smooth((y-2360)/64) * smooth((x-1960)/64)
    return (1-smooth((radius-.82)/.18)) * max(east, south)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('base', 'static', 'ocean-mask', 'cold-reference', 'pre-cold-base', 'output'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--moonshade-join', action='store_true', help='Preview the local south/southeast Moonshade offshore join only; preserve the established preview elsewhere')
    a = parser.parse_args()
    out = a.output.resolve()
    if out.exists() or not out.is_relative_to(Path(__file__).resolve().parents[3] / 'test-output'):
        raise ValueError('Fresh private workspace output required')
    raw = (a.base / 'candidate-manifest.json').read_bytes()
    assert sha(raw) == '6d18d4719bac35db27cd271146a090011ed515b6afb0febbf2664b157f886a2b'
    manifest = json.loads(raw)
    for name, digest in manifest['temperate_water']['source_sha256'].items():
        assert sha((a.static/name).read_bytes()) == digest, name
    for name, digest in manifest['output_sha256'].items():
        assert sha((a.base / 'patch' / name).read_bytes()) == digest, name
    mask = a.ocean_mask.read_bytes()
    assert len(mask) == W*W and sha(mask) == '14e6666aab735cd815810eb58eb1c6fcae1b76e53e2a2e4c56b2a12af012d7fd'
    md = (a.base / 'patch/u7map').read_bytes()
    chunks = (a.base / 'patch/u7chunks').read_bytes()
    before = grid(md, chunks)
    original = grid((a.static / 'u7map').read_bytes(), (a.static / 'u7chunks').read_bytes())
    tfa = (a.static / 'tfa.dat').read_bytes()
    graphics = (a.static / 'shapes.vga').read_bytes()
    palettes = (a.static / 'palettes.flx').read_bytes()
    offset, size = struct.unpack_from('<II', palettes, 128)
    palette = palettes[offset:offset+size]
    water = {sh for sh in range(1024) if tfa[sh*3:sh*3+3] == tfa[24:27]}
    index = WorldRecords(a.static)
    decorative_water = {sh for sh, name in enumerate(index.names[:1024]) if name in ('waves', 'surf')}
    # Water artwork is not a landmass, even when original collision flags block it.
    allowed = bytearray(v & 1023 in water or v & 1023 in decorative_water for v in before)
    flat_shapes = set()
    for sh in range(1024):
        offset, size = struct.unpack_from('<II', graphics, 128+8*sh)
        if size >= 64 and struct.unpack_from('<I', graphics, offset)[0] != size:
            flat_shapes.add(sh)
    natural_flats = {sh for sh in flat_shapes if index.names[sh] in NATURAL and sh not in water}
    mountains = {sh for sh, name in enumerate(index.names[:1024]) if name in ('mountain', 'snow mountain') and tfa[sh*3]&8 and tfa[sh*3]>>5 > 0}
    land = bytearray(v & 1023 in natural_flats for v in before)
    for i, value in enumerate(before):
        sh = value & 1023
        if sh in mountains:
            x, y = i%W, i//W
            xt, yt = 1+(tfa[sh*3+2]&7), 1+((tfa[sh*3+2]>>3)&7)
            for yy in range(max(0,y-yt+1),y+1):
                for xx in range(max(0,x-xt+1),x+1):
                    land[yy*W+xx] = 1
    # Cosmetic water continuity is confined to the ocean, not nearby inland pools.
    for i, is_land in enumerate(land):
        if is_land:
            allowed[i] = 0
    ocean = bytearray(W*W)
    queue = deque()
    boundary = list(range(W)) + list(range((W-1)*W, W*W))
    boundary += [y*W+x for y in range(W) for x in (0,W-1)]
    for i in boundary:
        if allowed[i] and not ocean[i]:
            ocean[i] = 1
            queue.append(i)
    while queue:
        i = queue.popleft()
        x = i%W
        for j in (i-W if i>=W else i, i+W if i<W*(W-1) else i,
                  i-1 if x else i, i+1 if x<W-1 else i):
            if allowed[j] and not ocean[j]:
                ocean[j] = 1
                queue.append(j)
    pixels = {}
    for sh in (2,8,19,20,26,30,64,65):
        assert sh in water
        offset, size = struct.unpack_from('<II', graphics, 128+8*sh)
        flat = graphics[offset:offset+size]
        assert struct.unpack_from('<I', flat)[0] != len(flat)
        for frame in range(min(32, size//64)):
            tile = flat[frame*64:frame*64+64]
            if set(tile) <= set(range(73,83)) | set(range(224,232)):
                pixels[sh+frame*1024] = tile
    pixels.pop(8+14*1024, None)  # Retain the northern dark-water flat exactly.
    assert pixels[8200] == bytes([80])*64
    # An authentic full-ripple arrangement, never a donor containing blue holes.
    original_chunks = (a.static / 'u7chunks').read_bytes()
    uses = Counter(struct.unpack('<36864H', (a.static / 'u7map').read_bytes()))
    full = []
    for pointer, count in uses.items():
        cells = struct.unpack_from('<256H', original_chunks, pointer*512)
        if set(v & 1023 for v in cells) <= {19,30}:
            full.append((count, pointer, cells))
    _, donor, atlas = max(full)
    assert all(v & 32767 in pixels for v in atlas)
    # Pixel-matched native transition art, rather than patchwise on/off texture.
    words = sorted(pixels)
    background = tuple(palette[240:243])
    features = [tuple(palette[p*3+c]-background[c] for p in pixels[word] for c in range(3)) for word in words]
    cross = [[0]*len(words) for _ in words]
    for i, a_feature in enumerate(features):
        for j in range(i+1):
            value = sum(a*b for a,b in zip(a_feature, features[j]))
            cross[i][j] = cross[j][i] = value
    norm = [cross[i][i] for i in range(len(words))]
    word_index = {word:i for i,word in enumerate(words)}

    @lru_cache(None)
    def blend(first, second, level):
        if level <= 0:
            return first
        if level >= 32:
            return second
        ai, bi = word_index[first], word_index[second]
        best = min(range(len(words)), key=lambda j: (32*norm[j]-2*((32-level)*cross[j][ai]+level*cross[j][bi]), words[j]))
        return words[best]

    reference_bytes = a.cold_reference.read_bytes()
    assert sha(reference_bytes) == '7aa582bebff0cd86ff6a2e03b3d5d35d08d94720aa61c21b3c61dedc00908ed9'
    cold_reference = array('H')
    cold_reference.frombytes(reference_bytes)
    assert sha((a.pre_cold_base/'candidate-manifest.json').read_bytes()) == '2adc4775898a7daaf42804b03639839c23b768524b5935ace114fb48faf1a127'
    pre_cold = grid((a.pre_cold_base/'patch/u7map').read_bytes(), (a.pre_cold_base/'patch/u7chunks').read_bytes())
    protected_blend = bytearray(i//W < 1400 and cold_reference[i] != pre_cold[i] and (cold_reference[i]&1023) in (2,3,6,65) and before[i] == cold_reference[i] for i in range(W*W))
    coast, cold, recovered = [], [], []
    n = W*W
    for i, value in enumerate(before):
        x, y, sh = i % W, i // W, value & 1023
        neighbors = (i-W if i>=W else i, i+W if i<n-W else i,
                     i-1 if x else i, i+1 if x<W-1 else i)
        if y >= 900 and land[i]:
            coast.extend(j for j in neighbors if allowed[j])
        if y < 1400 and (sh in (3,6,31,73,234) or sh == 12 and (value>>10)&31 >= 6):
            cold.extend(j for j in (i,)+neighbors if allowed[j])
        if allowed[i] and y >= 900 and (mask[i] or original[i]&32767 not in pixels):
            recovered.append(i)
    coast_distance = water_distance(allowed, coast, 420)
    cold_distance = water_distance(allowed, cold, 288)
    seam_distance = water_distance(allowed, recovered, 96)
    after = array('H', before)
    ledger = []
    context = 0
    for i, old in enumerate(before):
        x, y, native = i % W, i // W, old & 32767
        local_weight = moonshade_join_weight(x, y) if a.moonshade_join else 0.
        if not ocean[i] or y < 900 or protected_blend[i] or native not in pixels or cold_distance[i] <= 288 or (seam_distance[i] >= 96 and local_weight <= 0):
            continue
        # Continuous world-coordinate field; no 16-tile donor decision boundaries.
        d = coast_distance[i] / 3
        warp = 7*math.sin(x/47+y/61) + 5*math.sin(x/83-y/39) + 3*math.sin(x/19+y/31)
        strength = smooth((d-1)/9) * (1-smooth((d-(42+warp))/(45+warp/3)))
        wave = atlas[(y%16)*16+x%16] & 32767
        target = blend(8200, wave, round(32*strength))
        weight = max(1-smooth(seam_distance[i]/96), local_weight)
        new = blend(native, target, round(32*weight))
        if new != native:
            after[i] = new
            ledger.append([x,y,old,new])
            context += seam_distance[i] != 0
    assert ledger
    pool = [chunks[i:i+512] for i in range(0,len(chunks),512)]
    indices = {}
    for i, tile in enumerate(pool):
        indices.setdefault(tile,i)
    result = bytearray(md)
    for i in range(36864):
        sc, ci = divmod(i,256)
        x, y = sc%12*256+ci%16*16, sc//12*256+ci//16*16
        tile = array('H')
        for dy in range(16):
            tile.extend(after[(y+dy)*W+x:(y+dy)*W+x+16])
        data = tile.tobytes()
        if data not in indices:
            indices[data] = len(pool)
            pool.append(data)
        struct.pack_into('<H',result,i*2,indices[data])
    assert len(pool)<65536
    out.mkdir(parents=True)
    shutil.copytree(a.base/'patch',out/'patch')
    (out/'patch/u7map').write_bytes(result)
    (out/'patch/u7chunks').write_bytes(b''.join(pool))
    hashes = {name:sha((out/'patch'/name).read_bytes()) for name in manifest['output_sha256']}
    assert sorted(name for name,digest in hashes.items() if digest!=manifest['output_sha256'][name]) == ['u7chunks','u7map']
    report = {'status':'NATURAL_WATER_PREVIEW_NOT_INSTALLED','baseline_manifest_sha256':sha(raw),
              'method':'continuous coast-following strength and native pixel-matched transition flats; 32-tile water-only seam context',
              'changed_tiles':len(ledger),'warm_water_context_tiles':context,
              'appended_templates':len(pool)-len(chunks)//512,'full_ripple_source_template':donor,
              'coast_source':'retained native natural flats and mountain footprints; decorative waves/surf excluded from land seeds','native_transition_words':len(pixels),'new_artwork':False,'protected_original_northern_blend_tiles':sum(protected_blend),'minimum_y':min(c[1]for c in ledger),
              'cold_water_guard':'Y<900 unchanged; native cold/transition words protected; 96 water-path tile exclusion',
              'shared_terrain_prefix_unchanged':True,'other292_payloads_unchanged':True,
              'land_objects_scripts_ownership_unchanged':True,'disconnected_water_unchanged':True,'WP7':'OPEN','WP8':'HELD'}
    if a.moonshade_join:
        report['moonshade_join'] = {'status':'LOCAL_PREVIEW_NOT_INSTALLED','reference_preview_manifest_sha256':'3e87b435abe66a3f4691e23141fc930dc54dd05bd470de99941c30758cbac280','region_center':[2450,2330],'rounded_feather_radii':[620,570],'scope':'south/southeast open ocean; harbor gate retained; apply the existing continuous field beyond the old recovery/context boundary'}
    manifest.update(stage='WP7_CONTINUOUS_TEMPERATE_WATER_PREVIEW',installable_for_compatibility_testing=False,
                    output_sha256=hashes,temperate_water_preview=report)
    (out/'candidate-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    (out/'private-tile-changes.json').write_text(json.dumps(ledger))
    (out/'water-receipt.json').write_text(json.dumps(report,indent=2)+'\n')
    (out/'.incomplete').write_text('Owner visual approval required; do not install.\n')
    print(json.dumps(report))

if __name__ == '__main__':
    main()
