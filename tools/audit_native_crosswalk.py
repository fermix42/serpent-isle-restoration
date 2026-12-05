"""Crosswalk roof-coverage stencils without renaming or deleting historical rooms.

Roof coverage is separate from authored allocation ownership. Native coverage
alone does not authorize deleting unroofed original floor/context cells.
Full labels and proposed masks are private; only curated delta/link facts emit.
"""
import argparse
from array import array
from collections import Counter, defaultdict, deque
import hashlib
import json
from pathlib import Path

from reproduce_floor_model import N


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inventory', type=Path, required=True)
    p.add_argument('--native-stencil', type=Path, required=True)
    p.add_argument('--ownership', type=Path, required=True)
    p.add_argument('--root-contacts', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--private-output', type=Path, required=True)
    p.add_argument('--private-mask', type=Path, required=True)
    args = p.parse_args()
    repo = Path(__file__).resolve().parents[1]
    for target in (args.private_output.resolve(), args.private_mask.resolve()):
        if target.is_relative_to(repo) and not target.is_relative_to(repo/'local'):
            raise ValueError('Complete labels/ownership stencils must stay private')
    original = json.loads(args.inventory.read_text())
    chambers = original['chambers']
    ownership = json.loads(args.ownership.read_text())
    large = {r['id']: r for r in ownership['components']}
    tiny = {r['id']: r['candidate_maps'] for r in json.loads(args.root_contacts.read_text())['tiny_components']}
    old = array('H', [0])*(N*N)
    native = args.native_stencil.read_bytes()
    if len(native) != N*N or any(v not in (0, 1) for v in native):
        raise ValueError('Expected3072-square byte stencil')
    maps = {}
    no_seed = set()
    for i, chamber in enumerate(chambers, 1):
        cid = chamber['id']
        if cid in large:
            maps[i] = large[cid]['proposed_map']
        else:
            domain = tiny[cid]
            if len(domain) > 1:
                raise ValueError('Resolve mixed tiny proposal before crosswalk')
            maps[i] = domain[0] if domain else 0
            if not domain:
                no_seed.add(i)
        for y, x0, x1 in chamber['floor_spans']:
            old[y*N+x0:y*N+x1+1] = array('H', [i])*(x1-x0+1)
    unseen = bytearray(native)
    native_labels = array('H', [0])*(N*N)
    rows, historical_links, addition_cells = [], defaultdict(set), defaultdict(list)
    for seed, occupied in enumerate(unseen):
        if not occupied:
            continue
        number = len(rows)+1
        unseen[seed] = 0
        queue = deque([seed])
        prior, count, extra = set(), 0, []
        while queue:
            cell = queue.popleft()
            native_labels[cell] = number
            count += 1
            if old[cell]:
                prior.add(old[cell])
                historical_links[old[cell]].add(number)
            else:
                extra.append(cell)
            x, y = cell % N, cell // N
            neighbors = []
            if x: neighbors.append(cell-1)
            if x < N-1: neighbors.append(cell+1)
            if y: neighbors.append(cell-N)
            if y < N-1: neighbors.append(cell+N)
            for other in neighbors:
                if unseen[other]:
                    unseen[other] = 0
                    queue.append(other)
        domain = sorted({maps[i] for i in prior})
        row = {'id': f'N-{seed % N:03X}-{seed // N:03X}',
               'cells': count, 'historical_component_ids': [chambers[i-1]['id'] for i in sorted(prior)],
               'proposed_maps': domain, 'new_native_cells': len(extra)}
        rows.append(row)
        addition_cells[number] = extra
    mask = bytearray(maps[n] if n else 0 for n in old)
    removed = Counter(old[cell] for cell, value in enumerate(native) if old[cell] and not value)
    removals = [{'id': chambers[n-1]['id'], 'cells_without_native_roof': count,
                 'proposed_map': maps[n],
                 'treatment': 'PRESERVE_AUTHORED_ALLOCATION; do not delete original context merely because native roof coverage differs',
                 'native_component_ids': [rows[i-1]['id'] for i in sorted(historical_links[n])]}
                for n, count in sorted(removed.items())]
    additions, mixed = [], []
    for number, row in enumerate(rows, 1):
        domain = row['proposed_maps']
        if len(domain) > 1:
            mixed.append(row)
        cells = addition_cells[number]
        if not cells:
            continue
        owner = domain[0] if len(domain) == 1 else 0 if not domain else None
        additions.append({'native_component': row['id'], 'cells_xy': [[c % N, c // N] for c in cells],
                          'proposed_map': owner,
                          'basis': 'UNAMBIGUOUS_CONNECTED_CONTEXT' if domain else 'NO_AUTHORED_COMPONENT_CONTEXT; CONSERVATIVE_MAP0_RETENTION',
                          'historical_component_ids': row['historical_component_ids']})
        if owner is not None:
            for cell in cells:
                mask[cell] = owner
    edge_groups = defaultdict(list)
    for axis in ('X', 'Y'):
        for at in range(N):
            a, b = (at*N, at*N+N-1) if axis == 'X' else (at, (N-1)*N+at)
            if native[a] and native[b]:
                na, nb = native_labels[a], native_labels[b]
                edge_groups[(axis, na, nb)].append(at)
    edges = [{'axis': axis, 'coordinate_values': coords,
              'native_components': [rows[a-1]['id'], rows[b-1]['id']],
              'proposed_maps': [rows[a-1]['proposed_maps'], rows[b-1]['proposed_maps']],
              'status': 'XY_MODEL_WORLD_EDGE_ADJACENCY; NOT_NATIVE3D_TRAVERSAL'}
             for (axis, a, b), coords in edge_groups.items()]
    private = {'scope': 'PRIVATE_LABEL_CROSSWALK', 'native_components': rows,
               'historical_to_native': {c['id']: [rows[n-1]['id'] for n in sorted(historical_links[i])]
                                        for i, c in enumerate(chambers, 1)}}
    args.private_output.write_text(json.dumps(private, separators=(',', ':'))+'\n', encoding='utf-8')
    args.private_mask.write_bytes(mask)
    report = {'scope': 'Proposed authored-allocation/roof-metadata crosswalk; not conversion, collision or approval',
              'input_sha256': {k: hashlib.sha256(v.read_bytes()).hexdigest() for k, v in [('inventory', args.inventory), ('native_stencil', args.native_stencil), ('ownership', args.ownership), ('root_contacts', args.root_contacts)]},
              'counts': {'historical_components': len(chambers), 'native_nonwrapping_components': len(rows),
                         'historical_floor_cells': sum(bool(v) for v in old), 'native_roof_floor_cells': sum(native),
                         'unroofed_historical_cells_preserved': sum(removed.values()),
                         'new_native_cells': sum(len(v) for v in addition_cells.values()),
                         'mixed_native_components': len(mixed), 'world_edge_groups': len(edges),
                         'proposed_map1_floor_cells': sum(mask)},
              'ownership_mask_sha256': hashlib.sha256(mask).hexdigest(),
              'removed_roof_coverage_dispositions': removals,
              'new_roof_coverage_dispositions': additions,
              'mixed_native_components': mixed, 'world_edge_groups': edges,
              'policy': 'Historical IDs and all authored allocation cells retained. Native roof metadata is a separate layer. New cells inherit only unambiguous connected context; otherwise retain Map0 conservatively. Conditional aboveground recommendations remain owner gates.'}
    args.output.write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(report['counts']))
    print(json.dumps({'new_cell_map_counts': dict(Counter(r['proposed_map'] for r in additions)),
                      'mixed_native_components': mixed, 'world_edge_groups': edges}))


if __name__ == '__main__':
    main()
