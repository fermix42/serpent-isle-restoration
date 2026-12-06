"""Close the reviewed shared movement interfaces and packed return capture.

All source offsets refer to the immutable original resource. This plan joins the
same single relocation pass; no recompilation or blanket engine context switch.
"""
from collections import defaultdict
from native_usecode import Assembler,Function,array_set,instructions,intrinsic,local,pop,push


def apply(read,original,ops,desc,ids,patches,capture_maps,capture_tails,entry_prefixes,helpers,rows,slot,point_lookup,stock=False):
    interfaces=[]
    def mark(sid,strategy,status='APPLIED_NATIVE_ARRAY_MAP_WITHOUT_GUARD_CHANGE'):
        row=next(r for r in rows if r['id']==sid);row.update(strategy=strategy,status=status)
    def append_map(fid,off,expression,coordinate_argument=1):
        op,data=ops[fid][off];count=data[2];args=[slot(fid) for _ in range(count)]
        patches[fid][off]=b''.join(pop(s) for s in args)+array_set(args[coordinate_argument],4,expression)+b''.join(local(s) for s in reversed(args))+bytes([op])+data
    def schedules(fid,off,expression):
        op,data=ops[fid][off]
        if int.from_bytes(data[:2],'little')!=ids['set_new_schedules'] or data[2]!=4:raise ValueError('Shared schedule call changed')
        if stock:return
        args=[slot(fid) for _ in range(4)]
        patches[fid][off]=b''.join(pop(s) for s in args)+expression+push(0)+b''.join(local(s) for s in reversed(args))+intrinsic(ids['set_new_schedules'],6,op==0x38)

    # 85D has exactly two reviewed scalar-pair callers, both authored Map01.
    domain=next(r for r in read('inventory/owner-directed-computed-destinations.json')['rows'] if r['site']=='85D:057')
    if {r['revised_map'] for r in domain['destinations']}!={1}:raise ValueError('85D caller domain changed')
    append_map(0x85d,0x57,push(1));schedules(0x85d,0x6d,push(1));mark('85D:057','REVIEWED_COMPLETE_HELPER_CALLER_DOMAIN_MAP')

    # 8F2 has no reviewed original static entry. Preserve its exact dormant body;
    # no new caller, repaired loop or invented map default is introduced.
    entry=read('inventory/spatial-helper-entry-reviews.json')['8F2']
    if entry['direct_calls'] or entry['literal_function_reference_candidates'] or entry['initial_type5_egg_ids'] or entry['initial_npc_function_ids']:
        raise ValueError('Dormant helper acquired a demonstrated entry')
    for sid in ['8F2:075','8F2:09F']:mark(sid,'REVIEWED_DORMANT_BODY_NO_STATIC_ENTRY','PRESERVED_DORMANT_NATIVE_BODY')

    # Reserve a highest argument slot for9AC's map. Original argument slots0..3
    # stay put; only its two original locals shift by one. Callers push the new
    # map after their original argument evaluation, retaining caller/event context.
    fid=0x9ac;f=original[fid]
    if f.args!=4 or f.locals!=2:raise ValueError('9AC native interface changed')
    code=bytearray(f.code)
    for off,op,data in instructions(f.code,desc):
        if desc[op][2]=='op_varref':
            if len(data)!=2:raise ValueError('Unreviewed shared local operand')
            value=int.from_bytes(data,'little')
            if value>=4:code[off+1:off+3]=(value+1).to_bytes(2,'little')
        elif desc[op][2].startswith('op_sloop'):raise ValueError('9AC acquired an unreviewed loop')
    original[fid]=Function(fid,f.data,5,f.locals,f.externs,bytes(code),f.extended)
    ops[fid]={o:(op,data) for o,op,data in instructions(bytes(code),desc)}
    callers=read('inventory/spatial-helper-caller-dispositions.json')['calls']
    authored=next(r for r in read('inventory/owner-directed-computed-destinations.json')['rows'] if r['site']=='9AC:0A3')['destinations']
    bycaller=defaultdict(list)
    for row in authored:bycaller[row['caller']].append(row)
    seen=set()
    for row in callers:
        name=row['caller'];cf,co=(int(v,16) for v in name.split(':'));op,data=ops[cf][co]
        callee=int.from_bytes(original[cf].externs[int.from_bytes(data,'little')*2:int.from_bytes(data,'little')*2+2],'little')
        if op not in [0x24,0x47] or callee!=fid or name in seen:raise ValueError('9AC direct caller mismatch')
        seen.add(name);classification=row['classification']
        if classification.startswith('NEGATIVE_X'):
            expression=push(-1)    # Replaced by the actual live capture in9AC.
        elif classification=='CAPTURED_BASE_XY_WITH_NATIVE_BRANCHES':
            capture=row['value_domain_review']['capture_site'];mf,mo=(int(v,16) for v in capture.split(':'))
            if mf!=cf:raise ValueError('Unreviewed caller capture escape')
            m=slot(cf);capture_maps[(mf,mo)].add(m);expression=local(m)
        else:
            points=bycaller[name];maps={v['revised_map'] for v in points}
            if len(maps)!=1:raise ValueError('9AC authored caller needs runtime table qualification')
            expression=push(maps.pop())
        if op==0x47:
            caller_slot=slot(cf);body=pop(caller_slot)+expression+local(caller_slot)
        else:body=expression
        if co in patches[cf]:raise ValueError('Two transformations claim one shared call')
        patches[cf][co]=body+bytes([op])+data
    if len(seen)!=113:raise ValueError('9AC caller coverage changed')
    capture_maps[(fid,0x11)].add(4)
    append_map(fid,0xa3,local(4));mark('9AC:0A3','EXPLICIT_CALLER_MAP_WITH_ORIGINAL_NEGATIVE_X_CAPTURE')
    fallback=[d for r in read('inventory/owner-directed-runtime-replacements.json')['rows'] for d in r['duties'] if d['xyz']==[2428,1124,0]]
    if not fallback or {d['revised_map'] for d in fallback}!={0}:raise ValueError('9AC authored tavern fallback ownership changed')
    schedules(fid,0x70,push(0))    # Original authored2428,1124 tavern fallback.
    schedules(fid,0x89,local(4))
    interfaces.append({'function':'9AC','original_arguments':4,'arguments':5,'new_map_local':4,'original_local_shift_from':4,'static_callers_qualified':113,'negative_X_capture_preserved':True,'authored_fallback_map':0})

    # 9B6's two reviewed callers supply one of six complete authored destinations.
    # Compute once at entry, then qualify creation, movement and its live duty.
    fid=0x9b6;m=slot(fid)
    points=next(r for r in read('inventory/owner-directed-computed-destinations.json')['rows'] if r['site']=='9B6:0B6')['destinations']
    entry_prefixes[fid]=point_lookup(points,0)+pop(m)
    for off in [0x6a,0x9c]:
        if int.from_bytes(ops[fid][off][1][:2],'little')!=ids['create_new_object2']:raise ValueError('9B6 creation site changed')
        append_map(fid,off,local(m),1)
    append_map(fid,0xb6,local(m));schedules(fid,0xdc,local(m));mark('9B6:0B6','EXPLICIT_AUTHORED_HELPER_DESTINATION_MAP')

    # A new function owns its own native persisted static; original flags and
    # quality slots remain untouched. Stored map+1 distinguishes uncaptured0.
    storage_id=0xa100
    if storage_id in original or any(f.id==storage_id for f in helpers):raise ValueError('Return storage function collision')
    block=Assembler();block.emit(local(0)+push(0)+b'\x18');block.jump(0x05,'read')
    block.emit(local(0)+push(1)+b'\x09\x51\0\0\x25');block.label('read');block.emit(b'\x50\0\0'+push(1)+b'\x0a\x2d')
    helpers.append(Function(storage_id,b'',1,0,b'',block.finish()))
    m=slot(0x8f6);capture_maps[(0x8f6,0x3f)].add(m)
    capture_tails[(0x8f6,0x3f)]=local(m)+b'\xa4'+storage_id.to_bytes(4,'little')
    m=slot(0x8fa);entry_prefixes[0x8fa]=push(0)+pop(m)
    # 0B3 decodes only for classification;0130 is the original saved-return arm.
    off=0x130;op,data=ops[0x8fa][off]
    callee=int.from_bytes(original[0x8fa].externs[int.from_bytes(data,'little')*2:int.from_bytes(data,'little')*2+2],'little')
    if op!=0x24 or callee!=0x8f7:raise ValueError('Packed saved return branch changed')
    patches[0x8fa][off]=bytes([op])+data+push(-1)+b'\xa4'+storage_id.to_bytes(4,'little')+pop(m)
    append_map(0x8fa,0x164,local(m));mark('8FA:164','PERSISTED_CAPTURE_MAP_ONLY_ON_ORIGINAL_SAVED_ARM')
    return {'interfaces':interfaces,'dormant_preserved':['8F2:075','8F2:09F'],
            'mapped_schedule_sites':['85D:06D','9AC:070','9AC:089','9B6:0DC'],
            'mapped_creation_sites':['9B6:06A','9B6:09C'],
            'saved_return_storage_function':f'{storage_id:04X}','saved_return_capture':'8F6:03F','saved_return_consumer':'8FA:130',
            'original_XYZ_decoder_8F7_unchanged':True,'original_quality_slots_unchanged':True}
