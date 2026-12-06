"""Index original callers of the remaining spatial-argument movement helpers.

Conservative intraprocedural provenance is discovery, not caller-domain closure.
No original instruction streams, dialogue or resource payloads are emitted.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import struct

from audit_computed_origins import inspect_function, word
from audit_spatial_intrinsics import read_functions

TARGETS = {0x85D:['85D:057'],0x8F2:['8F2:075','8F2:09F'],
           0x9AC:['9AC:0A3'],0x9B6:['9B6:0B6']}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--engine-source',type=Path,required=True)
    p.add_argument('--usecode',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--classifier-callers',action='store_true',
                   help='Index993 authored-position and994 Avatar-wrapper callers instead of movement helpers')
    args = p.parse_args()
    targets = {0x993:[],0x994:[]} if args.classifier_callers else TARGETS
    text = (args.engine_source/'tools/uctools.h').read_text()
    pattern = r'opcode_desc\{\s*(nullptr|"[^"]*")\s*,\s*(\d+),\s*(\w+),\s*(\d+),\s*(\d+)\s*\}\s*,?\s*//\s*([0-9a-fA-F]{2})\b'
    descriptors = {int(c,16):(None if n=='nullptr' else n[1:-1],int(s),k,int(a),int(b)) for n,s,k,a,b,c in re.findall(pattern,text)}
    names = {int(i,16):n for n,i in re.findall(r'USECODE_INTRINSIC_PTR\((\w+)\),?\s*//\s*0x([0-9a-fA-F]+)',(args.engine_source/'usecode/siintrinsics.h').read_text())}
    payload = args.usecode.read_bytes()
    program = {}
    for fid,start,argc,lc,ops in read_functions(payload,{k:v[:2] for k,v in descriptors.items()}):
        header = start+6+word(payload[start+4:])
        count = word(payload[header+4:])
        program[fid] = {'args':argc,'locals':lc,'ops':ops,
                        'externs':list(struct.unpack_from('<'+'H'*count,payload,header+6)),
                        'returns':any(op in (0x2D,0x32) for _,op,_ in ops)}
    candidates = []
    literal_refs = []
    for fid,fn in program.items():
        for off,op,data in fn['ops']:
            target = fn['externs'][word(data)] if op==0x24 else word(data) if op==0x47 else None
            if target in targets:
                candidates.append((fid,off,target))
            if op==0x1F and word(data) in targets:
                literal_refs.append({'id':f'{fid:03X}:{off:03X}','value':f'{word(data):03X}',
                                     'status':'LITERAL_REFERENCE_CANDIDATE; MAY_BE_NON_FUNCTION_DATA'})
    analyses = {}
    for fid in sorted({fid for fid,_,_ in candidates}):
        observed = {}
        try:
            _,_,issues = inspect_function(fid,program[fid],program,descriptors,names,
                                           track_constants=True,external_observations=observed)
        except ValueError as exc:
            issues = ['UNSUPPORTED_ANALYSIS: '+str(exc)]
        analyses[fid] = observed,issues
    rows = []
    for fid,off,target in candidates:
        sid = f'{fid:03X}:{off:03X}'
        observed,issues = analyses[fid]
        values = observed.get(sid,{}).get('arguments_local_order')
        rows.append({'id':sid,'callee':f'{target:03X}','movement_sites':targets[target],
                     'arguments_local_order':values,'analysis_diagnostics':issues,
                     'status':'CONSERVATIVE_CALLER_CANDIDATE; NOT_ARGUMENT_OR_MAP_CLOSURE'})
    result = {'schema_version':1,'source_sha256':hashlib.sha256(payload).hexdigest(),
              'scope':'All syntactic original direct calls/calle to993/994 geographic classifiers; not full caller semantic closure' if args.classifier_callers else 'All syntactic original direct calls/calle to four spatial helpers; five movement sites',
              'argument_order_source':'usecode/ucinternal.cc call_function stores popped args into locals[num_args-i-1]',
              'limits':['Origin atoms are unions, not concrete evaluated scalar/array values',
                        'Direct-call coverage does not establish dynamic/scheduled entry completeness',
                        'Literal references are discovery candidates, not proven callbacks',
                        'Caller branches, aliases, helper effects and diagnostics require review'],
              'counts':{'direct_calls':len(rows),'caller_functions':len(analyses),
                        'callees':dict(Counter(r['callee'] for r in rows)),
                        'functions_with_diagnostics':sum(bool(v[1]) for v in analyses.values()),
                        'literal_reference_candidates':len(literal_refs)},
              'calls':rows,'literal_references':literal_refs}
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result['counts']))


if __name__ == '__main__':
    main()
