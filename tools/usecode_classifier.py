"""Map-qualified original classifier with native predicates/fallbacks retained.

The exact accepted Map00 ocean stencil distinguishes vacated allocation geography
from authentic retained geography. A pure generated native Usecode decision tree
reads that immutable policy; no renderer, engine intrinsic or saved grid is added.
"""
from array import array
import struct
from native_usecode import Assembler,Function,descriptors,instructions,intrinsic,local,pop,push


def reference_return(ops,desc,x,y):
    expected=[(0x1f,b'\x01\0'),(0x26,b'\0\0'),(0x12,b'\x01\0'),(0x1f,b'\x02\0'),(0x26,b'\0\0'),(0x12,b'\x02\0')]
    if [(op,data) for off,op,data in ops[:6]]!=expected:raise ValueError('Classifier prologue changed')
    code={off:(op,data) for off,op,data in ops};pc=18;stack=[]
    for _ in range(2000):
        op,data=code[pc];nxt=pc+1+len(data);value=int.from_bytes(data,'little',signed=True)
        if op==0x1f:stack.append(value)
        elif op==0x21:stack.append({1:x,2:y}[value])
        elif op in [0x16,0x17,0x0e,0x0f]:
            right=stack.pop();left=stack.pop()
            stack.append(int(left>right if op==0x16 else left<right if op==0x17 else bool(left) and bool(right) if op==0x0e else bool(left) or bool(right)))
        elif op==0x05:
            if not stack.pop():nxt+=value
        elif op==0x06:nxt+=value
        elif op==0x2d:return pc,stack.pop()
        else:raise ValueError('Unsupported original classifier predicate')
        pc=nxt
    raise ValueError('Classifier reference step bound')


def policy_function(fid,mask):
    n=3072;stride=n+1
    if len(mask)!=n*n or any(v not in (0,1) for v in set(mask)):raise ValueError('Invalid classifier policy stencil')
    prefix=array('I',[0])*(stride*stride)
    for y in range(n):
        total=0;base=(y+1)*stride;previous=y*stride
        for x,value in enumerate(mask[y*n:(y+1)*n],1):
            total+=value;prefix[base+x]=prefix[previous+x]+total
    code=bytearray(push(1)+b'\x26\0\0'+pop(1)+push(2)+b'\x26\0\0'+pop(2));leaves=0;branches=0;max_depth=0
    # Invalid coordinates preserve unknown ownership instead of wrapping them
    # into an unrelated allocation. Original classifier fallback still applies.
    bounds=Assembler()
    for coord in [1,2]:
        bounds.emit(local(coord)+push(0)+b'\x17');bounds.jump(0x05,'low'+str(coord))
        bounds.emit(push(-1)+b'\x2d');bounds.label('low'+str(coord))
        bounds.emit(local(coord)+push(n)+b'\x17');bounds.jump(0x05,'invalid'+str(coord));bounds.jump(0x06,'high'+str(coord))
        bounds.label('invalid'+str(coord));bounds.emit(push(-1)+b'\x2d');bounds.label('high'+str(coord))
    code.extend(bounds.finish())
    def emit(x,y,w,h,depth):
        nonlocal leaves,branches,max_depth
        count=prefix[(y+h)*stride+x+w]-prefix[y*stride+x+w]-prefix[(y+h)*stride+x]+prefix[y*stride+x]
        max_depth=max(max_depth,depth)
        if count in [0,w*h]:code.extend(push(int(count!=0))+b'\x2d');leaves+=1;return
        branches+=1
        if w>=h:
            half=w//2;coord=1;mid=x+half;left=(x,y,half,h);right=(x+half,y,w-half,h)
        else:
            half=h//2;coord=2;mid=y+half;left=(x,y,w,half);right=(x,y+half,w,h-half)
        code.extend(local(coord)+push(mid)+b'\x17\x85');at=len(code);code.extend(bytes(4))
        emit(*left,depth+1);code[at:at+4]=struct.pack('<i',len(code)-(at+4));emit(*right,depth+1)
    root_offset=len(code);emit(0,0,n,n,0)
    return Function(fid,b'',1,2,b'',bytes(code)),{'policy_nodes':branches,'policy_leaves':leaves,'max_native_lookup_depth':max_depth,'native_code_bytes':len(code),'policy_root_offset':root_offset}


