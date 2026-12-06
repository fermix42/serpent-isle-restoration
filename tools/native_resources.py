"""Deterministic native resource primitives for the approved two-map converter.

Original resource payloads are inputs only; callers own fresh staged outputs.
No original assets or decoded proprietary records belong in the source repository.
"""
import hashlib
import struct


def read_flex(data):
    if len(data) < 128 or struct.unpack_from('<I', data, 80)[0] != 0xffff1a00:
        raise ValueError('Expected original native FLEX')
    count = struct.unpack_from('<I', data, 84)[0]
    if count > (len(data) - 128) // 8:
        raise ValueError('Truncated native FLEX directory')
    members = []
    intervals = []
    for i in range(count):
        offset, size = struct.unpack_from('<II', data, 128 + i * 8)
        if size:
            if offset < 128 + count * 8 or offset + size > len(data):
                raise ValueError('Native FLEX member outside payload')
            intervals.append((offset, offset + size))
        members.append(data[offset:offset + size] if size else b'')
    intervals.sort()
    if any(a[1] > b[0] for a,b in zip(intervals, intervals[1:])):
        raise ValueError('Overlapping native FLEX members')
    return members


def write_flex(members, original_header):
    if len(original_header) < 128:
        raise ValueError('Missing source native FLEX header')
    result = bytearray(original_header[:128])
    struct.pack_into('<I', result, 84, len(members))
    result.extend(bytes(8 * len(members)))
    for index, member in enumerate(members):
        struct.pack_into('<II', result, 128 + index * 8, len(result) if member else 0, len(member))
        result.extend(member)
    encoded = bytes(result)
    if read_flex(encoded) != members:
        raise ValueError('Native FLEX readback mismatch')
    return encoded


def ocean_terrain(map_data, chunk_data, ocean_mask, source_xy=(64, 2304)):
    """Keep all Map01 native terrain; derive only approved Map00 ocean chunks.

    The native terrain pool contains immutable class0 terrain/scenery instances.
    Canonical IFIX/IREG partition is separate; copying terrain never copies those
    stateful records. Complete source bytes remain the first pool entries.
    """
    if len(map_data) != 144 * 256 * 2 or not chunk_data or len(chunk_data) % 512:
        raise ValueError('Unsupported native terrain resource dimensions')
    if len(ocean_mask) != 3072**2 or set(ocean_mask) - {0, 1}:
        raise ValueError('Invalid approved ocean mask encoding')
    original = [chunk_data[i:i+512] for i in range(0, len(chunk_data), 512)]
    pointers = struct.unpack('<36864H', map_data)
    if any(p >= len(original) for p in pointers):
        raise ValueError('Original terrain pointer outside source pool')
    x,y = source_xy
    sc, ci = y//256*12+x//256, y%256//16*16+x%256//16
    water = original[pointers[sc*256+ci]][(y%16*16+x%16)*2:(y%16*16+x%16)*2+2]
    pool = list(original)
    # Byte equality, not hashes alone. First original index wins.
    indices = {}
    for i,chunk in enumerate(pool):
        indices.setdefault(chunk,i)
    output = bytearray(map_data)
    changed = 0
    for index, pointer in enumerate(pointers):
        sc,ci = divmod(index,256)
        x,y = sc%12*256+ci%16*16, sc//12*256+ci//16*16
        chunk = bytearray(original[pointer])
        for tile in range(256):
            if ocean_mask[(y+tile//16)*3072+x+tile%16]:
                chunk[tile*2:tile*2+2] = water
        chunk = bytes(chunk)
        if chunk != original[pointer]:
            changed += 1
        if chunk not in indices:
            if len(pool) >= 65536:
                raise ValueError('Native unsigned16 terrain pool exhausted')
            indices[chunk] = len(pool)
            pool.append(chunk)
        struct.pack_into('<H', output, index*2, indices[chunk])
    result = {'u7chunks':b''.join(pool), 'u7map':bytes(output), 'map01/u7map':map_data}
    report = {'original_templates':len(original), 'derived_templates':len(pool)-len(original),
              'total_templates':len(pool), 'native_capacity':65536, 'changed_map00_chunks':changed,
              'ocean_cells':sum(ocean_mask), 'ocean_reference_xy':list(source_xy),
              'ocean_native_shape_frame_word':int.from_bytes(water,'little'),
              'complete_map01_pointer_bytes_unchanged':result['map01/u7map']==map_data,
              'original_template_bytes_unchanged':result['u7chunks'][:len(chunk_data)]==chunk_data,
              'outputs':{name:hashlib.sha256(data).hexdigest() for name,data in result.items()}}
    return result, report


def partition_ifix(data, source_name, owners):
    """Preserve source member/order/XYZ and select complete original IFIX records."""
    members = read_flex(data)
    if len(members) != 256:
        raise ValueError('Expected256 original IFIX chunk members')
    outputs = [[bytearray() for _ in members] for _ in range(2)]
    counts = [0,0]
    for chunk, member in enumerate(members):
        if len(member) % 4:
            raise ValueError('Non-original IFIX record encoding')
        offset, _ = struct.unpack_from('<II', data, 128 + chunk*8)
        for position in range(0,len(member),4):
            identity = f'{source_name}:{offset+position:06X}'
            owner = owners[identity]
            if owner not in (0,1):
                raise ValueError('Unassigned IFIX source record')
            outputs[owner][chunk].extend(member[position:position+4])
            counts[owner] += 1
    return [write_flex([bytes(x) for x in row],data[:128]) for row in outputs], counts
