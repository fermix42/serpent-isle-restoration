"""Convert original SI actors to conventional Exult initial-data semantics.

The original 117-byte headers contain reserved fields which Actor::read ignores
on first launch. A patch initgame is read as Exult data instead: normalize those
fields explicitly, rather than copying garbage into extended flags/map/shape.
Inventory subtrees remain byte-identical. No played save is an input.
"""
import struct

from read_world_records import WorldRecords


def convert(payload, static, owners):
    first, second = struct.unpack_from('<HH', payload)
    if first + second != len(owners):
        raise ValueError('Actor ownership count differs from native header')
    parser = WorldRecords(static)
    output = bytearray(payload[:4])
    pos = 4
    receipt = []
    for npc in range(first + second):
        start = pos
        original = payload[pos:pos+117]
        if len(original) != 117:
            raise ValueError('Truncated original actor header')
        header = bytearray(original)
        flags, used, rflags = (struct.unpack_from('<H', header, n)[0]
                               for n in (4, 14, 16))
        unused = npc > 0 and used == 0
        contents = bool(flags and not unused)
        struct.pack_into('<H', header, 4, int(contents))
        header[7] = owners[npc]
        # Original first-load semantics ignore dead/temporary reserved bits.
        struct.pack_into('<H', header, 16, rflags & ~0x8040)
        header[24] = (rflags >> 3) & 3  # charmed alignment default
        header[25:27] = b'\0\0'  # select original magic/temperature decoding
        struct.pack_into('<H', header, 29, npc)  # original default portrait
        original_types = struct.unpack_from('<H', original, 51)[0]
        struct.pack_into('<H', header, 51, (1 << 5) | ((~original_types) & (1 << 9)))
        header[64:79] = bytes(15)  # extended shapes, flags, lift, skin
        header[93] = 18  # original initial food default
        pos += 117
        if contents:
            pos = parser.ireg_list(payload, pos, header[6], 'npc.dat',
                                   f'actor:{npc}', f'actor:{npc}')
        output.extend(header)
        output.extend(payload[start+117:pos])
        receipt.append({'npc': npc, 'map': owners[npc], 'unused': unused,
                        'inventory_bytes': pos-start-117,
                        'changed_header_offsets': [i for i in range(117)
                                                   if header[i] != original[i]]})
    if pos != len(payload):
        raise ValueError('Unconsumed original actor bytes')
    return bytes(output), receipt
