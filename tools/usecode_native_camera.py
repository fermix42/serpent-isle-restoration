"""Experimental native map-context composition retaining original live cameras.

The uninterrupted helper briefly selects a map through move_object, then restores
Avatar ownership/XYZ through set_last_created/update_last_created before normal
camera/event progression. No flags or party membership are forced. Further site
coverage is required before treating this as a general fidelity guarantee.
"""
from native_usecode import Assembler, Function, array_set, intrinsic, local, pop, push


def apply(original, ops, ids, patches, helpers, slot, ocean):
    fid=0xa103
    if fid in original or any(f.id==fid for f in helpers):
        raise ValueError('Native camera helper collision')
    block=Assembler()
    block.emit(push(-356)+intrinsic(ids['get_map_num'],1)+pop(1))
    block.emit(push(-356)+intrinsic(ids['get_object_position'],1)+pop(2))
    block.emit(local(0)+intrinsic(ids['get_map_num'],1)+pop(3))
    block.emit(local(3)+push(-1)+b'\x22')
    block.jump(0x05,'valid');block.jump(0x06,'native')
    block.label('valid');block.emit(local(3)+local(1)+b'\x22')
    block.jump(0x05,'foreign')
    block.emit(b'\x50\0\0');block.jump(0x05,'native')
    # Returning from a foreign view: same XYZ/owning map, select normal view map.
    block.emit(array_set(2,4,local(1))+local(2)+push(-356)
               +intrinsic(ids['move_object'],2,False))
    block.emit(push(0)+b'\x51\0\0');block.jump(0x06,'native')
    block.label('foreign')
    block.emit(array_set(2,4,local(3))+local(2)+push(-356)
               +intrinsic(ids['move_object'],2,False))
    # Remove before low-level placement to avoid leaving a duplicate chunk entry.
    block.emit(push(-356)+intrinsic(ids['set_last_created'],1,False))
    block.emit(array_set(2,4,local(1))+local(2)
               +intrinsic(ids['update_last_created'],1,False))
    block.emit(push(1)+b'\x51\0\0')
    block.label('native')
    block.emit(local(0)+intrinsic(ids['set_camera'],1,False)+b'\x25')
    helpers.append(Function(fid,b'',1,3,b'',block.finish()))
    sites=[]
    for function, instructions in ops.items():
        for off,(op,data) in instructions.items():
            if op!=0x39 or int.from_bytes(data[:2],'little')!=ids['set_camera'] or data[2]!=1:
                continue
            if off in patches[function]:raise ValueError('Camera site already claimed')
            patches[function][off]=b'\xa4'+fid.to_bytes(4,'little')
            sites.append(f'{function:03X}:{off:03X}')
    if len(sites)!=15:raise ValueError('Original camera coverage changed')
    # Mirrors create their camera actors at17 authored literal points. Creation
    # otherwise inherits the mirror's active map, which is wrong after relocation.
    # These destinations all belong to retained Map00 in the approved allocation.
    creations=[]
    for off,(op,data) in ops[0x3a6].items():
        if op!=0x38 or int.from_bytes(data[:2],'little')!=ids['create_new_object2']:
            continue
        if data[2]!=2 or off in patches[0x3a6]:raise ValueError('Mirror creation contract changed')
        prefix=[ops[0x3a6][off-n] for n in (15,12,9,6,3)]
        if [v[0] for v in prefix]!=[0x1f,0x1f,0x1f,0x1e,0x1f] or prefix[3][1]!=b'\x03\0' or int.from_bytes(prefix[4][1],'little')!=495:
            raise ValueError('Mirror destination is no longer a literal camera actor')
        z,y,x=(int.from_bytes(v[1],'little',signed=True) for v in prefix[:3])
        destination=ocean[y*3072+x]
        if destination!=0:raise ValueError('Approved mirror target allocation changed')
        shape,position=slot(0x3a6),slot(0x3a6)
        patches[0x3a6][off]=(pop(shape)+pop(position)+array_set(position,4,push(destination))
            +local(position)+local(shape)+bytes([op])+data)
        creations.append({'site':f'3A6:{off:03X}','xyz':[x,y,z],'map':destination})
    if len(creations)!=17:raise ValueError('Mirror destination coverage changed')
    return {'experimental':True,'helper':'A103','sites':sites,
            'mirror_native_creations':creations,
            'uninterrupted_native_composition':True,'original_live_camera_retained':True,
            'transient_Avatar_map_selection':True,'further_site_and_egg_checks_required':True}
