"""Preapply source-proven static SI fixes to relocated native initial IREG.

These reproduce official SI startup fixes, not new restoration gameplay rules.
Native nearby lookup ignores source Z: the second instrument is actually at lift2.
"""
from native_resources import read_flex, write_flex
from read_world_records import WorldRecords


def apply(archive, static):
    specs = {(35,1942,0,690,0): ('remove', 1),
             (35,1954,2,692,0): ('remove', 1),
             (60,1937,0,275,0): ('remove', 1),
             (406,2548,0,275,4): ('remove', 1),
             (2936,2726,0,787,5): ('move_lever', 1)}
    seen = {key: 0 for key in specs}
    outer = read_flex(archive)
    for index, member in enumerate(outer):
        if member[:13].split(b'\0')[0] != b'map01':
            continue
        payload = member[13:]
        inner = read_flex(payload)
        for i, m in enumerate(inner):
            name = m[:13].split(b'\0')[0].decode('ascii')
            if not name.startswith('u7ireg'):
                continue
            data = m[13:]
            parser = WorldRecords(static)
            parser.ireg_list(data, 0, int(name[6:], 16), name, None, None)
            changes = []
            for r in parser.records:
                if r['parent_id'] is not None:
                    continue
                key = (*r['world_xyz'], r['shape'], r['frame'])
                if key not in specs:
                    continue
                seen[key] += 1
                start, end = r['record_offset'], r['subtree_end']
                replacement = b''
                if specs[key][0] == 'move_lever':
                    if r['encoded_length'] != 6 or end-start != 7:
                        raise ValueError('Original Silver Seed lever format changed')
                    replacement = bytearray(data[start:end])
                    replacement[1:3] = bytes((2937 % 256, 2727 % 256))
                    replacement[5] = (replacement[5] & 15) | (2 << 4)
                changes.append((start, end, bytes(replacement)))
            for start, end, replacement in sorted(changes, reverse=True):
                data = data[:start]+replacement+data[end:]
            inner[i] = m[:13]+data
        outer[index] = member[:13]+write_flex(inner, payload[:128])
    if any(seen[key] != expected for key, (_, expected) in specs.items()):
        raise ValueError('Static native fixup source identity/count mismatch')
    return write_flex(outer, archive[:128]), {
        'removed_records': 4, 'moved_levers': 1,
        'second_instrument_original_lift': 2,
        'sources': ['gamemgr/sigame.cc', 'gamemap.cc']}
