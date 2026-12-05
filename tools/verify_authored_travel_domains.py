"""Verify curated authored tables against original immediate array assignments.

Non-immediate authored domains remain explicit manual source reviews. No original
instructions, resource payloads or dialogue are emitted.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import struct

from audit_spatial_intrinsics import read_functions


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--engine-source', type=Path, required=True)
    p.add_argument('--usecode', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    text = (args.engine_source/'tools/uctools.h').read_text()
    pattern = r'opcode_desc\{\s*(nullptr|"[^"]*")\s*,\s*(\d+),[^\n]*?\}\s*,?\s*//\s*([0-9a-fA-F]{2})\b'
    descriptors = {int(c,16):(None if n=='nullptr' else n[1:-1],int(s))
                   for n,s,c in re.findall(pattern,text)}
    payload = args.usecode.read_bytes()
    functions = {fid:ops for fid,_,_,_,ops in read_functions(payload,descriptors)}
    found = []
    for fid,ops in functions.items():
        if fid != 0x7E0:
            continue
        for i,(offset,opcode,data) in enumerate(ops):
            if opcode != 0x1E or struct.unpack('<H',data)[0] != 3 or i < 3 or i+1 >= len(ops):
                continue
            prior,following = ops[i-3:i],ops[i+1]
            if all(op == 0x1F for _,op,_ in prior) and following[1] == 0x12 and struct.unpack('<H',following[2])[0] == 5:
                found.append({'xyz':list(reversed([struct.unpack('<h',arg)[0] for _,_,arg in prior])),
                              'source_assignment_offset':format(offset,'03X')})
    root = Path(__file__).resolve().parents[1]
    policy = json.loads((root/'inventory/computed-authored-destination-domains.json').read_text())
    domain = next(d for d in policy['domains'] if d['site']=='7E0:2EA')
    expected = [{k:r[k] for k in ('xyz','source_assignment_offset')} for r in domain['destinations']]
    domains = {d['site']:d for d in policy['domains']}
    def arrays_for(fid, local, only_offsets=None):
        arrays = []
        ops = functions[fid]
        for i,(offset,op,data) in enumerate(ops):
            if op != 0x1E or i+1 >= len(ops) or (only_offsets is not None and offset not in only_offsets):
                continue
            count = struct.unpack('<H',data)[0]
            following = ops[i+1]
            if count <= 0 or i < count or following[1] != 0x12 or struct.unpack('<H',following[2])[0] != local:
                continue
            previous = ops[i-count:i]
            if all(op == 0x1F for _,op,_ in previous):
                arrays.append(list(reversed([struct.unpack('<h',arg)[0] for _,_,arg in previous])))
        return arrays
    verified = []
    singles = {'732:015':0,'8CD:01D':0,'8CE:01F':0,
               '9B5:057':2,'9B5:08A':3,'9B5:127':6,'9B5:14A':7,
               '109:14F':2,'207:159':6,'60A:09D':0,'60C:20B':16,'6D7:0FF':4,
               '6D9:153':3,'6DC:309':0,'6DB:1A9':3,'887:11B':5,'92A:171':1,
               '437:18A':10,'6B3:309':16,'7B3:19D':5,'7DF:02E':0,'8CC:16B':6}
    for site,local in singles.items():
        actual = arrays_for(int(site.split(':')[0],16),local,{0x24} if site=='7DF:02E' else None)
        wanted = [d['xyz'] for d in domains[site]['destinations']]
        verified.append({'site':site,'pass':actual==wanted,'assignments':len(actual)})
    for site,base,xlocal,ylocal in [('400:729',2,19,20),('4CF:3BE',12,13,14),('60C:1A0',3,4,5)]:
        fid = int(site.split(':')[0],16)
        bases,xarrays,yarrays = arrays_for(fid,base),arrays_for(fid,xlocal),arrays_for(fid,ylocal)
        actual = []
        if len(bases)==len(xarrays)==len(yarrays)==1 and len(bases[0])==3 and len(xarrays[0])==len(yarrays[0])==9:
            x,y,z = bases[0]
            actual = [[x+dx,y+dy,z] for dx,dy in zip(xarrays[0],yarrays[0])]
        verified.append({'site':site,'pass':len(actual)==9 and actual==[d['xyz'] for d in domains[site]['destinations']], 'assignments':len(actual)})
    xs,ys = arrays_for(0x7DC,5),arrays_for(0x7DC,6)
    staging = [[x,y,0] for x,y in zip(xs[0],ys[0])] if len(xs)==len(ys)==1 else []
    verified.append({'site':'7DC:10A','pass':len(staging)==8 and staging==[d['xyz'] for d in domains['7DC:10A']['destinations']],
                     'assignments':len(staging)})
    trial = {off:(op,data) for off,op,data in functions[0x437]}
    def word_at(off,op,value):
        actual,data = trial[off]
        return actual==op and struct.unpack('<H',data)[0]==value
    trial_pass = all(word_at(off,op,value) for off,op,value in [
        (0xE9,0x1F,0),(0xEC,0x12,11),(0x141,0x1F,1777),
        (0x144,0x21,11),(0x147,0x1F,2),(0x16D,0x21,11),
        (0x170,0x1F,2),(0x174,0x12,11)]) and all(
            descriptors[trial[off][0]][0]==name for off,name in [(0x14A,'mul'),(0x14B,'add'),(0x173,'add')])
    result = {'schema_version':1,'scope':'7E0 local5 table plus26 additional immediate-array domains; not branch/index feasibility or final map binding',
              'source_sha256':hashlib.sha256(payload).hexdigest(),
              'domain_policy_semantic_sha256':hashlib.sha256(json.dumps(policy,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
              'expected_assignments':len(expected),'observed_assignments':len(found),
              'additional_immediate_domains':verified,
              'trial_counter_derivation':{'site':'437:155','initial_counter':0,'counter_step':2,
                                          'y_counter_multiplier':2,'y_step_per_iteration':4,'source_pattern_pass':trial_pass},
              'pass':found==expected and len(found)==19 and all(r['pass'] for r in verified) and trial_pass,
              'other_domains':'625/8BF/8FA/7DF remain manual source reviews; immediate arrays do not prove branch or index feasibility'}
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))
    return 0 if result['pass'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
