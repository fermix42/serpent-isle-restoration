"""Prepare the specific WP7 icy-coast review using conventional native resources.

Never installs. Native source pixels stay indexed and unfiltered. Existing flat12
frames and every other sparse shape entry are immutable. The original upper
mountain boundary and both maps' existing objects/scripts remain untouched.
"""
from pathlib import Path
from array import array
import argparse
import hashlib
import json
import math
import shutil
import struct
from refine_native_coastline import grid
from native_resources import read_flex, write_flex


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('base','static','output'):
        parser.add_argument('--'+name,type=Path,required=True)
    a=parser.parse_args()
    P=Path; r=a.output; base=a.base; s=a.static
    private_root=Path(__file__).resolve().parents[3]/'test-output'
    if r.exists() or not r.resolve().is_relative_to(private_root):
        raise ValueError('Fresh private test-output destination required')
    sha=lambda b:hashlib.sha256(b).hexdigest()
    if sha((base/'candidate-manifest.json').read_bytes())!='9b9c29a29215ca5de55552e6fe9ebf294e5e01e0685885f32a0ec3f2f2fb691b':
        raise ValueError('Expected unchanged installed WP7 black-gap baseline')
    m=json.loads((base/'candidate-manifest.json').read_text())
    for name,digest in m['output_sha256'].items():
        if sha((base/'patch'/name).read_bytes())!=digest:
            raise ValueError('Baseline payload mismatch: '+name)
    before=grid((base/'patch/u7map').read_bytes(),(base/'patch/u7chunks').read_bytes())
    original=grid((s/'u7map').read_bytes(),(s/'u7chunks').read_bytes())
    after=array('H',before);changes=[]
    for n,(dy,sy)in enumerate([(976,944),(992,960),(1008,936)]):
     for yy in range(16):
      for xx in range(20):
       x,y=1980+xx,dy+yy;v=original[(sy+yy)*3072+x];i=y*3072+x;assert before[i]==48+5*1024
       if v!=before[i]:after[i]=v;changes.append({'x':x,'y':y,'before':int(before[i]),'after':int(v),'donor':[x,sy+yy]})
    # Native indexed shore tiles: preserve all old flat12 frames; append only new masks.
    original_members=read_flex((s/'shapes.vga').read_bytes());patch_members=read_flex((base/'patch/shapes.vga').read_bytes());flat12=original_members[12]
    assert not patch_members[12]
    assert len(flat12)==384 and (s/'tfa.dat').read_bytes()[36:39]==bytes(3)
    front=2000*8;fronts=[front];masks=set();tile_masks={}
    for y in range(1008,1024):
     front=2000*8-round(6*math.sin(math.pi*(y+1-1008)/16)**2)
     fronts.append(front)
    for iy,y in enumerate(range(1008,1024)):
     for x in range(1988,2000):
      mask=bytes(int(x*8+px < fronts[iy]+(fronts[iy+1]-fronts[iy])*(py+0.5)/8)for py in range(8)for px in range(8));tile_masks[(x,y)]=mask
      if any(mask)and not all(mask):masks.add(mask)
    mask_frames={mask:6+i for i,mask in enumerate(sorted(masks))};assert len(mask_frames)<=26
    snow=original_members[32][4*64:5*64];water=original_members[8][14*64:15*64];new_flat=flat12+b''.join(bytes(snow[k]if mask[k]else water[k]for k in range(64))for mask in sorted(masks));assert len(new_flat)//64<=32
    assert not set(new_flat[384:])&set(range(224,256))
    patch_members[12]=new_flat;graphics=write_flex(patch_members,(base/'patch/shapes.vga').read_bytes()[:128]);assert read_flex(graphics)[234]==read_flex((base/'patch/shapes.vga').read_bytes())[234]
    water_metadata={'partial_tile_texture':[8,14],'full_water_tiles_created':0}
    for (x,y),mask in tile_masks.items():
     if all(mask):continue
     if any(mask):after[y*3072+x]=12+1024*mask_frames[mask]
     else:
      raise ValueError('A connected bank must not introduce a full water tile')
    changes=[{'x':i%3072,'y':i//3072,'before':int(u),'after':int(v)}for i,(u,v)in enumerate(zip(before,after))if u!=v]
    mask_metadata={'new_frames':len(mask_frames),'original_frames':6,'total_frames':len(new_flat)//64,'front_pixels':fronts,'mask_frames':{str(f):list(mask)for mask,f in mask_frames.items()}}
    chunks=(base/'patch/u7chunks').read_bytes();pool=[chunks[i:i+512]for i in range(0,len(chunks),512)];lookup={b:i for i,b in enumerate(pool)};md=bytearray((base/'patch/u7map').read_bytes())
    for i in range(36864):
     sc,ci=divmod(i,256);x=sc%12*256+ci%16*16;y=sc//12*256+ci//16*16;t=array('H')
     for yy in range(16):t.extend(after[(y+yy)*3072+x:(y+yy)*3072+x+16])
     b=t.tobytes()
     if b not in lookup:lookup[b]=len(pool);pool.append(b)
     struct.pack_into('<H',md,i*2,lookup[b])
    out=r;out.mkdir(parents=True);shutil.copytree(base/'patch',out/'patch');(out/'patch/shapes.vga').write_bytes(graphics);(out/'patch/u7map').write_bytes(md);(out/'patch/u7chunks').write_bytes(b''.join(pool));m.update(stage='WP7_ICE_CLIFF_PROPOSAL_NOT_INSTALLED',installable_for_compatibility_testing=False,output_sha256={n:sha((out/'patch'/n).read_bytes())for n in m['output_sha256']});(out/'candidate-manifest.json').write_text(json.dumps(m,indent=2)+'\n');(out/'.incomplete').write_text('Coastal composition review only. No installation.\n');(out/'private-changes.json').write_text(json.dumps(changes,indent=2));print('exact tiles',len(changes),'new cliff faces',sum(q['after']&1023==168 for q in changes),'appended templates',len(pool)-len(chunks)//512)

    (out/'private-water-donor.json').write_text(json.dumps(water_metadata,indent=2)+'\n')
    (out/'private-shore-mask-frames.json').write_text(json.dumps(mask_metadata,indent=2)+'\n')
    assert len(changes)==768 and len(mask_frames)==6
    tfa=(s/'tfa.dat').read_bytes()
    assert all(not(tfa[(after[y*3072+x]&1023)*3]&16)for y in range(976,1024)for x in range(1988,2000))
    assert sorted(n for n,h in m['output_sha256'].items()if sha((base/'patch'/n).read_bytes())!=h)==['shapes.vga','u7chunks','u7map']
    assert all(read_flex(graphics)[i]==v for i,v in enumerate(read_flex((base/'patch/shapes.vga').read_bytes()))if i!=12)


if __name__=='__main__':
    main()
