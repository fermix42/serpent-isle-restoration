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


def stencil(index):
    cover, blocked = bytearray(N*N), bytearray(N*N)

    def rect(grid, x, y, width, depth):
        x0, y0 = max(0, x-width+1), max(0, y-depth+1)
        x1, y1 = min(N-1, x), min(N-1, y)
        if x1 < x0 or y1 < y0:
            return
        row = b'\1'*(x1-x0+1)
        for yy in range(y0, y1+1):
            grid[yy*N+x0:yy*N+x1+1] = row

    for record in index.records:
        if record['parent_id'] is not None:
            continue
        x, y, z = record['world_xyz']
        width, depth = record['dimensions_xy']
        if record['shape_class'] == 14 and record['shape'] in MOUNTAINS:
            if record['shape'] == 941 and record['frame'] == 0:
                width, depth = 16, 16
            rect(cover, x, y, width, depth)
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
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    target = args.output.resolve()
    if target.is_relative_to(repo) and not target.is_relative_to(repo/'local'):
        raise ValueError('Complete world stencils must remain private/local')
    index = WorldRecords(args.static)
    index.read_ifix()
    index.read_ireg()
    index.read_terrain_rle()
    grid = stencil(index)
    report = {'recipe': 'inventory-v2-xy-recovered-v1',
              'scope': 'Historical research heuristic; not native 3D geometry or an approved cut',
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
    target.write_bytes(grid)
    if args.report:
        args.report.write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in report.items() if k != 'source_sha256'}))


if __name__ == '__main__':
    main()
