"""Conventional Usecode transfers avoiding stock Exult's old-map egg eviction.

Original coordinate portals remain at their authored location and lift. Native
Avatar footpads cover exactly their original activation rectangles; one callback
per logical portal performs the transfer. No original assets are embedded here.
"""
import struct

from native_resources import read_flex, write_flex
from native_usecode import Assembler, Function, array_set, intrinsic, local, pop, push
from read_world_records import WorldRecords


SAFE_PARTY = 0xa104
WRAPPER_FIRST = 0xa105
PORTAL_FIRST = 0x7400  # Native Usecode_egg stores its function in a signed short.
LEASE_SOURCE = 0xa109


def call(fid):
    return b'\xa4' + struct.pack('<I', fid)


def element(slot, index):
    return push(index) + b'\x26' + struct.pack('<H', slot)


def coordinates(xyzm):
    return b''.join(push(value) for value in reversed(xyzm)) + b'\x1e\x04\x00'


def party_helper(ids):
    # Arguments: destination[4], native no_status_check. Locals: source map,
    # original Avatar coordinates, original destination map.
    b = Assembler()
    b.emit(push(-356) + intrinsic(ids['get_map_num'], 1) + pop(2))
    b.emit(element(0, 4) + pop(4))
    b.emit(local(4) + local(2) + b'\x22')
    b.jump(0x05, 'foreign')
    b.jump(0x06, 'native')
    b.label('foreign')
    b.emit(push(-356) + intrinsic(ids['get_object_position'], 1) + pop(3))
    b.emit(array_set(3, 4, local(2)) + array_set(0, 4, local(2)))
    # Evict the old scene while its own map is still selected. The intermediate
    # location is the authored destination on the opposite, empty allocation.
    b.emit(local(1) + local(0) + push(-357) + intrinsic(ids['move_object'], 3, False))
    b.emit(call(LEASE_SOURCE))
    # No yield, dialogue, camera reassignment or frame presentation. Restore the
    # original departure coordinates without reloading the departed scene, so
    # destination eggs receive the original native from-X/Y values.
    b.emit(push(-356) + intrinsic(ids['set_last_created'], 1, False))
    b.emit(local(3) + intrinsic(ids['update_last_created'], 1, False))
    b.emit(array_set(0, 4, local(4)))
    b.label('native')
    b.emit(local(1) + local(0) + push(-357) + intrinsic(ids['move_object'], 3, False))
    b.emit(b'\x25')
    return Function(SAFE_PARTY, b'', 2, 3, b'', b.finish())


def lease_helper(ids):
    """One-frame, no-op native scripts protect loaded source superchunks.

    These scripts attach only to our inert path markers, never existing story
    objects. Native script presence prevents eviction until the next queue tick;
    no original script is replaced and no permanent residency loop is installed.
    Four bounded native queries cover the world without oversized query bounds.
    """
    b = Assembler()
    for quadrant, (x, y) in enumerate(((768, 768), (2304, 768), (768, 2304), (2304, 2304))):
        loop, next_item, done = (f'{name}{quadrant}' for name in ('loop', 'next', 'done'))
        origin = push(0) + push(y) + push(x) + b'\x1e\x03\x00'
        b.emit(push(16) + push(768) + push(275) + origin + intrinsic(ids['find_nearby'], 4) + pop(0))
        b.emit(push(1) + pop(1) + local(0) + intrinsic(ids['get_array_size'], 1) + pop(2))
        b.label(loop)
        b.emit(local(1) + local(2) + b'\x19')
        b.jump(0x05, done)
        b.emit(local(1) + b'\x26\x00\x00' + pop(3))
        b.emit(local(3) + intrinsic(ids['get_item_quality'], 1) + push(255) + b'\x22')
        b.jump(0x05, next_item)
        b.emit(local(3) + intrinsic(ids['get_item_frame'], 1) + push(6) + b'\x22')
        b.jump(0x05, next_item)
        # [dont_halt, nop1]: preserve existing scripts; expire on the next tick.
        b.emit(push(2) + push(0x23) + b'\x1e\x02\x00' + local(3)
               + intrinsic(ids['execute_usecode_array'], 2, False))
        b.label(next_item)
        b.emit(local(1) + push(1) + b'\x09' + pop(1))
        b.jump(0x06, loop)
        b.label(done)
    b.emit(b'\x25')
    return Function(LEASE_SOURCE, b'', 0, 4, b'', b.finish())


