"""Native SI vessel completion and scoped free ownership; original mechanics retained.

Original game functions/art are read locally by the caller and remain private.
No replacement movement, collision, party or steering implementation is supplied.
"""
import struct
from native_usecode import Assembler,Function,push,pop,local,intrinsic

SHIP_X,SHIP_Y=996,2791
FREE_QUALITY=250
HELPER=0xa200


REPAIRS=[(1017,2,995,2791,1),(248,13,994,2791,6),
          (201,9,994,2780,None),(201,11,995,2778,None),
          (201,11,994,2777,None),(201,11,994,2772,None),
          (204,8,993,2782,None),(204,4,994,2779,None),(204,4,993,2776,None),
          (873,22,994,2774,None),(873,22,995,2784,None),(873,21,993,2784,None)]
PARTS=[(199,0,994,2780,1,0),(251,6,995,2779,5,FREE_QUALITY),(251,5,993,2779,5,FREE_QUALITY)]
PARTS += [(292,0,x,y,1,255 if y==2774 else 0) for y in (2774,2777,2783,2786) for x in (995,992)]

def arr(values):return b''.join(push(v) for v in reversed(values))+b'\x1e'+struct.pack('<H',len(values))
def index(slot,i):return push(i)+b'\x26'+struct.pack('<H',slot)


def build(original,ids,desc):
 if HELPER in original:raise ValueError('Ship helper collision')
 b=Assembler();caller=b'\x3e'
 b.emit(caller+intrinsic(ids['get_map_num'],1)+push(0)+b'\x22');b.jump(0x05,'done')
 b.emit(caller+intrinsic(ids['get_object_position'],1)+pop(0))
 for element,lo,hi in ((1,990,997),(2,2770,2792)):
  b.emit(index(0,element)+push(lo)+b'\x18');b.jump(0x05,'done')
  b.emit(index(0,element)+push(hi)+b'\x19');b.jump(0x05,'done')
 # A lowered gangplank extends beyond the native barge footprint. Its own
 # get_barge result is therefore insufficient after docking/loading. The two
 # marked sails provide a persistent local identity without a global quest flag.
 b.emit(push(0)+push(32)+push(251)+caller+intrinsic(ids['find_nearby'],4)+pop(1))
 b.emit(local(1)+intrinsic(ids['get_array_size'],1)+pop(2));b.label('identity')
 b.emit(local(2)+push(0)+b'\x16');b.jump(0x05,'unconverted')
 b.emit(local(2)+b'\x26\x01\x00'+intrinsic(ids['get_item_quality'],1)+push(FREE_QUALITY)+b'\x22')
 b.jump(0x05,'identity_next');b.jump(0x06,'done')
 b.label('identity_next');b.emit(local(2)+push(1)+b'\x0a'+pop(2));b.jump(0x06,'identity')
 b.label('unconverted')
 b.emit(caller+intrinsic(ids['get_barge'],1));b.jump(0x05,'repair');b.jump(0x06,'done');b.label('repair')
 # Match only authored wreck leaves; do not delete cargo, containers or dock objects.

 for n,(shape,frame,x,y,newframe) in enumerate(REPAIRS):
  b.emit(push(0)+push(32)+push(shape)+caller+intrinsic(ids['find_nearby'],4)+pop(1))
  b.emit(local(1)+intrinsic(ids['get_array_size'],1)+pop(2));b.label('loop'+str(n))
  b.emit(local(2)+push(0)+b'\x16');b.jump(0x05,'next'+str(n))
  b.emit(local(2)+b'\x26\x01\x00'+pop(3))
  b.emit(local(3)+intrinsic(ids['get_object_position'],1)+pop(4))
  b.emit(index(4,1)+push(x)+b'\x22'+index(4,2)+push(y)+b'\x22\x0e')
  b.emit(local(3)+intrinsic(ids['get_item_frame'],1)+push(frame)+b'\x22\x0e');b.jump(0x05,'decrement'+str(n))
  if newframe is None:b.emit(local(3)+intrinsic(ids['remove_item'],1,False))
  else:b.emit(push(newframe)+local(3)+intrinsic(ids['set_item_frame'],2,False))
  b.label('decrement'+str(n));b.emit(local(2)+push(1)+b'\x0a'+pop(2));b.jump(0x06,'loop'+str(n));b.label('next'+str(n))
 b.emit(push(0)+push(22)+push(6)+intrinsic(ids['create_barge_object'],3)+pop(5))
 b.emit(arr((SHIP_X,SHIP_Y,255))+intrinsic(ids['update_last_created'],1,False))
 # Native BG north-facing6x22 seating, with two quality255 helm seats.

 for shape,frame,x,y,z,quality in PARTS:
  b.emit(push(shape)+intrinsic(ids['create_new_object'],1)+pop(6))
  b.emit(push(frame)+local(6)+intrinsic(ids['set_item_frame'],2,False))
  b.emit(push(quality)+local(6)+intrinsic(ids['set_item_quality'],2,False))
  b.emit(arr((x,y,z))+intrinsic(ids['update_last_created'],1,False))
 b.emit(local(5)+intrinsic(ids['set_last_created'],1,False))
 b.emit(arr((SHIP_X,SHIP_Y,0))+intrinsic(ids['update_last_created'],1,False))
 b.label('done');b.emit(b'\x25');helper=Function(HELPER,b'',0,7,b'',b.finish())
 call=b'\xa4'+HELPER.to_bytes(4,'little');patched={}
 for fid in (0x96,0x30d):patched[fid],_=original[fid].rewrite(desc,{},entry_prefix=call)
 # Original failure predicate AND quality!=250. Only our two sail pieces receive
 # this marker; all original ownership/deed/quest checks remain for other vessels.
 sail=original[0xfb]
 if sail.code[0x8d]!=0x0e:raise ValueError('Original SI sail ownership block differs')
 patched[0xfb],_=sail.rewrite(desc,{0x8d:b'\x0e'+local(2)+push(FREE_QUALITY)+b'\x1a\x0e'})
 return patched,[helper]
