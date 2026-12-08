"""Deterministic water-side WP7 refinement of the accepted conventional candidate.

Original land and canonical scenery are immutable. Reuse native water artwork
at source-aligned seams and matched shoreline contexts; append terrain templates.
All images, tile grids and resource outputs must stay private under test-output.
"""
import argparse
from array import array
from collections import Counter, deque, defaultdict
import hashlib
import json
from pathlib import Path
import shutil
import struct

ROOT = Path(__file__).resolve().parents[1]
W = 3072


def digest(data):
    return hashlib.sha256(data).hexdigest()


def grid(map_data, chunks):
    out = array('H', [0])*(W*W)
    for i, pointer in enumerate(struct.unpack('<36864H', map_data)):
        sc, ci = divmod(i, 256)
        x, y = sc % 12*256+ci % 16*16, sc//12*256+ci//16*16
        a = array('H')
        a.frombytes(chunks[pointer*512:pointer*512+512])
        for dy in range(16):
            out[(y+dy)*W+x:(y+dy)*W+x+16] = a[dy*16:dy*16+16]
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for k in ('static', 'base', 'ocean-mask', 'output'):
        p.add_argument('--'+k, type=Path, required=True)
    a = p.parse_args()
    target = a.output.resolve()
    if target.exists() or not target.is_relative_to(ROOT.parents[1]/'test-output'):
        raise ValueError('Fresh private workspace test-output directory required')
    base = json.loads((a.base/'candidate-manifest.json').read_text())
    for name, sha in base['output_sha256'].items():
        if digest((a.base/'patch'/name).read_bytes()) != sha:
            raise ValueError('Base resource mismatch: '+name)
    if base['output_sha256']['usecode'] != '918565e30c869e683d79076b568270225be0a352cb1836ab7b8b7000f1ecdeb5':
        raise ValueError('Expected accepted WP6 script candidate')
    mask = a.ocean_mask.read_bytes()
    if digest(mask) != '14e6666aab735cd815810eb58eb1c6fcae1b76e53e2a2e4c56b2a12af012d7fd':
        raise ValueError('Unapproved ocean allocation')
    original = grid((a.static/'u7map').read_bytes(), (a.static/'u7chunks').read_bytes())
    chunks = (a.base/'patch/u7chunks').read_bytes()
    baseline = grid((a.base/'patch/u7map').read_bytes(), chunks)
    # Demonstrated exposed background defect: an empty native-void L-strip.
    # Exact component, source fingerprint and zero-gameplay-overlap review are
    # recorded separately; do not generalize this to all void or dungeon floors.
    approved_ocean_sha = digest(mask)
    cleanup = bytearray(W*W)
    cleanup_start = 160*W+2032
    cleanup_queue = deque([cleanup_start])
    cleanup[cleanup_start] = 1
    while cleanup_queue:
        i = cleanup_queue.popleft()
        x, y = i % W, i//W
        for nx, ny in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
            if 0 <= nx < W and 0 <= ny < W:
                j = ny*W+nx
                if not cleanup[j] and baseline[j] & 1023 == 48:
                    cleanup[j] = 1
                    cleanup_queue.append(j)
    cleanup_policy = json.loads((ROOT/'inventory/wp7-empty-background-cleanup.json').read_text())
    if sum(cleanup) != cleanup_policy['cells'] or digest(cleanup) != cleanup_policy['selector_sha256']:
        raise ValueError('Empty-background cleanup component changed')
    mask = bytearray(mask)
    for i, b in enumerate(cleanup):
        if b:
            mask[i] = 1
    result = array('H', baseline)
    tfa = (a.static/'tfa.dat').read_bytes()
    water_tfa = tfa[8*3:8*3+3]
    shapes = (a.static/'shapes.vga').read_bytes()
    palette = (a.static/'palettes.flx').read_bytes()
    po, pn = struct.unpack_from('<II', palette, 128)
    palette = palette[po:po+pn]
    # Only native flats with the identical original ocean movement/collision TFA.
    maritime_shapes = (0, 2, 3, 6, 8, 13, 14, 19, 20, 26, 30, 38, 39, 64, 65)
    water = {sh for sh in maritime_shapes if tfa[sh*3:sh*3+3] == water_tfa}
    ocean_art = set()
    for sh in sorted(water):
        off, size = struct.unpack_from('<II', shapes, 128+sh*8)
        data = shapes[off:off+size]
        if len(data) < 8 or struct.unpack_from('<I', data)[0] == len(data):
            continue
        for frame in range(min(32, size//64)):
            pixels = [tuple(palette[c*3:c*3+3]) for c in data[frame*64:frame*64+64]]
            # Exclude earth/cliff/glyph/structure artwork from open sea texture.
            blue = sum(b > r and b >= g for r, g, b in pixels)
            white = sum(min(r, g, b) > 35 for r, g, b in pixels)
            if blue+white == 64 and white <= 8:
                ocean_art.add(sh+frame*1024)
    directions = (-W, 1, W, -1)

    def neighbors(i):
        x, y = i % W, i//W
        return (((y-1) % W)*W+x, y*W+(x+1) % W,
                ((y+1) % W)*W+x, y*W+(x-1) % W)

    # Existing authentic shoreline donors. Match exact land words/orientation;
    # do not invent beaches/cliffs around retained void or underground floors.
    donors = defaultdict(Counter)
    seeds = []
    for i, v in enumerate(original):
        if mask[i]:
            if any(not mask[j] for j in neighbors(i)):
                seeds.append(i)
            continue
        if v & 1023 not in water:
            continue
        ns = neighbors(i)
        pattern = tuple(original[j] if not mask[j] and original[j] & 1023 not in water else -1 for j in ns)
        if any(x != -1 and x & 1023 not in (48, 73) for x in pattern):
            donors[pattern][v] += 1
    distance = bytearray([255])*(W*W)
    queue = deque(seeds)
    for i in seeds:
        distance[i] = 0
    while queue:
        i = queue.popleft()
        nd = distance[i]+1
        if nd >= 96:
            continue
        for j in neighbors(i):
            if mask[j] and distance[j] > nd:
                distance[j] = nd
                queue.append(j)
    # Owner-authorized far-northern ice fringe only. Existing native ice/snow
    # context seeds a short taper; never propagate ice into temperate coasts.
    ice_distance = bytearray([255])*(W*W)
    ice_queue = deque()
    for i in seeds:
        if i//W < 512 and any(not mask[j] and original[j] & 1023 in (73, 234, 235, 236) for j in neighbors(i)):
            ice_distance[i] = 0
            ice_queue.append(i)
    while ice_queue:
        i = ice_queue.popleft()
        nd = ice_distance[i]+1
        if nd >= 64:
            continue
        for j in neighbors(i):
            if j//W < 512 and mask[j] and ice_distance[j] > nd:
                ice_distance[j] = nd
                ice_queue.append(j)
    ice_words = [3+f*1024 for f in (5, 6, 9, 13, 14, 18, 20, 21, 29, 30)]
    if 3 not in water:
        raise ValueError('Native floe flats must have original ocean collision properties')
    counts = Counter()
    changes = []
    for i, recovered in enumerate(mask):
        if not recovered:
            continue
        x, y = i % W, i//W
        ns = neighbors(i)
        pattern = tuple(original[j] if not mask[j] and original[j] & 1023 not in water else -1 for j in ns)
        word = 8200 if cleanup[i] else baseline[i]
        category = 'verified_empty_background_cleanup' if cleanup[i] else None
        if pattern in donors:
            # Deterministic majority donor from actual untouched shoreline.
            word = min(donors[pattern], key=lambda v: (-donors[pattern][v], v))
            category = 'matched_native_shore'
        elif original[i] in ocean_art:
            # Restore source-aligned waves only near retained-water seams, with
            # an irregular deterministic fade to authentic deep-ocean flat8/8.
            jitter = ((x*73856093) ^ (y*19349663)) & 31
            if distance[i] <= 32+jitter:
                word = original[i]
                category = 'native_water_seam'
        if y < 512 and ice_distance[i] < 64:
            noise = ((x*73856093) ^ (y*19349663)) & 0xffffffff
            if (noise >> 5) % 1000 < (64-ice_distance[i])*5:
                word = ice_words[(noise >> 17) % len(ice_words)]
                category = 'far_north_native_floe_fringe'
        if word != baseline[i]:
            if word & 1023 not in water:
                raise ValueError('Refinement changes ocean physical properties')
            result[i] = word
            counts[category] += 1
            changes.append([x, y, baseline[i], word, category])
    if any(result[i] != baseline[i] for i in range(W*W) if not mask[i]):
        raise ValueError('Changed accepted land/outside ocean allocation')
    pool = [chunks[i:i+512] for i in range(0, len(chunks), 512)]
    indices = {}
    for i, c in enumerate(pool):
        indices.setdefault(c, i)
    output = bytearray((a.base/'patch/u7map').read_bytes())
    for i in range(36864):
        sc, ci = divmod(i, 256)
        x, y = sc % 12*256+ci % 16*16, sc//12*256+ci//16*16
        tile = array('H')
        for dy in range(16):
            tile.extend(result[(y+dy)*W+x:(y+dy)*W+x+16])
        b = tile.tobytes()
        if b not in indices:
            indices[b] = len(pool)
            pool.append(b)
        struct.pack_into('<H', output, i*2, indices[b])
    if len(pool) >= 65536:
        raise ValueError('Native template capacity exceeded')
    target.mkdir(parents=True)
    shutil.copytree(a.base/'patch', target/'patch')
    (target/'patch/u7chunks').write_bytes(b''.join(pool))
    (target/'patch/u7map').write_bytes(output)
    report = {'schema_version': 1, 'stage': 'WP7_NATIVE_WATER_SIDE_COASTLINE_CANDIDATE',
              'base_manifest_sha256': digest((a.base/'candidate-manifest.json').read_bytes()),
              'tool_sha256': digest(Path(__file__).read_bytes()),
              'ocean_mask_sha256': approved_ocean_sha, 'effective_water_edit_mask_sha256': digest(mask),
              'verified_empty_background_cleanup_cells': sum(cleanup),
              'cleanup_policy_sha256': digest((ROOT/'inventory/wp7-empty-background-cleanup.json').read_bytes()),
              'owner_policy_sha256': digest((ROOT/'inventory/approved-wp7-coastline-restoration.json').read_bytes()),
              'changes': dict(counts),
              'changed_tiles': len(changes), 'unchanged_outside_ocean_and_verified_background_cleanup': True,
              'original_land_and_canonical_objects_unchanged': True,
              'all_changed_flats_identical_ocean_TFA': True,
              'base_template_prefix_unchanged': True, 'templates_appended': len(pool)-len(chunks)//512,
              'Map01_unchanged': True, 'scenery_objects_added': 0, 'ice_fringe_max_y_exclusive': 512,
              'ice_fringe_uses_water_flats_only': True, 'marsh_swamp_and_glyph_donors_excluded': True,
              'generator_inputs': {n: digest((a.static/n).read_bytes()) for n in ('u7map', 'u7chunks', 'tfa.dat', 'shapes.vga', 'palettes.flx')}}
    # Complete original assets/tile contents remain private; public receipt has counts/hashes.
    (target/'private-tile-changes.json').write_text(json.dumps(changes)+'\n')
    (target/'coastline-stage.json').write_text(json.dumps(report, indent=2)+'\n')
    manifest = dict(base)
    manifest['WP7_coastline'] = report
    manifest['output_sha256'] = {p.relative_to(target/'patch').as_posix(): digest(p.read_bytes()) for p in sorted((target/'patch').rglob('*')) if p.is_file()}
    (target/'candidate-manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')
    print(json.dumps(report))


if __name__ == '__main__':
    main()