def move_wrapper(fid, count, returns, ids):
    # Intrinsics pop argument0 first; ordinary function calls assign argument0
    # from the bottom of their argument stack. Keep the original intrinsic stack
    # layout and address its locals in reverse rather than shuffling caller data.
    actor, position = count - 1, count - 2
    b = Assembler()
    b.emit(local(actor) + push(-357) + b'\x22')
    b.jump(0x05, 'native')
    b.emit(local(position) + intrinsic(ids['get_array_size'], 1) + push(4) + b'\x18')
    b.jump(0x05, 'native')
    b.emit(element(position, 4) + pop(count))
    for comparison, value in ((0x18, 0), (0x19, 1)):
        b.emit(local(count) + push(value) + bytes([comparison]))
        b.jump(0x05, 'native')
    b.emit(local(count) + push(-356) + intrinsic(ids['get_map_num'], 1) + b'\x1a')
    b.jump(0x05, 'native')
    b.emit(local(position) + (local(0) if count == 3 else push(0)) + call(SAFE_PARTY))
    b.emit(push(0) + b'\x2d' if returns else b'\x25')
    b.label('native')
    b.emit(b''.join(local(i) for i in range(count)))
    b.emit(intrinsic(ids['move_object'], count, returns))
    b.emit(b'\x2d' if returns else b'\x25')
    return Function(fid, b'', count, 1, b'', b.finish())


