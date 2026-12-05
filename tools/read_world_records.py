"""Read original SI IFIX/initial IREG records for local ownership analysis.

No map conversion or binary output is implemented. The complete decoded index is
a private research fixture: output inside this public checkout is refused except
under ignored local/. Terrain RLE and NPC.DAT identities are separate inputs.
Formats follow Exult gamemap.cc; extended Exult records are deliberately rejected.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import struct


def flex_entries(payload):
    if len(payload) < 128 or struct.unpack_from('<I', payload, 80)[0] != 0xFFFF1A00:
        raise ValueError('Not an original-format Flex archive')
    count = struct.unpack_from('<I', payload, 84)[0]
    if 128 + count * 8 > len(payload):
        raise ValueError('Invalid Flex table')
    result = []
    for i in range(count):
        offset, length = struct.unpack_from('<II', payload, 128 + 8*i)
        if length and (offset < 128 + count*8 or offset + length > len(payload)):
            raise ValueError('Invalid Flex entry')
        result.append((offset, length))
    return result


class WorldRecords:
    def __init__(self, static):
        self.static = static
        self.tfa = (static/'tfa.dat').read_bytes()
        self.records = []
        self.hashes = {'tfa.dat': hashlib.sha256(self.tfa).hexdigest()}
        self.specials = Counter()
        text = (static/'text.flx').read_bytes()
        self.hashes['text.flx'] = hashlib.sha256(text).hexdigest()
        self.names = [text[o:o+n].split(b'\0')[0].decode('latin1') if n else ''
                      for o, n in flex_entries(text)]

    def shape_fields(self, shape, frame):
        if shape * 3 + 3 > len(self.tfa):
            raise ValueError('Shape outside TFA')
        a, b, c = self.tfa[shape*3:shape*3+3]
        x, y = 1+(c & 7), 1+((c >> 3) & 7)
        if frame & 32:
            x, y = y, x
        return {'shape_class': b & 15, 'solid': bool(a & 8), 'height': a >> 5,
                'door_flag': bool(b & 32), 'dimensions_xy': [x, y],
                'name': self.names[shape] if shape < len(self.names) else ''}

    def add(self, source, offset, shape, frame, xyz, parent, root, extra):
        rid = f'{source}:{offset:06X}'
        record = {'id': rid, 'source': source, 'record_offset': offset,
                  'shape': shape, 'frame': frame, 'world_xyz': xyz,
                  'parent_id': parent, 'root_id': root or rid,
                  **self.shape_fields(shape, frame), **extra}
        self.records.append(record)
        return record

    def read_ifix(self):
        for sc in range(144):
            name = f'u7ifix{sc:02x}'
            data = (self.static/name).read_bytes()
            self.hashes[name] = hashlib.sha256(data).hexdigest()
            entries = flex_entries(data)
            if len(entries) != 256:
                raise ValueError('Original IFIX must have256 chunks')
            for chunk, (offset, length) in enumerate(entries):
                if length % 4:
                    raise ValueError('Non-original IFIX record size')
                cx, cy = (sc % 12)*16 + chunk % 16, (sc // 12)*16 + chunk // 16
                for pos in range(offset, offset + length, 4):
                    a, b, c, d = data[pos:pos+4]
                    self.add(name, pos, c + ((d & 3) << 8), d >> 2,
                             [cx*16+(a >> 4), cy*16+(a & 15), b & 15],
                             None, None, {'kind': 'IFIX', 'chunk_index': chunk,
                                          'encoded_length': 4, 'subtree_end': pos+4})

    def read_ireg(self):
        data = (self.static/'initgame.dat').read_bytes()
        self.hashes['initgame.dat'] = hashlib.sha256(data).hexdigest()
        members = {}
        for offset, length in flex_entries(data):
            if not length:
                continue
            if length < 13:
                raise ValueError('Truncated initial-game member')
            member = data[offset:offset+length]
            name = member[:13].split(b'\0')[0].decode('ascii')
            if re.fullmatch(r'u7ireg[0-9a-fA-F]{2}', name):
                if name.lower() in members:
                    raise ValueError('Duplicate IREG member')
                members[name.lower()] = member[13:]
        if len(members) != 144:
            raise ValueError('Expected144 initial IREG members')
        for name, payload in sorted(members.items()):
            sc = int(name[-2:], 16)
            final = self.ireg_list(payload, 0, sc, name, None, None)
            if final != len(payload):
                raise ValueError('IREG payload not consumed')

    def read_terrain_rle(self):
        shapes = (self.static/'shapes.vga').read_bytes()
        rle = []
        for offset, length in flex_entries(shapes):
            size = struct.unpack_from('<I', shapes, offset)[0] if length >= 8 else -1
            rle.append(size == length or (length % 2 == 0 and size == length-1))
        mapdata = (self.static/'u7map').read_bytes()
        chunks = (self.static/'u7chunks').read_bytes()
        if len(mapdata) != 144*256*2 or len(chunks) % 512:
            raise ValueError('Unsupported original map/chunk sizes')
        for name, data in [('shapes.vga', shapes), ('u7map', mapdata), ('u7chunks', chunks)]:
            self.hashes[name] = hashlib.sha256(data).hexdigest()
        cache = {}
        for sc in range(144):
            for local_chunk in range(256):
                pointer = (sc*256+local_chunk)*2
                template = struct.unpack_from('<H', mapdata, pointer)[0]
                if template*512+512 > len(chunks):
                    raise ValueError('Terrain template outside chunks')
                if template not in cache:
                    cells = []
                    for cell in range(256):
                        value = struct.unpack_from('<H', chunks, template*512+cell*2)[0]
                        shape, frame = value & 1023, (value >> 10) & 31
                        if rle[shape]:
                            cells.append((cell, shape, frame))
                    cache[template] = cells
                cx = (sc % 12)*16 + local_chunk % 16
                cy = (sc // 12)*16 + local_chunk // 16
                for cell, shape, frame in cache[template]:
                    x, y = cx*16+cell % 16, cy*16+cell // 16
                    self.add('TERRAIN', y*3072+x, shape, frame, [x, y, 0], None, None,
                             {'kind': 'TERRAIN_RLE', 'encoded_length': 2,
                              'record_offset_basis': 'world tile instance index, not archive offset',
                              'map_pointer_offset': pointer, 'terrain_chunk_index': template,
                              'terrain_cell_offset': template*512+cell*2})

    def ireg_list(self, data, pos, sc, source, parent, root, barge_members=False):
        last = None
        while pos < len(data):
            start = pos
            length = data[pos]
            pos += 1
            if length in (0, 1):
                if parent is not None:
                    return pos
                continue
            if length == 2:
                if pos+2 > len(data):
                    raise ValueError('Truncated readied index')
                pos += 2
                continue
            if length == 255:
                if pos >= len(data):
                    raise ValueError('Truncated special record')
                kind = data[pos]
                pos += 1
                if kind == 2:  # special-list end marker
                    self.specials[kind] += 1
                    continue
                if pos+2 > len(data):
                    raise ValueError('Truncated special length')
                size = struct.unpack_from('<H', data, pos)[0]
                pos += 2
                if pos+size > len(data) or last is None:
                    raise ValueError('Invalid/unattached special record')
                pos += size
                last.setdefault('special_metadata', []).append({'kind': kind, 'length': size})
                last['subtree_end'] = pos
                self.specials[kind] += 1
                continue
            if length not in (6, 10, 12, 13, 14, 18) or pos+length > len(data):
                raise ValueError(f'Unsupported/truncated original IREG length{length} at{source}:{start:X}')
            entry = data[pos:pos+length]
            pos += length
            shape, frame = entry[2] + ((entry[3] & 3) << 8), entry[3] >> 2
            category = self.shape_fields(shape, frame)['shape_class']
            egg = category == 7
            if egg and length not in (12, 14):
                raise ValueError('Invalid egg record length')
            zindex = 4 if length in (6, 10) else (10 if length == 13 else 9)
            world_parent = None if barge_members else parent
            xyz = [(sc % 12)*256+entry[0], (sc // 12)*256+entry[1], entry[zindex] >> 4] if world_parent is None else None
            extra = {'kind': 'IREG', 'encoded_length': length, 'subtree_end': pos,
                     'contained_gump_xy': list(entry[:2]) if world_parent else None}
            if barge_members:
                extra['barge_attachment_id'] = parent
                extra['coordinate_semantics'] = 'WORLD_OBJECT; native Barge_object::add returnsfalse for chunk insertion'
            if category == 9 and length == 12:
                extra['barge_dimensions_xy'] = list(entry[4:6])
                extra['barge_direction'] = (entry[7] >> 1) & 3
            if egg:
                extra.update({'egg_type': entry[4] & 15,
                              'egg_itype': entry[4]+256*entry[5],
                              'probability': entry[6], 'data1': entry[7]+256*entry[8],
                              'data2': entry[10]+256*entry[11],
                              'data3': entry[12]+256*entry[13] if length >= 14 else 0})
            else:
                extra['quality_encoded'] = entry[5] if length in (6, 10) else entry[7]
            record = self.add(source, start, shape, frame, xyz, world_parent,
                              None if barge_members else root, extra)
            if not egg and length in (12, 13):
                contains = entry[4]+256*entry[5]
                if category == 11:
                    contains = 0  # virtue-stone coordinates are not contents
                if contains:
                    pos = self.ireg_list(data, pos, sc, source, record['id'], record['root_id'],
                                         barge_members=(category == 9))
                    record['subtree_end'] = pos
            last = record
        if parent is not None:
            raise ValueError('Unterminated container list')
        return pos


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--static', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--include-terrain', action='store_true')
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    target = args.output.resolve()
    if target.is_relative_to(repo) and not target.is_relative_to(repo/'local'):
        raise ValueError('Complete record fixtures must stay outside public paths')
    index = WorldRecords(args.static)
    index.read_ifix()
    index.read_ireg()
    if args.include_terrain:
        index.read_terrain_rle()
    roots = [r for r in index.records if r['parent_id'] is None]
    counts = {'records': len(index.records), 'roots': len(roots),
              'kinds': dict(Counter(r['kind'] for r in index.records)),
              'ireg_lengths': dict(Counter(r['encoded_length'] for r in index.records if r['kind']=='IREG')),
              'eggs': sum('egg_type' in r for r in index.records),
              'teleports': sum(r.get('egg_type')==7 for r in index.records),
              'door_flag_roots': sum(r['door_flag'] for r in roots),
              'keys': sum(r['shape']==641 for r in index.records),
              'special_metadata': dict(index.specials)}
    counts['barge_world_members'] = sum('barge_attachment_id' in r for r in index.records)
    result = {'scope': 'PRIVATE_ORIGINAL_RECORD_FIXTURE; DO_NOT_COMMIT',
              'limitations': (['Terrain RLE is separate'] if not args.include_terrain else []) + ['NPC.DAT identity records are separate', 'Contained coordinates are not world coordinates; barge attachments are separate world objects', 'Barge assembly movement/gathering and attachment closure need separate ownership handling', 'TFA fields are raw original metadata; native supplemental shape metadata still requires reconciliation'],
              'source_sha256': index.hashes, 'counts': counts, 'records': index.records}
    target.write_text(json.dumps(result, separators=(',', ':'))+'\n', encoding='utf-8')
    print(json.dumps(counts))


if __name__ == '__main__':
    main()
