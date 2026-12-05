"""Index control dependencies in selected mixed-map actor entry functions.

This is direct-entry coverage, not transitive control-flow or quest certification.
Only technical call identities/offsets are exported, never original bytecode.
"""
import argparse
import hashlib
import json
import re
import struct
from pathlib import Path

from audit_spatial_intrinsics import CATEGORIES, read_functions


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--engine-source', type=Path, required=True)
    p.add_argument('--usecode', type=Path, required=True)
    p.add_argument('--inventory', type=Path, required=True)
    p.add_argument('--bindings', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    a = p.parse_args()
    source = (a.engine_source/'tools/uctools.h').read_text()
    pattern = r'opcode_desc\{\s*(nullptr|"[^"]*")\s*,\s*(\d+),[^\n]*?\}\s*,?\s*//\s*([0-9a-fA-F]{2})\b'
    desc = {int(c,16):(None if n=='nullptr' else n[1:-1],int(s)) for n,s,c in re.findall(pattern,source)}
    names = {int(i,16):n for n,i in re.findall(r'USECODE_INTRINSIC_PTR\((\w+)\),?\s*//\s*0x([0-9a-fA-F]+)',(a.engine_source/'usecode/siintrinsics.h').read_text())}
    data = a.usecode.read_bytes()
    functions = {fid:(start,ops) for fid,start,argc,lc,ops in read_functions(data,desc)}
    inv = json.loads(a.inventory.read_text())
    bindings = json.loads(a.bindings.read_text())
    native_paths = ('actorio.cc','actors.h','usecode/ucinternal.cc')
    native = {p:(a.engine_source/p).read_text() for p in native_paths}
    if not all(s in native[p] for p,s in (
        ('actorio.cc','if (npc_num >= 0 && npc_num < 256)'),
        ('actorio.cc','usecode = 0x400 + npc_num;'),
        ('actors.h','return usecode == -1 ? Game_object::get_usecode() : usecode;'),
        ('usecode/ucinternal.cc','Usecode_function* fun = find_function(funcid);'))):
        raise ValueError('Native binding contracts changed; source review required')
    npcs = {n['id']:n for n in inv['npcs']}
    selected = set().union(*(CATEGORIES[k] for k in ('schedule','party_identity','world_mutation','pathing','stateful_travel','scheduled_scripts')))
    selected |= {'get_item_flag','set_item_flag','clear_item_flag'}
    rows = []
    replacements = []
    for fid,begin,end in ((0x403,0x32F,0x341),(0x428,0x167,0x179),
                          (0x428,0x285,0x297),(0x490,0x130,0x160)):
        stack = []
        ops = functions[fid][1]
        for off,op,arg in ops:
            if not begin <= off < end:
                continue
            name = desc[op][0]
            if name == 'pushi':
                stack.append(struct.unpack_from('<h',arg)[0])
            elif name == 'arrc':
                count = struct.unpack_from('<H',arg)[0]
                if len(stack)<count:
                    raise ValueError('Invalid literal array prefix')
                stack.append([stack.pop() for _ in range(count)])
            else:
                raise ValueError('Replacement prefix is not a literal push/array block')
        target = next((op,arg) for off,op,arg in ops if off==end)
        if target[0]!=0x39 or names[struct.unpack_from('<H',target[1])[0]]!='set_new_schedules' or target[1][2]!=4 or len(stack)!=4:
            raise ValueError('Replacement intrinsic contract changed')
        receiver,times,activities,xy = reversed(stack)
        times = times if isinstance(times,list) else [times]
        activities = activities if isinstance(activities,list) else [activities]
        if len(times)!=len(activities) or len(xy)!=2*len(times):
            raise ValueError('Replacement array pairing mismatch')
        replacements.append({'site':f'{fid:03X}:{end:03X}','prefix_start':f'{begin:03X}',
                             'receiver_npc':-receiver,'duties':[{'slot':t,'activity':act,'xyz':xy[i*2:i*2+2]+[0]} for i,(t,act) in enumerate(zip(times,activities))],
                             'scope':'LITERAL_OPERANDS_ONLY; BRANCH_REACHABILITY_AND_ELIGIBILITY_NOT_CERTIFIED'})
    for candidate in bindings['mixed_map_domain_candidates']:
        if candidate['unused_actor']:
            continue
        n = npcs[candidate['npc']]
        fid = int(n['function'],16)
        if not 0 <= n['id'] < 256 or fid != 0x400+n['id']:
            raise ValueError('Actor outside reviewed native binding rule')
        row = {'npc':n['id'],'entry_function':n['function'],'entry_present':fid in functions,'control_calls':[],
               'native_binding':'NPC_ID_BELOW256_FORCES_0x400_PLUS_ID; NO_SHAPE_FALLBACK_FOR_MISSING_FUNCTION',
               'scope':'DIRECT_ENTRY_ONLY; RECEIVERS_BRANCHES_TRANSITIVE_HELPERS_AND_RUNTIME_NOT_CERTIFIED'}
        if fid in functions:
            start,ops = functions[fid]
            header = start+6+struct.unpack_from('<H',data,start+4)[0]
            count = struct.unpack_from('<H',data,header+4)[0]
            externs = struct.unpack_from('<'+'H'*count,data,header+6)
            for off,op,arg in ops:
                if op in (0x38,0x39):
                    name = names[struct.unpack_from('<H',arg)[0]]
                    if name in selected:
                        row['control_calls'].append({'site':f'{fid:03X}:{off:03X}','intrinsic':name})
            row['direct_helpers'] = sorted({f'{externs[struct.unpack_from("<H",arg)[0]]:03X}' for off,op,arg in ops if op==0x24} | {f'{struct.unpack_from("<H",arg)[0]:03X}' for off,op,arg in ops if op==0x47})
        rows.append(row)
    out = {'schema_version':1,'source_sha256':hashlib.sha256(data).hexdigest(),
           'native_source_sha256':{p:hashlib.sha256((a.engine_source/p).read_bytes()).hexdigest() for p in native_paths},
           'inventory_sha256':hashlib.sha256(a.inventory.read_bytes()).hexdigest(),
           'bindings_semantic_sha256':hashlib.sha256(json.dumps(bindings,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
           'actors':rows,'selected_schedule_replacements':replacements}
    a.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'actors':len(rows),'missing_entries':[r['npc'] for r in rows if not r['entry_present']],
                      'control_calls':sum(len(r['control_calls']) for r in rows)}))


if __name__ == '__main__':
    main()
