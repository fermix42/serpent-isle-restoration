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
               '437:18A':10,'6B3:309':16,'7B3:19D':5,'7DF:02E':0,'8CC:16B':6,
               '7DF:4A6':0,'7DF:50A':0}
    for site,local in singles.items():
        offsets = {'7DF:02E':{0x24},'7DF:4A6':{0x2E9},'7DF:50A':{0x21B,0x236,0x26D,0x298,0x2B3,0x2CE,0x2E9,0x304,0x32C,0x347,0x362,0x477}}
        actual = arrays_for(int(site.split(':')[0],16),local,offsets.get(site))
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
    jitter = {off:(op,data) for off,op,data in functions[0x6B3]}
    jitter_pass = all(jitter[off][0]==op and struct.unpack('<H',jitter[off][1])[0]==(value & 65535)
                      for off,op,value in [(0x20F,0x1F,2),(0x212,0x1F,-2),(0x219,0x12,13),
                                          (0x21C,0x1F,2),(0x21F,0x1F,-2),(0x226,0x12,14),
                                          (0x229,0x1F,0),(0x22C,0x1F,1618),(0x22F,0x21,14),
                                          (0x233,0x1F,1460),(0x236,0x21,13),(0x23A,0x1E,3)])
    jitter_pass = jitter_pass and all(jitter[off][0]==0x38 and struct.unpack_from('<H',jitter[off][1])[0]==0x17
                                         and jitter[off][1][2]==2 for off in (0x215,0x222))
    jitter_pass = jitter_pass and all(descriptors[jitter[off][0]][0]=='add' for off in (0x232,0x239))
    jitter_points = [[1460+dx,1618+dy,0] for dx in range(-2,3) for dy in range(-2,3)]
    jitter_pass = jitter_pass and jitter_points==[d['xyz'] for d in domains['6B3:240']['destinations']]
    def matches(fid, words, mnemonics):
        indexed = {off:(op,data) for off,op,data in functions[fid]}
        return all(indexed[off][0]==op and struct.unpack('<H',indexed[off][1])[0]==(value & 65535)
                   for off,op,value in words) and all(descriptors[indexed[off][0]][0]==name for off,name in mnemonics)
    roster = arrays_for(0x98D,0)
    roster_ok = len(roster)==1 and len(roster[0])==len(set(roster[0]))==11 and {-28,-26,-168}<=set(roster[0])
    party_limit = int(re.search(r'#define\s+EXULT_PARTY_MAX\s+(\d+)',(args.engine_source/'party.h').read_text()).group(1))
    linear_patterns = {
        '1C7:BF9':roster_ok and matches(0x1C7,[(0xBC0,0x1F,0),(0xBC3,0x12,24),(0xBE6,0x1F,0),
                                            (0xBE9,0x1F,1866),(0xBEC,0x21,24),(0xBF0,0x1F,2360),
                                            (0xBF3,0x1E,3),(0xC1D,0x21,24),(0xC20,0x1F,2),(0xC24,0x12,24)],
                                           [(0xBEF,'add'),(0xC23,'add')]),
        '437:155':trial_pass and party_limit==8,
        '7F0:057':party_limit==8 and matches(0x7F0,[(0xE,0x1F,2357),(0x11,0x12,1),(0x4B,0x1F,1506),
                                                   (0x4E,0x21,1),(0x51,0x1E,2),(0x62,0x21,1),
                                                   (0x65,0x1F,2),(0x69,0x12,1)],[(0x68,'add')]),
        '759:0DC':matches(0x759,[(0x77,0x1F,0),(0x7A,0x12,4),(0xC9,0x1F,0),(0xCC,0x1F,1933),
                                (0xCF,0x1F,1520),(0xD2,0x21,4),(0xD6,0x1E,3),(0xE0,0x21,4),
                                (0xE3,0x1F,2),(0xE7,0x12,4)],[(0xD5,'add'),(0xE6,'add'),(0xEA,'jmp'),(0x1B4,'abrt')])}
    jump = next(data for off,_,data in functions[0x759] if off==0xEA)
    linear_patterns['759:0DC'] &= 0xEA+1+len(jump)+struct.unpack('<h',jump)[0]==0x155
    late_targets = []
    jump_kinds = {'op_relative_jump','op_unconditional_jump','op_argnum_reljump','op_immed_and_relative_jump','op_sloop'}
    # descriptors here contain only mnemonic/operand length; select the source
    # jump opcodes from the same authoritative descriptor table.
    full_pattern = r'opcode_desc\{\s*(?:nullptr|"[^"]*")\s*,\s*\d+,\s*(\w+),[^\n]*?\}\s*,?\s*//\s*([0-9a-fA-F]{2})\b'
    relative_ops = {int(code,16) for kind,code in re.findall(full_pattern,text) if kind in jump_kinds}
    if not relative_ops or next(op for off,op,_ in functions[0x759] if off==0xEA) not in relative_ops:
        raise ValueError('Missing authoritative relative-jump descriptors')
    for off,op,data in functions[0x759]:
        if off > 0xE7 and op in relative_ops:
            target = off+1+len(data)+struct.unpack_from('<h',data,len(data)-2)[0]
            if 0x7B <= target <= 0xDC:
                late_targets.append(format(target,'03X'))
    linear_patterns['759:0DC'] &= not late_targets
    point_sets = {'1C7:BF9':[[2360,1866+2*i,0] for i in range(8)],
                  '437:155':[[937,1777+4*i,6] for i in range(9)],
                  '7F0:057':[[2357+2*i,1506,0] for i in range(8)],
                  '759:0DC':[[1520,1933,0]]}
    linear_results = [{'site':site,'points':len(points),
                       'source_pattern_pass':linear_patterns[site],
                       'enumeration_pass':points==[d['xyz'] for d in domains[site]['destinations']]}
                      for site,points in point_sets.items()]
    scalar_call_points = []
    for target_offset in (0x208,0x263):
        ops = functions[0x4B5]
        index = next(i for i,(off,_,_) in enumerate(ops) if off==target_offset)
        previous = ops[index-2:index]
        if all(op==0x1F for _,op,_ in previous):
            y,x = [struct.unpack('<h',data)[0] for _,_,data in previous]
            scalar_call_points.append([x,y,0])
    helper_checks = [
        {'site':'85D:057','points':len(scalar_call_points),
         'source_assignment_pass':scalar_call_points==[d['xyz'] for d in domains['85D:057']['destinations']]},
        {'site':'9B6:0B6','points':6,
         'source_assignment_pass':arrays_for(0x207,2)+arrays_for(0x9B5,1)==[d['xyz'] for d in domains['9B6:0B6']['destinations']]}]
    random_caller_pass = matches(0x62F,[(0x8,0x1F,10),(0xB,0x1F,1),(0x12,0x12,0),
                                       (0x15,0x1F,10),(0x18,0x1F,1),(0x1F,0x12,1),
                                       (0x22,0x1F,2),(0x25,0x1F,1),(0x2C,0x1F,1),
                                       (0x33,0x1F,0),(0x36,0x21,1),(0x3A,0x12,1),
                                       (0x3D,0x1F,2743),(0x40,0x1F,2594),(0x43,0x1E,2),
                                       (0x46,0x12,2),(0x5A,0x21,1),(0x64,0x21,0)],
                                      [(0x2F,'cmpeq'),(0x39,'sub'),(0x5D,'add'),(0x67,'add')])
    indexed_random = {off:(op,data) for off,op,data in functions[0x62F]}
    random_caller_pass &= all(indexed_random[off][0]==0x38 and struct.unpack_from('<H',indexed_random[off][1])[0]==0x17
                              and indexed_random[off][1][2]==2 for off in (0xE,0x1B,0x28))
    random_points = [[2594+dx,2743+dy,0] for dx in range(1,11) for dy in list(range(-10,0))+list(range(1,11))]
    random_caller_pass &= random_points==[d['xyz'] for d in domains['9AC:0A3']['destinations'] if d['caller']=='62F:069']
    result = {'schema_version':1,'scope':'7E0 local5 table plus28 additional immediate-array domains and bounded random/linear formulas; not branch/index feasibility or final map binding',
              'source_sha256':hashlib.sha256(payload).hexdigest(),
              'domain_policy_semantic_sha256':hashlib.sha256(json.dumps(policy,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
              'expected_assignments':len(expected),'observed_assignments':len(found),
              'additional_immediate_domains':verified,
              'trial_counter_derivation':{'site':'437:155','initial_counter':0,'counter_step':2,
                                          'y_counter_multiplier':2,'y_step_per_iteration':4,'source_pattern_pass':trial_pass},
              'random_formula_derivation':{'site':'6B3:240','offset_range_inclusive':[-2,2],
                                           'points':len(jitter_points),'source_pattern_pass':jitter_pass,
                                           'native_range_contract':'Source-reviewed die_roll swaps reversed bounds and uses inclusive high-low+1',
                                           'native_intrinsics_sha256':hashlib.sha256((args.engine_source/'usecode/intrinsics.cc').read_bytes()).hexdigest()},
              'linear_formula_derivations':linear_results,
              '759_late_jump_targets_into_move_stage':late_targets,
              'relative_jump_opcodes_checked':len(relative_ops),
              'spatial_helper_caller_source_checks':helper_checks,
              'random_caller_derivation':{'caller':'62F:069','points':len(random_points),'source_pattern_pass':random_caller_pass},
              'linear_bound_review':'Original98D roster minus988 exclusions; native party count plus Avatar; explicit caller filters and759 forward jump reviewed separately from operand checks',
              'pass':found==expected and len(found)==19 and all(r['pass'] for r in verified) and trial_pass and jitter_pass
                     and all(r['source_pattern_pass'] and r['enumeration_pass'] for r in linear_results)
                     and all(r['source_assignment_pass'] for r in helper_checks) and random_caller_pass,
              'other_domains':'625/8BF/8FA/7DF remain manual source reviews; immediate arrays do not prove branch or index feasibility'}
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))
    return 0 if result['pass'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
