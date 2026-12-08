"""Apply approved local movement bindings; incomplete until shared WP5 closure.

Original game data stays read-only. Full transformed Usecode stays local under
workspace test-output. This component does not authorize installing/launching an
incomplete campaign or count omitted helper/return work as complete.
"""
import argparse
from collections import Counter,defaultdict
import hashlib
import json
from pathlib import Path
import re

from native_usecode import Assembler,Function,array_set,descriptors,instructions,intrinsic,intrinsic_ids,local,pop,push,read_functions

ROOT=Path(__file__).resolve().parents[1]


def read(name):return json.loads((ROOT/name).read_text(encoding='utf-8'))
def digest(data):return hashlib.sha256(data).hexdigest()
def site_id(value):return tuple(int(v,16) for v in value.split(':'))


def owner_capture(original,ref,owner,map_slots,ids):
    block=Assembler();block.emit(pop(ref)+local(ref)+original)
    block.label('owner')
    block.emit(local(ref)+intrinsic(ids['get_container'],1)+pop(owner)+local(owner))
    block.jump(0x05,'done')
    block.emit(local(owner)+pop(ref));block.jump(0x06,'owner')
    block.label('done');block.emit(local(ref)+intrinsic(ids['get_map_num'],1)+pop(map_slots[0]))
    for slot in map_slots[1:]:block.emit(local(map_slots[0])+pop(slot))
    return block.finish()


