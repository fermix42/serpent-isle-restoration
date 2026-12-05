"""Extract technical destination facts from original SI helper84E, without bytecode.

Recognizes its explicit NPC/scene comparison and immediate XYZ return pattern.
This table is authored placement data, not actor state or a complete resource.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import struct

from audit_spatial_intrinsics import read_functions


def extract(payload, descriptors):
    rows = []
    for fid,_,_,_,ops in read_functions(payload, descriptors):
        if fid != 0x84E:
            continue
        npc = None
        scenes = []
        for i,(offset,opcode,data) in enumerate(ops):
            if opcode == 0x22 and i >= 2:
                _,a,ad = ops[i-2]
                _,b,bd = ops[i-1]
                if a == 0x21 and b == 0x1F:
                    local = struct.unpack('<H',ad)[0]
                    value = struct.unpack('<h',bd)[0]
                    if local == 1 and value < 0:
                        npc = -value
                        scenes = []
                    elif local == 0:
                        scenes.append(value)
            if opcode == 0x1E and struct.unpack('<H',data)[0] == 3:
                previous = ops[i-3:i]
                if npc is None or len(previous) != 3 or any(op != 0x1F for _,op,_ in previous) or ops[i+1][1] != 0x2D:
                    raise ValueError('Unexpected84E return pattern')
                rows.append({'label':f'npc{npc}_'+('_or_'.join(map(str,scenes)) if scenes else 'fallback'),
                             'npc_number':npc,'scene_values':list(scenes),
                             'selection':'EXPLICIT_SCENE_MATCH' if scenes else 'OTHER_SCENE_FALLBACK',
                             'xyz':list(reversed([struct.unpack('<h',arg)[0] for _,_,arg in previous])),
                             'source_assignment_offset':format(offset,'03X')})
                scenes = []
    if len(rows) != 81 or len({r['npc_number'] for r in rows}) != 9:
        raise ValueError('Unexpected84E table coverage')
    return rows


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--engine-source',type=Path,required=True)
    p.add_argument('--usecode',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    args = p.parse_args()
    text = (args.engine_source/'tools/uctools.h').read_text()
    pattern = r'opcode_desc\{\s*(nullptr|"[^"]*")\s*,\s*(\d+),[^\n]*?\}\s*,?\s*//\s*([0-9a-fA-F]{2})\b'
    descriptors = {int(c,16):(None if n=='nullptr' else n[1:-1],int(s)) for n,s,c in re.findall(pattern,text)}
    payload = args.usecode.read_bytes()
    rows = extract(payload,descriptors)
    result = {'schema_version':1,'source_sha256':hashlib.sha256(payload).hexdigest(),
              'scope':'Authored84E NPC/scene XYZ returns; not live NPC positions or approved map ownership',
              'unsupported_npc_return':0,
              'consumers':['400:7FE','4CF:449','7AB:07F','7DE:0D0'],
              'destinations':rows}
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'rows':len(rows),'npcs':sorted({r['npc_number'] for r in rows})}))


if __name__ == '__main__':
    main()