def apply(patch, static, rows, ids, desc):
    """Transform a fresh staged native candidate; never installed resources."""
    from native_usecode import instructions, read_functions

    functions = {f.id: f for f in read_functions((patch / 'usecode').read_bytes())}
    base_ids = {f.id for f in read_functions((static / 'usecode').read_bytes())}
    links = sorted((r for r in rows if r['treatment'] == 'NATIVE_TYPE11'), key=lambda r: r['id'])
    if len(links) != 88:
        raise ValueError('Approved native coordinate portal count changed')
    reserved = {SAFE_PARTY, LEASE_SOURCE, *range(WRAPPER_FIRST, WRAPPER_FIRST + 4),
                *range(PORTAL_FIRST, PORTAL_FIRST + len(links))}
    if reserved & (set(functions) | base_ids):
        raise ValueError('Native transport helper function collision')
    wrappers = {}
    rewritten = []
    for fid, function in list(functions.items()):
        replacements = {}
        for off, op, data in instructions(function.code, desc):
            if op not in (0x38, 0x39) or int.from_bytes(data[:2], 'little') != ids['move_object']:
                continue
            count, returns = data[2], op == 0x38
            if count not in (2, 3):
                raise ValueError('Unexpected native move_object argument count')
            key = count, returns
            if key not in wrappers:
                wid = WRAPPER_FIRST + len(wrappers)
                wrappers[key] = move_wrapper(wid, count, returns, ids)
            replacements[off] = call(wrappers[key].id)
        if replacements:
            functions[fid], receipt = function.rewrite(desc, replacements)
            rewritten.append({'function': fid, 'calls': len(replacements), **receipt})

    original_flex = (patch / 'initgame.dat').read_bytes()
    outer = read_flex(original_flex)
    map1_index = next(i for i, m in enumerate(outer) if m and m[:13].split(b'\0')[0] == b'map01')
    nested_flex = outer[map1_index][13:]
    archives = {0: outer, 1: read_flex(nested_flex)}
    payloads, indexes, records = {}, {}, {}
    for mapnum, members in archives.items():
        for i, member in enumerate(members):
            if not member:
                continue
            name = member[:13].split(b'\0')[0].decode('ascii')
            if not name.startswith('u7ireg') or len(name) != 8:
                continue
            key = mapnum, name
            payloads[key], indexes[key] = member[13:], i
            reader = WorldRecords(static)
            reader.ireg_list(member[13:], 0, int(name[-2:], 16), name, None, None)
            records[key] = reader.records
    edits, additions, receipt = {}, {}, []
    # A staging visit must not activate unrelated gameplay. Inspect all native
    # canonical eggs on the opposite map, not only eggs in the destination chunk.
    stage_hazards = []
    for link in links:
        x, y, z = link['destination_xyz']
        for (owner, _), group in records.items():
            if owner != link['source_map']:
                continue
            for egg in group:
                if 'egg_type' not in egg or egg['parent_id'] is not None or not egg['probability']:
                    continue
                kind = egg['egg_type']
                criteria = egg['egg_itype'] >> 4 & 7
                if kind in (2, 7, 9) or criteria in (3, 6, 7):
                    continue
                ex, ey, ez = egg['world_xyz']
                distance = egg['egg_itype'] >> 10 & 31
                if criteria == 0:
                    active = ex - 32 <= x < ex + 32 and ey - 32 <= y < ey + 32
                    active &= kind != 1 or abs(z - ez) < 5
                elif criteria in (1, 2):
                    active = abs(x - ex) <= distance and abs(y - ey) <= distance
                    active &= kind != 11 or z == ez
                else:
                    width, height = egg['dimensions_xy']
                    active = ex - width < x <= ex and ey - height < y <= ey and z == ez
                if active:
                    stage_hazards.append({'id': link['id'], 'opposite_map_egg': egg['id']})
    if stage_hazards:
        raise ValueError('Native staging would activate unrelated eggs: ' + str(stage_hazards))
    if any(r.get('egg_type') == 9 and r['data1'] & 255 == 255
           for group in records.values() for r in group):
        raise ValueError('Reserved inert path marker identity is already used')
    for key in payloads:
        # Path marker255 cannot be a native marker teleport destination: selector
        # 255 denotes coordinate mode. Probability0 gives it no activation area.
        marker = bytes([12, 8, 8, 275 & 255, (6 << 2) | (275 >> 8),
                        9 | (7 << 4), 0, 0, 255, 0, 0, 0, 0])
        additions.setdefault(key, bytearray()).extend(marker)
    for ordinal, link in enumerate(links):
        source = link['source_xyz']
        owner = link['source_map']
        p = link['preserve']
        if (p['shape'], p['criteria'], p['probability'], p['once'], p['nocturnal']) != (275, 2, 100, False, False) or link.get('native_hatch_dependency'):
            raise ValueError('Portal requires additional original activation semantics')
        name = f'u7ireg{source[1] // 256 * 12 + source[0] // 256:02x}'
        key = owner, name
        candidates = [r for r in records[key] if r.get('egg_type') == 11 and r['world_xyz'] == source]
        if len(candidates) != 1:
            raise ValueError('Canonical native portal not found uniquely: ' + link['id'])
        record = candidates[0]
        if record.get('special_metadata'):
            raise ValueError('Portal has unreviewed native special metadata')
        start, end = record['record_offset'], record['subtree_end']
        encoded = payloads[key][start:end]
        fid = PORTAL_FIRST + ordinal
        b = Assembler()
        b.emit(push(-356) + intrinsic(ids['get_map_num'], 1) + push(owner) + b'\x22')
        b.jump(0x05, 'done')
        b.emit(coordinates(link['destination_xyz'] + [link['destination_map']]) + push(0) + call(SAFE_PARTY))
        b.label('done')
        b.emit(b'\x25')
        functions[fid] = Function(fid, b'', 0, 0, b'', b.finish())
        distance = p['activation_distance']
        cells = [(0, 0)] + [(dx, dy) for dy in range(-distance, distance + 1)
                            for dx in range(-distance, distance + 1) if (dx, dy) != (0, 0)]
        for dx, dy in cells:
            x, y = source[0] + dx, source[1] + dy
            if not 0 <= x < 3072 or not 0 <= y < 3072:
                continue
            cell = bytearray(encoded)
            cell[1], cell[2] = x % 256, y % 256
            struct.pack_into('<H', cell, 5, 5 | (4 << 4) | 0x8000)
            struct.pack_into('<H', cell, 8, 0)
            struct.pack_into('<H', cell, 11, fid)
            if record['encoded_length'] >= 14:
                struct.pack_into('<H', cell, 13, 0)
            if (dx, dy) == (0, 0):
                edits.setdefault(key, []).append((start, end, bytes(cell)))
            else:
                other = owner, f'u7ireg{y // 256 * 12 + x // 256:02x}'
                additions.setdefault(other, bytearray()).extend(cell)
        receipt.append({'id': link['id'], 'function': fid, 'source_map': owner,
                        'source_xyz': source, 'native_footpad_cells': len(cells),
                        'destination_map': link['destination_map'], 'destination_xyz': link['destination_xyz']})
    for key in set(edits) | set(additions):
        data = bytearray(payloads[key])
        for start, end, replacement in sorted(edits.get(key, []), reverse=True):
            data[start:end] = replacement
        data.extend(additions.get(key, b''))
        # Parse through the ordinary original/native resource reader before output.
        reader = WorldRecords(static)
        reader.ireg_list(bytes(data), 0, int(key[1][-2:], 16), key[1], None, None)
        i = indexes[key]
        archives[key[0]][i] = archives[key[0]][i][:13] + bytes(data)
    archives[0][map1_index] = outer[map1_index][:13] + write_flex(archives[1], nested_flex[:128])
    functions[SAFE_PARTY] = party_helper(ids)
    functions[LEASE_SOURCE] = lease_helper(ids)
    functions.update({f.id: f for f in wrappers.values()})
    (patch / 'initgame.dat').write_bytes(write_flex(archives[0], original_flex[:128]))
    (patch / 'usecode').write_bytes(b''.join(functions[i].encode() for i in sorted(functions)))
    return {'logical_portals': len(links), 'native_footpad_cells': sum(r['native_footpad_cells'] for r in receipt),
            'portal_bindings': receipt, 'scripted_move_functions': rewritten,
            'opposite_map_activation_preflight': {'checked': len(links), 'hazards': stage_hazards},
            'minimum_intrinsics': ['get_map_num', 'get_object_position', 'set_last_created',
                                   'update_last_created', 'move_object', 'get_array_size',
                                   'find_nearby', 'get_item_quality', 'get_item_frame', 'execute_usecode_array'],
            'inert_native_path_markers': len(payloads),
            'source_cache_leases': 'native no-op scripts, next queue tick, no original script replacement',
            'engine_changes': False, 'dispatch': 'ordinary native Usecode egg queue; one animation frame',
            'fidelity_qualified': False}
