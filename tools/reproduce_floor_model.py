"""Reproduce the historical XY research stencil; never write converted game data.

The private output is one byte per world tile, row-major (1=candidate floor).
This is the recovered inventory-v2 heuristic, NOT native dungeon geometry.
"""
import argparse
import hashlib
import json
from pathlib import Path
import struct
from collections import deque

from read_world_records import WorldRecords, flex_entries

N = 3072
MOUNTAINS = {180, 182, 183, 324, 394, 941, 969, 983,
             436, 437, 444, 448, 466, 477}


def fixed_anchor_xy(original_inventory, repo):
    """Existing authored reference anchors; not exhaustive computed travel."""
    anchors = [('INITIAL_NPC', str(r['id']), r['x'], r['y']) for r in original_inventory['npcs']]
    anchors += [('SCHEDULE', str(r['id'])+':'+str(r['time']), r['x'], r['y']) for r in original_inventory['schedules']]
    transitions = json.loads((repo/'inventory/transitions.json').read_text())['teleport_eggs']
    for r in transitions:
        anchors.append(('TELEPORT_SOURCE', r['id'], *r['source_xyz'][:2]))
        if r['mode'] == 'coordinate':
            anchors.append(('TELEPORT_DESTINATION', r['id'], *(int(v, 16) for v in r['destination'].split(','))))
        for index, marker in enumerate(r['marker_matches']):
            anchors.append(('INITIAL_MARKER_MATCH', r['id']+':'+str(index), *(int(v, 16) for v in marker.split(','))))
    moves = json.loads((repo/'inventory/movement-sites.json').read_text())['sites']
    anchors += [('LITERAL_MOVEMENT', r['id'], *r['direct_literal_destination'][:2]) for r in moves if r['direct_literal_destination'] is not None]
    return anchors


def components(grid):
    """Non-wrapping four-neighbor components, in row-major seed order."""
    unseen = bytearray(grid)
    result = []
    for seed, occupied in enumerate(unseen):
        if not occupied:
            continue
        unseen[seed] = 0
        queue = deque([seed])
        x, y = seed % N, seed // N
        bounds, count = [x, y, x, y], 0
        while queue:
            cell = queue.popleft()
            xx, yy = cell % N, cell // N
            count += 1
            bounds = [min(bounds[0], xx), min(bounds[1], yy),
                      max(bounds[2], xx), max(bounds[3], yy)]
            neighbors = []
            if xx: neighbors.append(cell-1)
            if xx < N-1: neighbors.append(cell+1)
            if yy: neighbors.append(cell-N)
            if yy < N-1: neighbors.append(cell+N)
            for other in neighbors:
                if unseen[other]:
                    unseen[other] = 0
                    queue.append(other)
        result.append({'id': f'C-{x:03X}-{y:03X}', 'bounds': bounds,
                       'floor_tiles': count})
    return result


