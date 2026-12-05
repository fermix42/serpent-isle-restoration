"""Index original quality consumers and conservative receiver/query provenance.

This is discovery, not an alias proof or complete interprocedural analysis.
No original instruction streams, strings or resource payloads are emitted.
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine-source', type=Path, required=True)
    parser.add_argument('--usecode', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    text = (args.engine_source/'tools/uctools.h').read_text()
    pattern = r'opcode_desc\{\s*(nullptr|"[^"]*")\s*,\s*(\d+),\s*(\w+),\s*(\d+),\s*(\d+)\s*\}\s*,?\s*//\s*([0-9a-fA-F]{2})\b'
    descriptors = {int(c,16):(None if n=='nullptr' else n[1:-1],int(s),k,int(p),int(q))
                   for n,s,k,p,q,c in re.findall(pattern,text)}
    names = {int(i,16):n for n,i in re.findall(r'USECODE_INTRINSIC_PTR\((\w+)\),?\s*//\s*0x([0-9a-fA-F]+)',(args.engine_source/'usecode/siintrinsics.h').read_text())}
    payload = args.usecode.read_bytes()
    program = {}
    for fid,start,argc,local_count,ops in read_functions(payload,{k:v[:2] for k,v in descriptors.items()}):
        header = start+6+word(payload[start+4:])
        count = word(payload[header+4:])
        program[fid] = {'args':argc,'locals':local_count,'ops':ops,
                        'externs':list(struct.unpack_from('<'+'H'*count,payload,header+6)),
                        'returns':any(op in (0x2D,0x32) for _,op,_ in ops)}
    quality_names = {'get_item_quality','set_item_quality'}
    functions = {fid for fid,fn in program.items() if any(op in (0x38,0x39) and names[word(data)] in quality_names for _,op,data in fn['ops'])}
    rows = []
    diagnostics = {}
    query_index = {}
    for fid in sorted(functions):
        observations = {}
        try:
            _,_,issues = inspect_function(fid,program[fid],program,descriptors,names,observations,True)
        except ValueError as exc:
            issues = ['UNSUPPORTED_ANALYSIS: '+str(exc)]
        if issues:
            diagnostics[f'{fid:03X}'] = issues
        # Keep all syntactic quality calls, even unreachable/unresolved ones.
        for offset,op,data in program[fid]['ops']:
            if op not in (0x38,0x39) or names[word(data)] not in quality_names:
                continue
            sid = f'{fid:03X}:{offset:03X}'
            observation = observations.get(sid)
            receiver = observation['arguments'][0] if observation and observation['arguments'] else ['UNRESOLVED_RECEIVER']
            queries = []
            for atom in receiver:
                if atom.startswith('OBJECT_QUERY:'):
                    parts = atom.split(':')
                    qid = ':'.join(parts[1:3])
                    queries.append(qid)
                    if qid in observations:
                        query_index[qid] = observations[qid]
            rows.append({'id':sid,'intrinsic':names[word(data)],'receiver_origin_atoms':receiver,
                         'receiver_query_sites':sorted(set(queries)),
                         'analysis_diagnostics':issues,
                         'status':'CONSERVATIVE_CANDIDATE; NOT_CONSUMER_CLOSURE'})
    result = {'schema_version':1,'source_sha256':hashlib.sha256(payload).hexdigest(),
              'scope':'Every syntactic original SI get/set_item_quality call; conservative intraprocedural receiver provenance. Query arguments are unioned origin atoms, not evaluated values.',
              'limitations':['No interprocedural receiver resolution or alias proof','No branch feasibility or frame-guard proof','Derived literal atoms do not establish exact query constants','Diagnostics require source review; unknown receivers cannot be dismissed','Object qualities used by authored helper comparisons or other engine operations need separate coverage'],
              'counts':{'functions':len(functions),'quality_sites':len(rows),'intrinsics':dict(Counter(r['intrinsic'] for r in rows)),'functions_with_diagnostics':len(diagnostics),'receiver_query_sites':len(query_index)},
              'sites':rows,'queries':query_index,'function_diagnostics':diagnostics}
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result['counts']))


if __name__ == '__main__':
    main()