def point_map_function(fid,points):
    mapping={}
    for row in points:
        xyz=tuple(row['xyz']);m=row['revised_map']
        if len(xyz)!=3 or m not in (0,1):raise ValueError('Unbound authored point')
        if xyz in mapping and mapping[xyz]!=m:raise ValueError('Authored XYZ aliases require explicit selector provenance')
        mapping[xyz]=m
    block=Assembler()
    for i,(xyz,m) in enumerate(sorted(mapping.items())):
        for j,value in enumerate(xyz,1):
            block.emit(push(j)+b'\x26\0\0'+push(value)+b'\x22')
            if j>1:block.emit(b'\x0e')
        block.jump(0x05,'next'+str(i));block.emit(push(m)+b'\x2d');block.label('next'+str(i))
    block.emit(push(-1)+b'\x2d')
    return Function(fid,b'',1,0,b'',block.finish())


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['engine-source','usecode','private-selectors','output']:p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--include-shared-helpers',action='store_true')
    p.add_argument('--include-classifiers',action='store_true')
    p.add_argument('--include-runtime-schedules',action='store_true')
    p.add_argument('--include-scene-queries',action='store_true')
    p.add_argument('--stock-prototype',action='store_true',help='Native argument prototype; incomplete fidelity validation')
    p.add_argument('--native-camera-context',action='store_true',help='Experimental native camera composition')
    a=p.parse_args();output=a.output.resolve();workspace=ROOT.parents[1]
    if a.native_camera_context and not a.stock_prototype:raise ValueError('Native camera composition is isolated to the stock profile')
    if not output.is_relative_to(workspace/'test-output') or output.exists():
        raise ValueError('Use a fresh private workspace test-output directory')
    approval=read('inventory/approved-m1-implementation.json')
    if not approval.get('implementation_authorized',False):
        # The owner approval uses explicit package authorization rather than a
        # guessed status word; fail if that accepted contract changes.
        if not read('inventory/native-two-map-architecture.json').get('implementation_authorized'):
            raise ValueError('M1 implementation approval missing')
    raw=a.usecode.read_bytes();expected=read('inventory/spatial-intrinsic-sites.json')['source_sha256']
    if digest(raw)!=expected:raise ValueError('Original Usecode fingerprint mismatch')
    functions=read_functions(raw);original={f.id:f for f in functions};desc=descriptors(a.engine_source);ids=intrinsic_ids(a.engine_source)
    ops={f.id:{off:(op,data) for off,op,data in instructions(f.code,desc)} for f in functions}
    placement_observations = None
    if a.stock_prototype:
        from usecode_spatial_placements import provenance
        placement_observations, placement_diagnostics = provenance(original, ops, a.engine_source)
    contracts=read('inventory/owner-directed-movement-contracts.json')['rows']
    dispositions={r['id']:r for r in read('inventory/movement-dispositions.json')['sites']}
    computed={r['site']:r for r in read('inventory/owner-directed-computed-destinations.json')['rows']}
    implementation={r['site']:r for r in read('inventory/wp5-implementation-bindings.json')['bindings']}
    ocean=(a.private_selectors/'future-ocean-recovery-candidates.bin').read_bytes()
    for binding in implementation.values():
        if digest(ocean)!=binding['approved_ocean_sha256'] or any(ocean[y*3072+x]!=1 for x,y in binding.get('required_selected_cells',[])) or any(ocean[y*3072+x]!=0 for x,y in binding.get('required_unselected_cells',[])):
            raise ValueError('Implementation point reconciliation does not match accepted stencil')
    patches=defaultdict(dict);allocated=defaultdict(int);capture_maps=defaultdict(set);rows=[];helpers=[]
    capture_tails={};entry_prefixes={};shared=None;classifier=None;runtime_schedules=None;scene_queries=None
    helper_cache={};next_helper=0xa000
    if any(f.id>=next_helper for f in functions):raise ValueError('Generated function range collides')
    def slot(fid):
        value=original[fid].args+original[fid].locals+allocated[fid];allocated[fid]+=1
        return value
    def point_lookup(points,array_slot):
        nonlocal next_helper
        key=tuple(sorted((tuple(r['xyz']),r['revised_map']) for r in points))
        if key not in helper_cache:
            helper_cache[key]=next_helper;helpers.append(point_map_function(next_helper,points));next_helper+=1
        return local(array_slot)+b'\xa4'+helper_cache[key].to_bytes(4,'little')
    for row in contracts:
        sid=row['id'];fid,off=site_id(sid);op,data=ops[fid][off]
        if op not in (0x38,0x39) or int.from_bytes(data[:2],'little')!=ids['move_object']:
            raise ValueError('Approved movement site no longer matches native call')
        count=data[2]
        if count not in (2,3):raise ValueError('Unreviewed native movement arity')
        rule=row['rule'];strategy=None;map_value=None;map_slot=None;points=None
        if sid in implementation:
            map_value=implementation[sid]['destination_map'];strategy='APPROVED_ALLOCATION_IMPLEMENTATION_RECONCILIATION'
        elif row['destination_map'] is not None:
            map_value=row['destination_map'];strategy='APPROVED_LITERAL_MAP'
        elif rule=='LIVE_POSITION' or sid=='124:277':
            captures=dispositions[sid].get('capture_sites') or [dispositions[sid]['map_anchor']]
            map_slot=slot(fid);strategy='PAIRED_ORIGINAL_CAPTURE_MAP'
            for capture in captures:
                cf,co=site_id(capture)
                if cf!=fid:raise ValueError('Cross-function capture requires a reviewed interface')
                capture_maps[(cf,co)].add(map_slot)
        elif rule=='AUTHORED_NPC_TABLE':
            points=read('inventory/owner-directed-placement-table.json')['rows'];strategy='EXACT_AUTHORED_PLACEMENT_TABLE_MAP'
        elif rule=='AUTHORED_BARGE_ROUTE':
            map_value=dispositions[sid]['proposed_destination_map'];strategy='APPROVED_NATIVE_SEA_ROUTE_MAP'
        elif rule=='AUTHORED_COORDINATES' or sid=='7DF:45A':
            if sid in computed:
                points=computed[sid]['destinations'];maps={v['revised_map'] for v in points}
                if len(maps)==1:map_value=maps.pop();points=None;strategy='APPROVED_COMPLETE_AUTHORED_DOMAIN_MAP'
                else:strategy='EXACT_AUTHORED_BRANCH_TABLE_MAP'
        if strategy is None:
            rows.append({'id':sid,'rule':rule,'status':'UNRESOLVED_SHARED_HELPER_OR_SAVED_RETURN'});continue
        if map_value is not None and map_value not in (0,1):raise ValueError('Invalid approved map')
        arguments=[slot(fid) for _ in range(count)];body=b''.join(pop(s) for s in arguments)
        expression=push(map_value) if map_value is not None else local(map_slot) if map_slot is not None else point_lookup(points,arguments[1])
        body+=array_set(arguments[1],4,expression)
        body+=b''.join(local(s) for s in reversed(arguments))+bytes([op])+data
        patches[fid][off]=body
        detail={'id':sid,'rule':rule,'strategy':strategy,'status':'APPLIED_NATIVE_ARRAY_MAP_WITHOUT_GUARD_CHANGE'}
        if points is not None:detail['lookup_function']=f'{int.from_bytes(expression[-4:],"little"):04X}'
        rows.append(detail)
    if a.include_shared_helpers:
        from usecode_shared_helpers import apply
        shared=apply(read,original,ops,desc,ids,patches,capture_maps,capture_tails,entry_prefixes,helpers,rows,slot,point_lookup,stock=a.stock_prototype)
    if a.include_classifiers:
        from usecode_classifier import apply
        classifier=apply(read,original,ops,desc,ids,patches,capture_maps,entry_prefixes,helpers,rows,slot,ocean,shared)
    if a.include_runtime_schedules:
        from usecode_runtime_schedules import apply
        runtime_schedules=apply(read,ops,ids,patches,slot,ocean,stock=a.stock_prototype)
    if a.include_scene_queries:
        from usecode_scene_queries import apply
        scene_queries=apply(read,ops,ids,patches,capture_maps,entry_prefixes,slot,stock=a.stock_prototype)
    spatial_placements = None
    if a.stock_prototype:
        if not a.include_classifiers:
            raise ValueError('Native placements require the approved allocation lookup')
        from usecode_spatial_placements import apply
        spatial_placements = apply(placement_observations, original, ops, ids, patches, capture_maps, entry_prefixes, slot)
        spatial_placements['provenance_diagnostics'] = placement_diagnostics
    for (fid,off),map_slots in capture_maps.items():
        op,data=ops[fid][off]
        if op!=0x38 or int.from_bytes(data[:2],'little')!=ids['get_object_position'] or data[2]!=1:
            raise ValueError('Approved position capture does not match native getter')
        ref,owner=slot(fid),slot(fid)
        patches[fid][off]=owner_capture(bytes([op])+data,ref,owner,sorted(map_slots),ids)+capture_tails.get((fid,off),b'')
    startup=None
    if a.stock_prototype:
        from usecode_stock_startup import apply
        startup=apply(original,ids,helpers,entry_prefixes)
        # A prefix alone still requires including this function in relocation.
        patches[0x6cb]
    camera=None
    if a.native_camera_context:
        from usecode_native_camera import apply
        camera=apply(original,ops,ids,patches,helpers,slot,ocean)
    results=[];rewritten=[]
    for f in functions:
        f=original[f.id]
        if f.id in patches:
            changed,result=f.rewrite(desc,patches[f.id],allocated[f.id],entry_prefixes.get(f.id,b''));results.append({'function':f'{f.id:03X}',**result});rewritten.append(changed)
        else:rewritten.append(f)
    result=b''.join(f.encode() for f in rewritten+helpers)
    baseline={f.id:f.encode() for f in functions}
    patch_functions=[f for f in rewritten+helpers if f.id not in baseline or f.encode()!=baseline[f.id]]
    builtin_ids=set()
    for name in ([] if a.stock_prototype else ['game_time_si.uc','quiz_si.uc']):
        text=(a.engine_source/'data'/name).read_text(encoding='utf-8')
        builtin_ids.update(int(v,16) for v in re.findall(r'(?:void|var)\s+\w+\s+0x([0-9a-fA-F]+)\s*\(',text))
    if builtin_ids & {f.id for f in patch_functions}:raise ValueError('Selected function overlaps an accepted native builtin; requires compositional migration')
    patch_resource=b''.join(f.encode() for f in patch_functions)
    decoded=read_functions(result)
    if len(decoded)!=len(functions)+len(helpers):raise ValueError('Emitted function accounting mismatch')
    for f in decoded:instructions(f.code,desc)
    if b''.join(f.encode() for f in decoded)!=result:raise ValueError('Native-format Usecode readback mismatch')
    output.mkdir(parents=True);(output/'.incomplete').write_text('WP5 movement component; do not install or launch\n')
    (output/'usecode').write_bytes(result)
    (output/'usecode-patch').write_bytes(patch_resource)
    report={'schema_version':1,'stage':'MOVEMENT_COMPONENT_ONLY','installable_candidate':False,
            'stock_prototype':a.stock_prototype,
            'stock_startup':startup, 'spatial_placements':spatial_placements,
            'native_camera_context':camera,
            'input_sha256':digest(raw),'output_sha256':digest(result),'original_functions':len(functions),
            'patch_sha256':digest(patch_resource),'patch_functions':len(patch_functions),
            'native_builtin_overrides_preserved':[f'{fid:03X}' for fid in sorted(builtin_ids)],
            'generated_functions':len(helpers),'generated_authored_lookup_functions':len(helpers)-(1 if shared else 0)-(1 if classifier else 0)-(1 if startup else 0)-(1 if camera else 0),'movement_sites':len(rows),
            'applied_sites':sum(r['status'].startswith('APPLIED') for r in rows),
            'preserved_dormant_sites':sum(r['status'].startswith('PRESERVED_DORMANT') for r in rows),
            'unresolved_sites':[r for r in rows if r['status'].startswith('UNRESOLVED')],
            'paired_capture_sites':len(capture_maps),'strategies':dict(Counter(r.get('strategy','UNRESOLVED') for r in rows)),
            'native_readback':True,'function_relocation':results,'sites':rows,'shared_helper_closure':shared,'classifier':classifier,'runtime_schedules':runtime_schedules,'scene_queries':scene_queries,
            'remaining':([] if shared else ['Shared helper map interfaces','Packed saved return map'])+['Remaining schedule/camera/classifier/query/creation integration','Original opening and integrated candidate validation']}
    (output/'movement-component.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:report[k] for k in ['stage','movement_sites','applied_sites','paired_capture_sites','generated_authored_lookup_functions','native_readback']}))
    return 0


if __name__=='__main__':raise SystemExit(main())
