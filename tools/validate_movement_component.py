"""Independent existing-auditor readback and reconciliation of movement output."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import struct

from audit_spatial_intrinsics import read_functions
from native_usecode import descriptors,intrinsic_ids,SHORT_JUMPS,LONG_JUMPS


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ['engine-source','usecode','first','second']:p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();desc=descriptors(a.engine_source);simple={op:d[:2] for op,d in desc.items()};ids=intrinsic_ids(a.engine_source)
    original=a.usecode.read_bytes();first=(a.first/'usecode').read_bytes();second=(a.second/'usecode').read_bytes()
    report=json.loads((a.first/'movement-component.json').read_text());other=json.loads((a.second/'movement-component.json').read_text())
    source={f[0]:f for f in read_functions(original,simple)};output={f[0]:f for f in read_functions(first,simple)}
    checks=[]
    def check(name,ok):checks.append({'check':name,'pass':bool(ok)})
    check('two fresh output resources byte-identical',first==second)
    check('two fresh reconciliation reports identical',report==other)
    check('source fingerprint retained',report['input_sha256']==hashlib.sha256(original).hexdigest())
    check('emitted fingerprint matches actual resource',report['output_sha256']==hashlib.sha256(first).hexdigest())
    changed={int(r['function'],16):r for r in report['function_relocation']}
    shared=report.get('shared_helper_closure')
    check('all1237 original function IDs retained once with declared generated helpers',len(source)==1237 and set(source)<=set(output) and len(output)-len(source)==report['generated_functions']==(7 if shared else 5))
    def header(data,start):
        fid,size=struct.unpack_from('<HH',data,start);length=struct.unpack_from('<H',data,start+4)[0];end=start+4+size
        at=start+6+length;argc,local_count,externs=struct.unpack_from('<HHH',data,at)
        return data[start+6:at],argc,local_count,data[at+6:at+6+externs*2],data[start:end]
    data_ok=True;unchanged=True;locals_ok=True
    for fid,(_,start,argc,local_count,ops) in source.items():
        after=output[fid];before_header=header(original,start);after_header=header(first,after[1])
        data_ok &= all(before_header[i]==after_header[i] for i in [0,3])
        data_ok &= after_header[1]==before_header[1]+(1 if shared and fid==0x9ac else 0)
        locals_ok &= after[3]-local_count==changed.get(fid,{}).get('extra_locals',0)
        if fid not in changed:unchanged &= before_header[-1]==after_header[-1]
    check('original data/externs preserved and only declared9AC map argument added',data_ok)
    check('all unselected functions byte-identical',unchanged)
    check('only declared scratch and paired-map locals appended',locals_ok)
    def calls(functions):
        return Counter((int.from_bytes(data[:2],'little'),data[2],op) for *_,ops in functions.values() for off,op,data in ops if op in [0x38,0x39])
    before=calls(source);after=calls(output);expected=before.copy()
    expected[(ids['get_container'],1,0x38)]+=report['paired_capture_sites']
    expected[(ids['get_map_num'],1,0x38)]+=report['paired_capture_sites']
    if shared:
        for sid in shared['mapped_schedule_sites']:
            fid,off=(int(v,16) for v in sid.split(':'));op,data=next((op,data) for pos,op,data in source[fid][-1] if pos==off)
            expected[(ids['set_new_schedules'],4,op)]-=1;expected[(ids['set_new_schedules'],6,op)]+=1
    check('original intrinsic calls retained with declared owner captures and schedule map arities',after==expected)
    check('all263 original native move calls retained exactly once',sum(n for (i,argc,op),n in after.items() if i==ids['move_object'])==263)
    def external(functions):return Counter((fid,op,data.hex()) for fid,(_,start,argc,local_count,ops) in functions.items() for off,op,data in ops if op in [0x24,0x47])
    check('all original external calls and caller IDs retained',external(source)==external(output))
    valid=True;branch_count=0
    for _,_,_,_,ops in output.values():
        end=ops[-1][0]+1+len(ops[-1][2]) if ops else 0;boundaries={off for off,_,_ in ops}|{end}
        for off,op,data in ops:
            kind=desc[op][2]
            if kind not in SHORT_JUMPS|LONG_JUMPS:continue
            width=2 if kind in SHORT_JUMPS else 4
            valid &= off+1+len(data)+int.from_bytes(data[-width:],'little',signed=True) in boundaries;branch_count+=1
    check('every emitted native branch targets an instruction boundary',valid)
    check('all263 movement sites explicitly accounted with correct closure status',report['movement_sites']==263 and (report['applied_sites']==261 and report['preserved_dormant_sites']==2 and not report['unresolved_sites'] if shared else report['applied_sites']==257 and len(report['unresolved_sites'])==6))
    if shared:
        check('dormant8F2 and legacy packedXYZ decoder8F7 remain byte-identical',all(header(original,source[fid][1])[-1]==header(first,output[fid][1])[-1] for fid in [0x8f2,0x8f7]))
    check('output remains explicitly incomplete and uninstalled',not report['installable_candidate'] and (a.first/'.incomplete').is_file())
    result={'pass':all(c['pass'] for c in checks),'scope':'Movement component structural readback, not integrated candidate or campaign qualification','checks':checks,
            'original_functions':len(source),'emitted_functions':len(output),'emitted_branches':branch_count,'applied_movement_sites':report['applied_sites'],
            'unresolved_sites':[r['id'] for r in report['unresolved_sites']],'paired_capture_sites':report['paired_capture_sites'],'output_sha256':report['output_sha256']}
    print(json.dumps(result,indent=2));return int(not result['pass'])


if __name__=='__main__':raise SystemExit(main())
