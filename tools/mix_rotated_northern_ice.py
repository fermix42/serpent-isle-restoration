"""Mix approved native rotations into a private northern-water proposal only."""
import argparse
from array import array
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import shutil
import struct
from native_resources import read_flex, write_flex
from refine_native_coastline import grid

W=3072
def sha(b): return hashlib.sha256(b).hexdigest()
def frames(b):
    n=struct.unpack_from('<I',b,4)[0]//4-1
    offsets=list(struct.unpack_from('<'+'I'*n,b,4))+[len(b)]
    return [b[offsets[i]:offsets[i+1]]for i in range(n)]
def pack_frames(fs):
    offset=4*(len(fs)+1);out=bytearray(struct.pack('<I',offset+sum(map(len,fs))))
    for f in fs:out.extend(struct.pack('<I',offset));offset+=len(f)
    return bytes(out)+b''.join(fs)
def reflect_native(data):
    right,left,above,below=struct.unpack_from('<4h',data);pos=8;rows=defaultdict(dict)
    while True:
        scan=struct.unpack_from('<H',data,pos)[0];pos+=2
        if not scan:break
        x,y=struct.unpack_from('<2h',data,pos);pos+=4;size=scan>>1;pixels=[]
        if not scan&1:pixels=list(data[pos:pos+size]);pos+=size
        else:
            while len(pixels)<size:
                c=data[pos];pos+=1;n=c>>1
                if c&1:pixels.extend([data[pos]]*n);pos+=1
                else:pixels.extend(data[pos:pos+n]);pos+=n
        for j,c in enumerate(pixels):rows[x+j][y]=c
    out=bytearray(struct.pack('<4h',below,above,left,right))
    for y,row in sorted(rows.items()):
        xs=sorted(row);i=0
        while i<len(xs):
            j=i+1
            while j<len(xs) and xs[j]==xs[j-1]+1:j+=1
            out.extend(struct.pack('<Hhh',2*(j-i),xs[i],y));out.extend(row[x]for x in xs[i:j]);i=j
    out.extend(b'\0\0');return bytes(out)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('base','water-seed','static','art','footprints','output'):p.add_argument('--'+n,type=Path,required=True)
    a=p.parse_args();root=Path(__file__).resolve().parents[3]
    if a.output.exists() or not a.output.resolve().is_relative_to(root/'test-output'):raise ValueError('Fresh private workspace output required')
    manifest=json.loads((a.base/'candidate-manifest.json').read_text())
    if sha((a.base/'candidate-manifest.json').read_bytes())!='a6e012f73856c1686fa73332865b8198d8aef085c5f604618b3a5c8a866f7a28':raise ValueError('Wrong reviewed northern proposal')
    for n,h in manifest['output_sha256'].items():assert sha((a.base/'patch'/n).read_bytes())==h,n
    assert sha(a.art.read_bytes())=='2412e99a869b1cb5602bb7ef95eb1c82ee3aeb3ef3da4524f893e7454d74a3a7','Unapproved artwork'
    assert (a.water_seed/'candidate-manifest.json').read_bytes()==(a.base/'candidate-manifest.json').read_bytes()
    water=array('H');water.frombytes((a.water_seed/'private-water-before-ice.bin').read_bytes())
    chunks=(a.base/'patch/u7chunks').read_bytes();mapdata=(a.base/'patch/u7map').read_bytes();before=grid(mapdata,chunks);result=array('H',before)
    source_shapes=(a.static/'shapes.vga').read_bytes();source=read_flex(source_shapes);original=frames(source[234]);new=frames(a.art.read_bytes())
    assert sha(source[234])=='1fd2b115340a56a8899381e649a122a2023f2df5e173f1635f6f76c315b83568','Wrong original ice graphics'
    assert len(original)==26 and len(new)==12
    # Preserve all26 existing frames AND every valid native virtual reflection.
    # Classic IFIX carries6 frame bits; terrain carries5. Fresh explicit frames
    # use previously invalid slots26..31/58..63, placed as ordinary IFIX scenery.
    slots=list(range(26,32))+list(range(58,64));combined=[b'']*64
    combined[:26]=original
    for i,f in enumerate(original):combined[32+i]=reflect_native(f)
    for slot,f in zip(slots,new):combined[slot]=f
    assert all(combined) and frames(pack_frames(combined))[:26]==original
    header=bytearray(128);title=b'Restoration rotated ice delta\0';header[:len(title)]=title;struct.pack_into('<I',header,80,0xffff1a00);struct.pack_into('<I',header,88,0xcc)
    sparse=[b'']*235;sparse[234]=pack_frames(combined);graphics=write_flex(sparse,header)
    assert [i for i,b in enumerate(read_flex(graphics))if b]==[234]
    groups=json.loads((a.base/'private-placements.json').read_text());footprints=json.loads(a.footprints.read_text())
    assert sha((a.base/'private-placements.json').read_bytes())=='d85231cc74175e39f2a2f6cfbb994022ccde7ff2f4728683fc5f04f39e948c06','Wrong proposed group ledger'
    source_grid=grid((a.static/'u7map').read_bytes(),(a.static/'u7chunks').read_bytes())
    for f in footprints:
        sx,sy,_=f['original_origin']
        assert all(source_grid[(sy+y)*W+sx+x]==f['original_encoded_terrain_words'][y][x]for y in range(8)for x in range(8)), 'Footprint differs from original native data'
    ordered=sorted(range(len(groups)),key=lambda i:(groups[i]['y'],groups[i]['x']))
    selected=[ordered[round(k*(len(ordered)-1)/20)]for k in range(21)]
    assert len(set(selected))==21
    additions=defaultdict(lambda:defaultdict(list));mixed=[];tfa=(a.static/'tfa.dat').read_bytes()
    for k,idx in enumerate(selected):
        g=groups[idx];variant=footprints[k%3];turn=variant['turn_clockwise']//90
        # Remove only this proposed new group, restoring the exact reviewed
        # water field. Original canonical ice is never in this selection.
        for y in range(g['y'],g['y']+g['height']):
            for x in range(g['x'],g['x']+g['width']):result[y*W+x]=water[y*W+x]
        x=g['x']+(g['width']-8)//2;y=g['y']+(g['height']-8)//2
        base=variant['original_encoded_terrain_words']
        for _ in range(turn):base=[list(row)for row in zip(*base[::-1])]
        for dy,row in enumerate(base):
            for dx,v in enumerate(row):
                # The original terrain-RLE anchor's ground classification is
                # solid/nonwater at lift0. Flat48 has the identical ground flags;
                # art is now an independent original-metadata IFIX piece above it.
                if v&1023==234:v=48+5*1024
                result[(y+dy)*W+x+dx]=v
        anchors=[];offset=(k%3)*4
        for j,(dx,dy)in enumerate(((3,3),(7,3),(3,7),(7,7))):
            xx,yy=x+dx,y+dy;frame=slots[offset+j];sc=yy//256*12+xx//256;ci=(yy%256)//16*16+(xx%256)//16
            additions[sc][ci].append(bytes([(xx%16)*16+yy%16,0,234,(frame<<2)]));anchors.append([xx,yy,frame])
        mask=[[not bool(tfa[(result[(y+dy)*W+x+dx]&1023)*3]&16)for dx in range(8)]for dy in range(8)]
        assert mask==variant['rotated_nonwater_underlay_mask']
        mixed.append({'replaced_proposed_group_index':idx,'variant':variant['id'],'clockwise_degrees':variant['turn_clockwise'],'x':x,'y':y,'width':8,'height':8,'anchors':anchors,'native_nonwater_mask':mask})
    pool=[chunks[i:i+512]for i in range(0,len(chunks),512)];indices={}
    for i,c in enumerate(pool):indices.setdefault(c,i)
    output=bytearray(mapdata)
    for i in range(36864):
        sc,ci=divmod(i,256);x=sc%12*256+ci%16*16;y=sc//12*256+ci//16*16;tile=array('H')
        for dy in range(16):tile.extend(result[(y+dy)*W+x:(y+dy)*W+x+16])
        b=tile.tobytes()
        if b not in indices:indices[b]=len(pool);pool.append(b)
        struct.pack_into('<H',output,i*2,indices[b])
    a.output.mkdir(parents=True);shutil.copytree(a.base/'patch',a.output/'patch')
    (a.output/'patch/u7chunks').write_bytes(b''.join(pool));(a.output/'patch/u7map').write_bytes(output);(a.output/'patch/shapes.vga').write_bytes(graphics)
    for sc,entries in additions.items():
        name=f'u7ifix{sc:02x}';data=(a.base/'patch'/name).read_bytes();members=read_flex(data)
        for ci,records in entries.items():members[ci]+=b''.join(records)
        (a.output/'patch'/name).write_bytes(write_flex(members,data[:128]))
    # Keep the source Usecode handler for immutable ice even if future usecode
    # explicitly activates one of these new static pieces: same shape234.
    hashes={p.relative_to(a.output/'patch').as_posix():sha(p.read_bytes())for p in (a.output/'patch').rglob('*')if p.is_file()}
    manifest.update(stage='WP7_MIXED_ROTATED_ICE_PROPOSAL_ONLY',installable_for_compatibility_testing=False,output_sha256=hashes)
    (a.output/'candidate-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');(a.output/'.incomplete').write_text('REVIEW ONLY - DO NOT INSTALL\n')
    (a.output/'private-rotated-placements.json').write_text(json.dumps(mixed,indent=2)+'\n')
    kept=[g for i,g in enumerate(groups)if i not in selected];(a.output/'private-original-placements.json').write_text(json.dumps(kept,indent=2)+'\n')
    report={'scope':'MIXED_ROTATIONS_PROPOSAL_ONLY','installed':False,'original_authored_groups':len(kept),'rotated_groups':len(mixed),'variants_each':7,'rotated_IFIX_pieces':84,'total_proposed_groups':62,'new_native_frames':slots,'original_frames0_25_unchanged':True,'original_reflections32_57_materialized':True,'sparse_graphics_nonempty_shape_entries':[234],'shape_id':234,'TFA_dimensions_metadata_files_unchanged':True,'graphics_frame_count':64,'native_auto_no_bit5_frame_reflection':True,'original_existing_IFIX_records_preserved':True,'changed_IFIX_superchunks':len(additions),'native_collision':'PENDING_SEPARATE_RECEIPT','WP7':'OPEN','WP8':'HELD'}
    (a.output/'mix-stage.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))

if __name__=='__main__':main()
