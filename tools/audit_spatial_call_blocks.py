"""Verify local constant argument blocks without clearing function diagnostics.

Only three immediate schedule/Y/X pushes and one simple actor push directly
before a9AC call qualify. Reject jumps entering the middle of that block.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import struct

from audit_spatial_intrinsics import read_functions


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--engine-source',type=Path,required=True)
    p.add_argument('--usecode',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    args = p.parse_args()
    text = (args.engine_source/'tools/uctools.h').read_text()
    pattern = r'opcode_desc\{\s*(nullptr|"[^"]*")\s*,\s*(\d+),\s*(\w+),\s*\d+,\s*\d+\s*\}\s*,?\s*//\s*([0-9a-fA-F]{2})\b'
    descriptors = {int(c,16):(None if n=='nullptr' else n[1:-1],int(s),k) for n,s,k,c in re.findall(pattern,text)}
    kinds = {'op_relative_jump','op_unconditional_jump','op_argnum_reljump','op_immed_and_relative_jump','op_sloop'}
    jumps = {op for op,d in descriptors.items() if d[2] in kinds}
    if not jumps:
        raise ValueError('Missing native jump descriptors')
    payload = args.usecode.read_bytes()
    functions = {fid:ops for fid,_,_,_,ops in read_functions(payload,{op:d[:2] for op,d in descriptors.items()})}
    root = Path(__file__).resolve().parents[1]
    caller_index = json.loads((root/'inventory/spatial-helper-callers.json').read_text())
    if caller_index['source_sha256'] != hashlib.sha256(payload).hexdigest():
        raise ValueError('Caller index source mismatch')
    targets = {fid:{off+1+len(data)+struct.unpack_from('<h',data,len(data)-2)[0]
                    for off,op,data in ops if op in jumps} for fid,ops in functions.items()}
    def immediate(op,data):
        return struct.unpack('<h',data)[0] if op==0x1F else data[0] if op==0x44 else None
    rows = []
    for call in caller_index['calls']:
        if call['callee'] != '9AC':
            continue
        fid,offset = [int(v,16) for v in call['id'].split(':')]
        ops = functions[fid]
        index = next(i for i,r in enumerate(ops) if r[0]==offset)
        block = ops[index-4:index] if index>=4 else []
        values = [immediate(op,data) for _,op,data in block[:3]]
        simple = len(block)==4 and all(v is not None for v in values) and block[3][1] in (0x1F,0x44,0x21,0x3E)
        interior = sorted(t for t in targets[fid] if block and block[0][0] < t <= offset)
        verified = simple and not interior
        rows.append({'caller':call['id'],'status':'VERIFIED_LOCAL_ARGUMENT_PREFIX' if verified else 'NOT_VERIFIED_BY_LOCAL_PUSH_BLOCK',
                     'schedule_y_x':values if verified else None,
                     'actor_argument_kind':descriptors[block[3][1]][0] if verified else None,
                     'interior_jump_targets':[format(t,'03X') for t in interior],
                     'function_analysis_diagnostics_retained':call['analysis_diagnostics']})
    result = {'schema_version':1,'source_sha256':hashlib.sha256(payload).hexdigest(),
              'caller_index_semantic_sha256':hashlib.sha256(json.dumps(caller_index,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
              'scope':'Independent local9AC argument prefix proof; not function control/quest/schedule or native arrival closure',
              'relative_jump_opcodes_checked':len(jumps),
              'counts':dict(Counter(r['status'] for r in rows)),'calls':rows}
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result['counts']))


if __name__ == '__main__':
    main()