def apply(read,original,ops,desc,ids,patches,capture_maps,entry_prefixes,helpers,rows,slot,ocean,shared):
    if not shared:raise ValueError('Saved classifier origins require shared return state')
    fid=0x993;f=original[fid]
    if f.args!=1 or f.locals!=2:raise ValueError('Classifier interface changed')
    fallback_rows={r['id']:r for r in read('inventory/owner-directed-classifier-probes.json')['rows']}
    fallbacks=set()
    for key in ['northern_fallback','southern_fallback']:
        probe=fallback_rows[key];pc,value=reference_return([(o,op,data) for o,(op,data) in ops[fid].items()],desc,*probe['xy'])
        if value!=probe['preserve_original_return']:raise ValueError('Original classifier fallback changed')
        fallbacks.add(pc)
    # Add a highest argument map slot; preserve original argument0 and shift only
    # original X/Y local slots. All four direct callers are qualified below.
    code=bytearray(f.code)
    for off,op,data in instructions(f.code,desc):
        if desc[op][2]=='op_varref':
            if len(data)!=2:raise ValueError('Unknown classifier local operand')
            value=int.from_bytes(data,'little')
            if value>=1:code[off+1:off+3]=(value+1).to_bytes(2,'little')
        elif desc[op][2].startswith('op_sloop'):raise ValueError('Classifier acquired a loop')
    original[fid]=Function(fid,f.data,2,f.locals,f.externs,bytes(code),f.extended)
    ops[fid]={o:(op,data) for o,op,data in instructions(bytes(code),desc)}
    policy_id=0xa101
    if policy_id in original or any(f.id==policy_id for f in helpers):raise ValueError('Classifier policy function collision')
    policy,stats=policy_function(policy_id,ocean);helpers.append(policy)
    owner,discard=slot(fid),slot(fid)
    entry_prefixes[fid]=local(0)+b'\xa4'+policy_id.to_bytes(4,'little')+pop(owner)
    qualified=[]
    clause_exits=[(off,off+1+len(data)+int.from_bytes(data,'little',signed=True)) for off,(op,data) in ops[fid].items() if op==0x05]
    for off,(op,data) in ops[fid].items():
        if op!=0x2d or off in fallbacks:continue
        next_clause=min((target for start,target in clause_exits if start<off<target),default=None)
        if next_clause!=off+1:raise ValueError('Classifier clause needs an explicit nonfallthrough exit')
        # False-map clauses discard only their already-evaluated return code and
        # continue in original predicate order, eventually reaching native fallback.
        patches[fid][off]=local(1)+local(owner)+b'\x22\x05\x01\0\x2d'+pop(discard)
        qualified.append(off)
    storage=int(shared['saved_return_storage_function'],16);callers=[]
    for row in read('inventory/geographic-classifier-dispositions-proposal.json')['calls']:
        if row['callee']!='993':continue
        cf,co=(int(v,16) for v in row['id'].split(':'));op,data=ops[cf][co]
        target=int.from_bytes(original[cf].externs[int.from_bytes(data,'little')*2:int.from_bytes(data,'little')*2+2],'little')
        if op!=0x24 or target!=fid:raise ValueError('Classifier direct caller mismatch')
        if row['map_domain']=='SAVED_8F7_POSITION_MAP':expression=push(-1)+b'\xa4'+storage.to_bytes(4,'little')
        else:
            capture='6AF:047' if cf==0x6af else '994:003';mf,mo=(int(v,16) for v in capture.split(':'))
            m=slot(cf);capture_maps[(mf,mo)].add(m);expression=local(m)
        if co in patches[cf]:raise ValueError('Classifier caller overlaps another patch')
        patches[cf][co]=expression+bytes([op])+data;callers.append(row['id'])
    if len(callers)!=4:raise ValueError('Classifier direct caller coverage changed')
    return {'policy_function':f'{policy_id:04X}',**stats,'qualified_original_return_sites':len(qualified),
            'unqualified_native_fallback_sites':[f'993:{v:03X}' for v in sorted(fallbacks)],'direct_callers':callers,
            'wrapper994_callers_unchanged':90,'new_map_argument_local':1,'original_local_shift_from':1,
            'original_predicate_order_boundaries_codes_and_fallbacks_preserved':True}
