"""Bound direct literal-shape queries relevant to proposed scenery copies.

Conservative provenance is not an alias or immutability proof. Dynamic/wildcard
queries and diagnostics remain explicit. No original instructions are emitted.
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
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--engine-source',type=Path,required=True)
    p.add_argument('--usecode',type=Path,required=True)
    p.add_argument('--shapes',type=int,nargs='+',default=[])
    p.add_argument('--camera-targets',action='store_true')
    p.add_argument('--output',type=Path,required=True)
    a = p.parse_args()
    if not a.camera_targets and not a.shapes:
        p.error('--shapes is required unless --camera-targets is selected')
    text = (a.engine_source/'tools/uctools.h').read_text()
    pattern = r'opcode_desc\{\s*(nullptr|"[^"]*")\s*,\s*(\d+),\s*(\w+),\s*(\d+),\s*(\d+)\s*\}\s*,?\s*//\s*([0-9a-fA-F]{2})\b'
    desc = {int(c,16):(None if n=='nullptr' else n[1:-1],int(s),k,int(x),int(y)) for n,s,k,x,y,c in re.findall(pattern,text)}
    names = {int(i,16):n for n,i in re.findall(r'USECODE_INTRINSIC_PTR\((\w+)\),?\s*//\s*0x([0-9a-fA-F]+)',(a.engine_source/'usecode/siintrinsics.h').read_text())}
    data = a.usecode.read_bytes()
    program = {}
    for fid,start,argc,lc,ops in read_functions(data,{k:v[:2] for k,v in desc.items()}):
        header = start+6+word(data[start+4:]);count = word(data[header+4:])
        program[fid] = {'args':argc,'locals':lc,'ops':ops,'externs':list(struct.unpack_from('<'+'H'*count,data,header+6)),
                        'returns':any(op in (0x2D,0x32) for _,op,_ in ops)}
    wanted = {'set_camera'} if a.camera_targets else {'find_nearby','find_nearest','find_object'}
    rows = [];counts = Counter();diagnostics = {}
    for fid,fn in program.items():
        calls = [(off,names[word(arg)]) for off,op,arg in fn['ops'] if op in (0x38,0x39) and names[word(arg)] in wanted]
        if not calls:
            continue
        observed = {}
        try:
            _,_,issues = inspect_function(fid,fn,program,desc,names,observed,True)
        except ValueError as exc:
            issues = ['UNSUPPORTED_ANALYSIS: '+str(exc)]
        if issues:
            diagnostics[f'{fid:03X}'] = issues
        for off,name in calls:
            sid = f'{fid:03X}:{off:03X}'
            args = observed.get(sid,{}).get('arguments',[])
            if a.camera_targets:
                counts['CAMERA_TARGET'] += 1
                rows.append({'id':sid,'intrinsic':name,'target_origin_atoms':args[0] if args else ['UNRESOLVED_TARGET'],
                             'status':'TARGET_PROVENANCE_ONLY; MAP_AND_BRANCH_REVIEW_REQUIRED','function_diagnostics':issues})
                continue
            atoms = args[1] if len(args)>1 else ['UNRESOLVED_SHAPE']
            literals = {int(s.split(':')[1]) for s in atoms if s.startswith('LITERAL:')}
            only_literals = bool(atoms) and len(literals)==len(atoms)
            status = 'REVIEWED_SHAPE_LITERAL_CANDIDATE' if literals & set(a.shapes) else 'OTHER_POSITIVE_LITERAL_SHAPE' if only_literals and all(n>0 for n in literals) else 'DYNAMIC_WILDCARD_OR_UNRESOLVED'
            if status=='OTHER_POSITIVE_LITERAL_SHAPE' and issues:
                status = 'POSITIVE_LITERAL_WITH_FUNCTION_DIAGNOSTICS'
            counts[status] += 1
            if status!='OTHER_POSITIVE_LITERAL_SHAPE':
                rows.append({'id':sid,'intrinsic':name,'shape_origin_atoms':atoms,'status':status,'function_diagnostics':issues})
    result = {'schema_version':1,'source_sha256':hashlib.sha256(data).hexdigest(),'shapes':sorted(set(a.shapes)),
              'scope':'All syntactic original set_camera target origins; not final map or branch certification' if a.camera_targets else 'Direct shape-argument provenance for three query intrinsics only; not shape mutation, alias, branch or immutability proof',
              'counts':dict(counts),'functions_with_diagnostics':diagnostics,'review_candidates':rows}
    a.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'counts':dict(counts),'diagnostic_functions':len(diagnostics),'literal_candidates':[r['id'] for r in rows if r['status']=='REVIEWED_SHAPE_LITERAL_CANDIDATE']}))


if __name__ == '__main__':
    main()