def stencil(index, native_roof_xy=False):
    cover, blocked = bytearray(N*N), bytearray(N*N)

    def rect(grid, x, y, width, depth):
        x0, y0 = max(0, x-width+1), max(0, y-depth+1)
        x1, y1 = min(N-1, x), min(N-1, y)
        if x1 < x0 or y1 < y0:
            return
        row = b'\1'*(x1-x0+1)
        for yy in range(y0, y1+1):
            grid[yy*N+x0:yy*N+x1+1] = row

    def roof_rect(x, y, width, depth):
        if native_roof_xy and (x-width+1 < 0 or y-depth+1 < 0 or x >= N or y >= N):
            for yy in range(y-depth+1, y+1):
                for xx in range(x-width+1, x+1):
                    cover[(yy % N)*N+(xx % N)] = 1
        else:
            rect(cover, x, y, width, depth)

    for record in index.records:
        if record['parent_id'] is not None:
            continue
        x, y, z = record['world_xyz']
        width, depth = record['dimensions_xy']
        if (record['shape_class'] == 14 and record['shape'] in MOUNTAINS
                and not(native_roof_xy and record['kind'] == 'IREG')):
            if native_roof_xy:
                snow = record['shape'] in {436, 437, 444, 448, 466, 477}
                if not snow and record['frame'] == 0 and index.tfa[record['shape']*3+2] & 128:
                    x, y, width, depth = (x//16)*16+15, (y//16)*16+15, 16, 16
            elif record['shape'] == 941 and record['frame'] == 0:
                width, depth = 16, 16
            roof_rect(x, y, width, depth)
        x, y, z = record['world_xyz']
        width, depth = record['dimensions_xy']
        if record['solid'] and z < 3 and (
                record['height'] >= 3 or record['name'].lower() in
                {'wall', 'fence', 'portcullis'}):
            rect(blocked, x, y, width, depth)

    shapes = (index.static/'shapes.vga').read_bytes()
    rle = []
    for offset, length in flex_entries(shapes):
        size = struct.unpack_from('<I', shapes, offset)[0] if length >= 8 else -1
        rle.append(size == length or (length % 2 == 0 and size == length-1))
    mapdata = (index.static/'u7map').read_bytes()
    chunks = (index.static/'u7chunks').read_bytes()
    cache = {}
    for sc in range(144):
        for ci in range(256):
            template = struct.unpack_from('<H', mapdata, (sc*256+ci)*2)[0]
            if template not in cache:
                cells = []
                for cell in range(256):
                    shape = struct.unpack_from('<H', chunks, template*512+cell*2)[0] & 1023
                    if not rle[shape] and index.tfa[shape*3] & 24:
                        cells.append(cell)
                cache[template] = cells
            cx, cy = (sc % 12)*16+ci % 16, (sc // 12)*16+ci // 16
            for cell in cache[template]:
                blocked[(cy*16+cell//16)*N+cx*16+cell % 16] = 1
    return bytearray(c and not b for c, b in zip(cover, blocked))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--static', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--compare-inventory', type=Path)
    parser.add_argument('--report', type=Path)
    parser.add_argument('--coverage', choices=['historical', 'native-roof-xy'], default='historical')
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    target = args.output.resolve()
    if target.is_relative_to(repo) and not target.is_relative_to(repo/'local'):
        raise ValueError('Complete world stencils must remain private/local')
    index = WorldRecords(args.static)
    index.read_ifix()
    index.read_ireg()
    index.read_terrain_rle()
    native = args.coverage == 'native-roof-xy'
    grid = stencil(index, native_roof_xy=native)
    report = {'recipe': 'native-roof-xy-with-historical-blockers-v1' if native else 'inventory-v2-xy-recovered-v1',
              'scope': 'Source-equivalent native IFIX-time XY mountain coverage plus historical raw-TFA blockers; IREG roofs excluded at this setup phase; not native3D collision or an approved cut' if native else 'Historical research heuristic; not native 3D geometry or an approved cut',
              'dimensions': [N, N], 'floor_cells': sum(grid),
              'stencil_sha256': hashlib.sha256(grid).hexdigest(),
              'source_sha256': index.hashes}
    if args.compare_inventory:
        original = json.loads(args.compare_inventory.read_text(encoding='utf-8'))
        known = bytearray(N*N)
        for chamber in original['chambers']:
            for y, x0, x1 in chamber['floor_spans']:
                known[y*N+x0:y*N+x1+1] = b'\1'*(x1-x0+1)
        report['comparison'] = {
            'inventory_sha256': hashlib.sha256(args.compare_inventory.read_bytes()).hexdigest(),
            'component_count': len(original['chambers']),
            'missing_cells': sum(k and not a for a, k in zip(grid, known)),
            'extra_cells': sum(a and not k for a, k in zip(grid, known))}
        rebuilt = components(grid)
        historical = [{k: c[k] for k in ('id', 'bounds', 'floor_tiles')}
                      for c in original['chambers']]
        report['comparison']['reconstructed_components'] = len(rebuilt)
        report['comparison']['ordered_component_ids_bounds_sizes_match'] = rebuilt == historical
        if native:
            changed = []
            for chamber in original['chambers']:
                removed = sum(not grid[y*N+x] for y, x0, x1 in chamber['floor_spans'] for x in range(x0, x1+1))
                if removed:
                    changed.append({'id': chamber['id'], 'removed_cells': removed,
                                    'original_cells': chamber['floor_tiles'],
                                    'old_seed_still_present': bool(grid[chamber['anchor'][1]*N+chamber['anchor'][0]])})
            anchors = fixed_anchor_xy(original, repo)
            report['comparison']['fixed_anchors_checked'] = len(anchors)
            report['comparison']['fixed_anchor_membership_changes'] = [
                {'kind': kind, 'id': aid, 'historical_floor': bool(known[y*N+x]), 'native_roof_floor': bool(grid[y*N+x])}
                for kind, aid, x, y in anchors if 0 <= x < N and 0 <= y < N and known[y*N+x] != grid[y*N+x]]
            report['comparison']['affected_historical_components'] = changed
    target.write_bytes(grid)
    if args.report:
        args.report.write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in report.items() if k != 'source_sha256'}))


if __name__ == '__main__':
    main()
