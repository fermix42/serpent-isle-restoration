"""Read emitted native classifier tree back against every approved policy cell."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import struct
from native_usecode import descriptors,instructions,intrinsic_ids,read_functions,SHORT_JUMPS,LONG_JUMPS


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ['engine-source','usecode','private-selectors','first','second']:p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();load=lambda d:json.loads((d/'movement-component.json').read_text())
    report=load(a.first);other=load(a.second);raw=a.usecode.read_bytes();full=(a.first/'usecode').read_bytes();patch=(a.first/'usecode-patch').read_bytes()
    source={f.id:f for f in read_functions(raw)};output={f.id:f for f in read_functions(full)};selected={f.id:f for f in read_functions(patch)}
    desc=descriptors(a.engine_source);ids=intrinsic_ids(a.engine_source);checks=[]
    def check(name,ok):checks.append({'check':name,'pass':bool(ok)})
    check('two fresh complete resources reports and sparse patches identical',full==(a.second/'usecode').read_bytes() and patch==(a.second/'usecode-patch').read_bytes() and report==other)
    check('actual source and output digests match manifest',hashlib.sha256(raw).hexdigest()==report['input_sha256'] and hashlib.sha256(full).hexdigest()==report['output_sha256'] and hashlib.sha256(patch).hexdigest()==report['patch_sha256'])
    changed={int(r['function'],16):r for r in report['function_relocation']}
    check('all1237 original functions plus eight new functions read natively',len(source)==1237 and set(source)<=set(output) and len(output)==1245)
    check('original strings and external tables remain byte-identical',all(f.data==output[i].data and f.externs==output[i].externs for i,f in source.items()))
    check('only declared9AC and993 map arguments added',all(output[i].args==f.args+(1 if i in [0x9ac,0x993] else 0) for i,f in source.items()))
    check('only declared appended locals added',all(output[i].locals==f.locals+changed.get(i,{}).get('extra_locals',0) for i,f in source.items()))
    check('all unselected functions unchanged',all(f.encode()==output[i].encode() for i,f in source.items() if i not in changed))
    expected={i for i,f in output.items() if i not in source or f.encode()!=source[i].encode()}
    check('ordinary sparse patch contains exactly changed and new functions',set(selected)==expected and all(selected[i].encode()==output[i].encode() for i in selected))
    check('accepted native calendar-light and quiz overrides are not shadowed',all(int(fid,16) not in selected for fid in report['native_builtin_overrides_preserved']) and set(report['native_builtin_overrides_preserved'])=={'950','98C'})
    check('dormant8F2 and legacy packed decoder8F7 remain identical',all(source[i].encode()==output[i].encode() for i in [0x8f2,0x8f7]))
    def counts(fs):return Counter((int.from_bytes(d[:2],'little'),d[2],op) for f in fs.values() for off,op,d in instructions(f.code,desc) if op in [0x38,0x39])
    before=counts(source);after=counts(output);wanted=before.copy()
    scene=report.get('scene_queries') or {}
    for name in ['get_container','get_map_num']:wanted[(ids[name],1,0x38)]+=report['paired_capture_sites']+scene.get('entry_owner_captures',0)
    wanted[(ids['get_array_size'],1,0x38)]+=scene.get('placement_size_guards',0)
    for sid in scene.get('mapped_query_sites',[]):
        fid,off=(int(v,16) for v in sid.split(':'));op,data=next((op,d) for pos,op,d in instructions(source[fid].code,desc) if pos==off)
        wanted[(ids['find_nearby'],4,op)]-=1;wanted[(ids['find_nearby'],5,op)]+=1
    schedule_sites=report['shared_helper_closure']['mapped_schedule_sites']+((report.get('runtime_schedules') or {}).get('mapped_schedule_sites',[]))
    for sid in schedule_sites:
        fid,off=(int(v,16) for v in sid.split(':'));op,data=next((op,d) for pos,op,d in instructions(source[fid].code,desc) if pos==off)
        wanted[(ids['set_new_schedules'],4,op)]-=1;wanted[(ids['set_new_schedules'],6,op)]+=1
    check('original intrinsic calls retained with declared owner captures and schedule arities',after==wanted)
    valid=True;edges=0
    for f in output.values():
        ops=instructions(f.code,desc);bounds={off for off,_,_ in ops}|{len(f.code)}
        for off,op,data in ops:
            if desc[op][2] not in SHORT_JUMPS|LONG_JUMPS:continue
            width=2 if desc[op][2] in SHORT_JUMPS else 4;target=off+1+len(data)+int.from_bytes(data[-width:],'little',signed=True)
            valid &= target in bounds;edges+=1
    check('every emitted native branch targets a valid instruction boundary',valid)
    policy=output[int(report['classifier']['policy_function'],16)];code=policy.code
    ocean=(a.private_selectors/'future-ocean-recovery-candidates.bin').read_bytes();area=selected_area=leaf_count=nodes=0
    def visit(pc,x,y,w,h):
        nonlocal area,selected_area,leaf_count,nodes
        if code[pc]==0x1f and code[pc+3]==0x2d:
            value=int.from_bytes(code[pc+1:pc+3],'little',signed=True)
            if value not in [0,1]:raise ValueError('Unexpected classifier policy leaf')
            expected=bytes([value])*w
            if any(ocean[row*3072+x:row*3072+x+w]!=expected for row in range(y,y+h)):raise ValueError('Compiled policy differs from accepted geographic stencil')
            area+=w*h;selected_area+=value*w*h;leaf_count+=1;return pc+4
        if code[pc]!=0x21 or code[pc+3]!=0x1f or code[pc+6:pc+8]!=b'\x17\x85':raise ValueError('Unexpected native policy node')
        axis=int.from_bytes(code[pc+1:pc+3],'little');mid=int.from_bytes(code[pc+4:pc+6],'little',signed=True);right=pc+12+int.from_bytes(code[pc+8:pc+12],'little',signed=True);nodes+=1
        if axis==1 and x<mid<x+w:left=(x,y,mid-x,h);rest=(mid,y,x+w-mid,h)
        elif axis==2 and y<mid<y+h:left=(x,y,w,mid-y);rest=(x,mid,w,y+h-mid)
        else:raise ValueError('Policy branch escapes its geometric domain')
        if visit(pc+12,*left)!=right:raise ValueError('Policy native branch offset changed a subtree')
        return visit(right,*rest)
    end=visit(report['classifier']['policy_root_offset'],0,0,3072,3072)
    check('all9437184 emitted policy cells exactly match accepted stencil',area==3072*3072 and selected_area==3000606 and end==len(code))
    check('policy is an ordinary bounded native extended function',policy.extended and policy.args==1 and policy.locals==2 and nodes==report['classifier']['policy_nodes'] and leaf_count==report['classifier']['policy_leaves'])
    check('all263 movement sites accounted and classifier callers closed',report['applied_sites']==261 and report['preserved_dormant_sites']==2 and not report['unresolved_sites'] and len(report['classifier']['direct_callers'])==4 and report['classifier']['wrapper994_callers_unchanged']==90)
    check('output remains incomplete and uninstalled',not report['installable_candidate'] and (a.first/'.incomplete').exists())
    result={'pass':all(c['pass'] for c in checks),'scope':'Native classifier/policy/sparse-patch structural reconciliation; not campaign qualification','checks':checks,'validated_policy_cells':area,'selected_policy_cells':selected_area,'policy_native_bytes':len(code),'native_branch_edges':edges,'original_functions':len(source),'sparse_patch_functions':len(selected),'full_resource_sha256':report['output_sha256'],'sparse_patch_sha256':report['patch_sha256']}
    print(json.dumps(result,indent=2));return int(not result['pass'])


if __name__=='__main__':raise SystemExit(main())
