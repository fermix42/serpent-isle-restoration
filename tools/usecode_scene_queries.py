"""Qualify reviewed72B/shared7B2 source-scene searches and placements."""
from native_usecode import Assembler, array_set, intrinsic, local, pop, push


def apply(read, ops, ids, patches, capture_maps, entry_prefixes, slot, stock=False):
    scene_map = slot(0x72b)
    ref, owner = slot(0x72b), slot(0x72b)
    entry = Assembler(); entry.emit(b'\x3e' + pop(ref)); entry.label('owner')
    entry.emit(local(ref) + intrinsic(ids['get_container'], 1) + pop(owner) + local(owner))
    entry.jump(0x05, 'done'); entry.emit(local(owner) + pop(ref)); entry.jump(0x06, 'owner')
    entry.label('done'); entry.emit(local(ref) + intrinsic(ids['get_map_num'], 1) + pop(scene_map))
    if 0x72b in entry_prefixes: raise ValueError('Scene prefix claimed twice')
    entry_prefixes[0x72b] = entry.finish()
    helper_map = slot(0x7b2); capture_maps[(0x7b2, 0x11)].add(helper_map)
    replacement_map = slot(0x72b); capture_maps[(0x72b, 0x5e5)].add(replacement_map)
    groups = read('inventory/detached-scene-script-contracts.json')['groups']
    queries = []
    for group in groups:
        if group['id'] not in ['72B_SCENE_QUERY_CREATION', '7B2_SCENE_QUERY_CREATION']: continue
        for row in group['sites']:
            if row['intrinsic'] != 'find_nearby': continue
            fid, off = (int(v, 16) for v in row['id'].split(':'))
            op, data = ops[fid][off]
            if int.from_bytes(data[:2], 'little') != ids['find_nearby'] or data[2] != 4 or off in patches[fid]:
                raise ValueError('Reviewed scene search changed')
            if stock:
                queries.append(row['id'])
                continue
            args = [slot(fid) for _ in range(4)]
            m = scene_map if fid == 0x72b else helper_map
            patches[fid][off] = (b''.join(pop(s) for s in args) + local(m)
                + b''.join(local(s) for s in reversed(args)) + intrinsic(ids['find_nearby'], 5, op == 0x38))
            queries.append(row['id'])
    placements = []
    for fid, off, m in [(0x72b, 0x5f9, replacement_map), (0x7b2, 0xa6, helper_map), (0x7b2, 0x14f, helper_map)]:
        op, data = ops[fid][off]
        if int.from_bytes(data[:2], 'little') != ids['update_last_created'] or data[2] != 1 or off in patches[fid]:
            raise ValueError('Reviewed scene placement changed')
        arr = slot(fid); block = Assembler(); block.emit(pop(arr))
        # Preserve original scalar/empty/one-element no-placement/removal cases.
        block.emit(local(arr) + intrinsic(ids['get_array_size'], 1) + push(2) + b'\x18')
        block.jump(0x05, 'original'); block.emit(array_set(arr, 4, local(m)))
        block.label('original'); block.emit(local(arr) + bytes([op]) + data)
        patches[fid][off] = block.finish(); placements.append(f'{fid:03X}:{off:03X}')
    if len(queries) != 12: raise ValueError('Reviewed scene search coverage changed')
    return {'mapped_query_sites': queries, 'mapped_placement_sites': placements,
            'entry_owner_captures': 1, 'placement_size_guards': 3,
            'replacement_capture_before_removal': '72B:5E5', 'shared_helper_hardcoded_map': False}
