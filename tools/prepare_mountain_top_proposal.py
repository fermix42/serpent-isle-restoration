"""Compose a review-only Map00 mountain-roof proposal from an audited private plan.

Uses conventional native FLEX/IFIX v2, sparse RLE artwork and immutable-prefix
terrain generation. Reads original assets; never installs or edits saves/settings.
The private plan and native imagery are required inputs, not public assets.
"""
import argparse
from pathlib import Path
from array import array
from collections import defaultdict, Counter
import struct, json, shutil, hashlib
from native_resources import read_flex, write_flex
from mix_rotated_northern_ice import frames, pack_frames
from repair_maritime_batch import decode_frame


def decode_shape(blob):
    result = []
    for raw in frames(blob):
        w, h, pixels = decode_frame(raw)
        _, left, above, _ = struct.unpack_from('<4h', raw)
        result.append(dict(width=w, height=h, xleft=left, yabove=above, pixels=pixels))
    return result


def encode_shape(records):
    """Native literal RLE rows; preserve source indices and transparency."""
    encoded = []
    for w, h, left, above, pixels in records:
        raw = bytearray(struct.pack('<4h', w-left-1, left, above, h-above-1))
        for y in range(h):
            x = 0
            while x < w:
                while x < w and pixels[y*w+x] == 255:
                    x += 1
                start = x
                while x < w and pixels[y*w+x] != 255:
                    x += 1
                if x > start:
                    raw.extend(struct.pack('<Hhh', (x-start)<<1, start-left, y-above))
                    raw.extend(pixels[y*w+start:y*w+x])
        encoded.append(bytes(raw)+bytes(2))
    return pack_frames(encoded)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('research', 'base', 'static', 'output'):
        parser.add_argument('--'+name, type=Path, required=True)
    args = parser.parse_args()
    r, base, s, out = (getattr(args, key).resolve() for key in ('research', 'base', 'static', 'output'))
    repository = Path(__file__).resolve().parents[1]
    if out.exists() or out.parent != r or r.is_relative_to(repository) or r.is_relative_to(s.parent):
        raise ValueError('Use a fresh child of the private research directory, outside source/game trees')
    expected = '2fcff7181b024800a22d8fae572f9df4330cdc40d2502e042810a6be000d34d0'
    if hashlib.sha256((base/'candidate-manifest.json').read_bytes()).hexdigest() != expected:
        raise ValueError('Expected unchanged current installed geographic baseline')
    manifest = json.loads((base/'candidate-manifest.json').read_text())
    for name, digest in manifest['output_sha256'].items():
        if hashlib.sha256((base/'patch'/name).read_bytes()).hexdigest() != digest:
            raise ValueError('Baseline resource changed: '+name)
    inputs = json.loads((r/'proposal-inputs.json').read_text())
    if inputs['base_manifest_sha256'] != expected:
        raise ValueError('Private plan belongs to another baseline')
    for name, digest in inputs['files'].items():
        if hashlib.sha256((r/name).read_bytes()).hexdigest() != digest:
            raise ValueError('Private plan/native pixel input changed: '+name)
    for name, digest in inputs['static_files'].items():
        if hashlib.sha256((s/name).read_bytes()).hexdigest() != digest:
            raise ValueError('Original reference resource changed: '+name)
    W = 3072
    if (r/'baseline-pixel-indices.bin').stat().st_size != W*W*64:
        raise ValueError('Unexpected native pixel-coordinate layout')
    for name in ('proposed-roof-mask.bin', 'proposed-ceiling-mask.bin'):
        data = (r/name).read_bytes()
        if len(data) != W*W or set(data)-{0,1}:
            raise ValueError('Invalid exact-tile mask: '+name)
    out.mkdir(parents=True)
    (out/'.incomplete').write_text('Review-only proposal; owner visual approval required.\n')
    pal=read_flex((s/'palettes.flx').read_bytes())[0];black={i for i in range(256)if pal[i*3:i*3+3]==bytes(3)}|{255}
    orig=read_flex((s/'shapes.vga').read_bytes());patch=read_flex((base/'patch/shapes.vga').read_bytes());members=patch+[b'']*(1200-len(patch));tfa=bytearray((s/'tfa.dat').read_bytes());tfa.extend(bytes(3600-len(tfa)))
    mask=bytearray((r/'proposed-roof-mask.bin').read_bytes())
    # Projected native faces remain pixel-exact; black roof pixels are replaceable.
    import mmap
    color_file=(r/'baseline-pixel-indices.bin').open('rb');native_colors=mmap.mmap(color_file.fileno(),0,access=mmap.ACCESS_READ)
    occ={};alpha_cache={};dec={}
    for x,y,z,sh,fr in json.loads((r/'original-mountain-faces.json').read_text()):
     if z>5:continue
     # Native324:4 is only a pink perimeter with transparent interior, not a
     # mountain face. Preserve its underlying record, but cover its marker art.
     if (sh,fr&31)==(324,4):continue
     if sh not in dec:dec[sh]=decode_shape(patch[sh]if sh<len(patch)and patch[sh]else orig[sh])
     if fr&31>=len(dec[sh]):continue
     f=dec[sh][fr&31];fw,fh=f['width'],f['height'];left,above=f['xleft'],f['yabove'];pixels=f['pixels']
     if all(v in black for v in pixels):continue
     if fr&32:
      pixels=bytes(pixels[xx*fw+yy]for yy in range(fw)for xx in range(fh));fw,fh=fh,fw;left,above=above,left
     ox=(x+1)*8-1-4*z-left;oy=(y+1)*8-1-4*z-above;key=(sh,fr,ox%8,oy%8)
     if key not in alpha_cache:
      am={}
      for py in range(fh):
       for px in range(fw):
        v=pixels[py*fw+px]
        if v==255:continue
        gx,gy=ox%8+px,oy%8+py;tk=gx//8,gy//8;am.setdefault(tk,[]).append(((gy%8)*8+gx%8,v))
      alpha_cache[key]=am
     for (dx,dy),entries in alpha_cache[key].items():
      xx,yy=ox//8+dx,oy//8+dy
      if 0<=xx<W and 0<=yy<W and mask[yy*W+xx]:
       i=yy*W+xx;actual=native_colors[i*64:(i+1)*64];bits=sum(1<<bit for bit,v in entries if actual[bit]==v)
       if bits:occ[i]=occ.get(i,0)|bits
    native_colors.close();color_file.close()
    print('projected face guards',len(occ),flush=True)
    protected=array('Q',[0])*(W*W)
    for i,bits in occ.items():protected[i]=bits
    with (out/'private-protected-face-pixels.bin').open('wb')as f:protected.tofile(f)
    del protected

    # Native BG authored ridge arrangement, rendered with SI's equivalent native art.
    donors=[]
    for file in ('native-bg-ridge-donor.json','native-si-snow-donor.json'):
     a=json.loads((r/file).read_text());x0,y0,x1,y1=a['macro_bounds'];donors.append((x1-x0+1,y1-y0+1,{(x-x0,y-y0):(sh,fr)for x,y,sh,fr in a['cells']}))
    # Climate follows the nearest original natural surface/snow-roof seeds.
    from collections import deque
    from read_world_records import WorldRecords
    idx=WorldRecords(s);coldsh={i for i,n in enumerate(idx.names[:1024])if n in {'snow','ice','ice ice baby'}};warmsh={i for i,n in enumerate(idx.names[:1024])if n in {'grass','dirt','sand','sandy grass','rocky grass','swamp'}}
    old_dungeon=(r/'baseline-dungeon-metadata.bin').read_bytes()
    g=array('H');g.frombytes((r/'baseline-terrain.bin').read_bytes());climate=bytearray(384*384);q=deque()
    for by in range(384):
     for bx in range(384):
      words={g[(by*8+yy)*W+bx*8+xx]&1023 for yy in range(8)for xx in range(8)if not old_dungeon[(by*8+yy)*W+bx*8+xx]};v=2 if words&coldsh else 1 if words&warmsh else 0
      if v:i=by*384+bx;climate[i]=v;q.append(i)
    for x,y,z,sh,fr in json.loads((r/'original-mountain-tops.json').read_text()):
     if sh in{436,437,444,448,466,477}:i=y//8*384+x//8;climate[i]=2;q.append(i)
    while q:
     i=q.popleft();x,y=i%384,i//384
     for j in(i-1 if x else i,i+1 if x<383 else i,i-384 if y else i,i+384 if y<383 else i):
      if not climate[j]:climate[j]=climate[i];q.append(j)
    (out/'private-roof-climate.bin').write_bytes(climate)
    framekeys={};newframes=defaultdict(list);shapeids={};add=defaultdict(lambda:defaultdict(list));placements=[];cache={}
    for sh in (180,182,183,324,969,983,436,437,444,448,466,477):cache[sh]=decode_shape(orig[sh])
    # Normalize native one-pixel overhangs into exact 64-pixel cells, without scaling.
    for sh,ds in cache.items():
     for f in ds:
      fw,fh=f['width'],f['height'];px=f['pixels'];norm=bytearray()
      for yy in range(64):
       for xx in range(64):
        sx=min(fw-1,max(0,xx+f['xleft']-63));sy=min(fh-1,max(0,yy+f['yabove']-63));v=px[sy*fw+sx]
        if v==255:
         v=next((px[min(fh-1,max(0,sy+dy))*fw+min(fw-1,max(0,sx+dx))]for dy,dx in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1))if px[min(fh-1,max(0,sy+dy))*fw+min(fw-1,max(0,sx+dx))]!=255),73)
        norm.append(v)
      f.update(width=64,height=64,pixels=norm)

    snow_options=[(sh,fr)for sh in(436,437,444,448,466,477)for fr in range(len(cache[sh]))if not(sh==436 and fr==0)]
    # Exact native pixels, deterministic matching; no new palette colors or scaling.
    def edge_cost(a,b,horizontal):
     pa=cache[a[0]][a[1]]['pixels'];pb=cache[b[0]][b[1]]['pixels'];total=0
     for k in range(64):
      va=pa[k*64+63]if horizontal else pa[63*64+k];vb=pb[k*64]if horizontal else pb[k]
      total+=sum((pal[va*3+j]-pal[vb*3+j])**2 for j in range(3))
     return total
    lr={(a,b):edge_cost(a,b,True)for a in snow_options for b in snow_options};ud={(a,b):edge_cost(a,b,False)for a in snow_options for b in snow_options}
    scale=sorted(lr.values())[len(lr)//2]//5+1;coldchoices={}
    for my in range(384):
     for mx in range(384):
      if climate[my*384+mx]!=2 or not any(any(mask[(my*8+j)*W+mx*8:(my*8+j)*W+mx*8+8])for j in range(8)):continue
      left=coldchoices.get((mx-1,my));up=coldchoices.get((mx,my-1))
      def score(t):
       jitter=((mx*73856093^my*19349663^t[0]*83492791^t[1]*2654435761)&0xffff)%scale
       return (lr[left,t]if left else 0)+(ud[up,t]if up else 0)+jitter+scale*int(t==left or t==up)
      coldchoices[mx,my]=min(snow_options,key=score)
    print('native snow texture choices',len(coldchoices),flush=True)

    def emit(x,y,n):
     cells=[mask[(y+j)*W+x+k]for j in range(n)for k in range(n)]
     if not any(cells):return
     if not all(cells):
      assert n>1
      for dy in (0,n//2):
       for dx in (0,n//2):emit(x+dx,y+dy,n//2)
      return
     bx,by=x//8*8,y//8*8;h=(bx*73856093^by*19349663)&0xffffffff
     # Exact native artwork; no rotated/scaled/generated texture pixels.
     dw,dh,donor=donors[0];sh,fr=coldchoices.get((bx//8,by//8),donor[(bx//8)%dw,(by//8)%dh]);f=cache[sh][fr];fw,fh=f['width'],f['height'];assert fw==fh==64
     pix=bytes(f['pixels'][(y-by)*8*64+(x-bx)*8+yy*64+xx]for yy in range(n*8)for xx in range(n*8))
     pix=bytearray(pix)
     for py in range(n*8):
      for px in range(n*8):
       gx,gy=x*8+px,y*8+py
       if occ.get(gy//8*W+gx//8,0)&(1<<((gy%8)*8+gx%8)):pix[py*n*8+px]=255
     if all(v==255 for v in pix):return
     key=(n,bytes(pix))
     if key not in framekeys:
      typ=(n,0);lst=newframes[typ];idx=len(lst);grp=idx//32;frame=idx%32;sidkey=(typ,grp)
      if sidkey not in shapeids:shapeids[sidkey]=1200+len(shapeids)
      sid=shapeids[sidkey];lst.append(encode_shape([(n*8,n*8,n*8-5,n*8-5,pix)]));framekeys[key]=(sid,frame)
     sid,frame=framekeys[key];xx,yy=x+n-1+7,y+n-1+7;assert xx<W and yy<W;sc=yy//256*12+xx//256;ci=yy%256//16*16+xx%256//16
     add[sc][ci].append(bytes([((xx%16)<<4)|(yy%16),15])+struct.pack('<H',sid)+bytes([frame]));placements.append([xx,yy,15,sid,frame,n])
    for y in range(0,W,8):
     for x in range(0,W,8):
      if any(any(mask[(y+j)*W+x:(y+j)*W+x+8])for j in range(8)):emit(x,y,8)
    for (typ,grp),sid in shapeids.items():
     n=typ[0];lst=newframes[typ][grp*32:(grp+1)*32];fs=[frames(b)[0]for b in lst]
     while len(members)<=sid:members.append(b'')
     members[sid]=pack_frames(fs)
     while len(tfa)<(sid+1)*3:tfa.extend(bytes(3))
     tfa[sid*3:sid*3+3]=bytes([224,14,(n-1)|((n-1)<<3)])
    # Add native invisible ceilings only in demonstrated originally open cave rooms.
    # Their class remains ordinary building: original dungeon and ice metadata are untouched.
    ceilmask=(r/'proposed-ceiling-mask.bin').read_bytes();ceilids={};ceilplacements=[]
    def add_ceiling(x,y,n):
     vals=[ceilmask[(y+j)*W+x+k]for j in range(n)for k in range(n)]
     if not any(vals):return
     if not all(vals):
      for dy in(0,n//2):
       for dx in(0,n//2):add_ceiling(x+dx,y+dy,n//2)
      return
     if n not in ceilids:
      sid=len(members);ceilids[n]=sid;members.append(pack_frames([frames(orig[394])[0]]));tfa.extend(bytes([40,14,(n-1)|((n-1)<<3)]))
     sid=ceilids[n];xx,yy=x+n-1,y+n-1;sc=yy//256*12+xx//256;ci=yy%256//16*16+xx%256//16
     add[sc][ci].append(bytes([((xx%16)<<4)|(yy%16),15])+struct.pack('<H',sid)+bytes([0]));ceilplacements.append([xx,yy,15,sid,0,n])
    for y in range(0,W,8):
     for x in range(0,W,8):
      if any(any(ceilmask[(y+j)*W+x:(y+j)*W+x+8])for j in range(8)):add_ceiling(x,y,8)
    assert len(tfa)==len(members)*3 and len(members)<=2048
    print('native selective invisible ceilings',len(ceilplacements),'shape types',len(ceilids),flush=True)
    shutil.copytree(base/'patch',out/'patch');(out/'patch/shapes.vga').write_bytes(write_flex(members,(base/'patch/shapes.vga').read_bytes()[:128]));(out/'patch/tfa.dat').write_bytes(tfa)
    for sc,cs in add.items():
     p=base/'patch'/f'u7ifix{sc:02x}';b=p.read_bytes();ms=read_flex(b);converted=[]
     for ci,m in enumerate(ms):
      # Explicit 16-bit source shape conversion, preserve all original XYZ/frame.
      ex=b''.join(bytes([a,z])+struct.pack('<H',bb|((cc&3)<<8))+bytes([cc>>2])for a,z,bb,cc in [m[k:k+4]for k in range(0,len(m),4)])
      converted.append(ex+b''.join(cs.get(ci,[])))
     hdr=bytearray(b[:128]);struct.pack_into('<I',hdr,88,0xcc01);(out/'patch'/p.name).write_bytes(write_flex(converted,hdr))
    oc=bytearray((s/'occlude.dat').read_bytes());oc.extend(bytes((len(members)+7)//8-len(oc)))
    for sh in shapeids.values():oc[sh//8]|=1<<(sh%8)
    (out/'patch/occlude.dat').write_bytes(oc)
    # Restore exposed plinth background using the local native snow flats, not a roof.
    # Appended flat48 frames retain every original bit of void collision metadata.
    after=array('H',g);flat48=patch[48]if len(patch)>48 and patch[48]else orig[48];nf=len(flat48)//64;flat_frames={};cap_changes=[]
    for x,y,old in json.loads((r/'proposed-ground-cap-sites.json').read_text()):
     assert old==after[y*W+x]==48+5*1024
     choices=[]
     for dy in range(-12,13):
      for dx in range(-12,13):
       v=g[(y+dy)*W+x+dx];sh=v&1023;fr=(v>>10)&31
       if sh not in coldsh:continue
       blob=patch[sh]if sh<len(patch)and patch[sh]else orig[sh]
       if int.from_bytes(blob[:4],'little')in{len(blob),len(blob)-1}:continue
       tile=blob[fr*64:fr*64+64]
       if len(tile)==64:choices.append((dx*dx+dy*dy,dy,dx,int(v),tile))
     assert choices
     donor=min(choices);tile=donor[4]
     if tile not in flat_frames:flat_frames[tile]=nf+len(flat_frames)
     fr=flat_frames[tile];assert fr<32;after[y*W+x]=48+1024*fr;cap_changes.append([x,y,old,int(after[y*W+x]),x+donor[2],y+donor[1],donor[3]])
    members[48]=flat48+b''.join(flat_frames.keys());(out/'patch/shapes.vga').write_bytes(write_flex(members,(base/'patch/shapes.vga').read_bytes()[:128]))
    chunks=(base/'patch/u7chunks').read_bytes();pool=[chunks[i:i+512]for i in range(0,len(chunks),512)];lookup={b:i for i,b in enumerate(pool)};md=bytearray((base/'patch/u7map').read_bytes())
    for i in range(36864):
     sc,ci=divmod(i,256);x=sc%12*256+ci%16*16;y=sc//12*256+ci//16*16;t=array('H')
     for yy in range(16):t.extend(after[(y+yy)*W+x:(y+yy)*W+x+16])
     b=t.tobytes()
     original_pointer=struct.unpack_from('<H',md,i*2)[0]
     if b==pool[original_pointer]:continue
     if b not in lookup:lookup[b]=len(pool);pool.append(b)
     struct.pack_into('<H',md,i*2,lookup[b])
    (out/'patch/u7map').write_bytes(md);(out/'patch/u7chunks').write_bytes(b''.join(pool));(out/'private-ceiling-placements.json').write_text(json.dumps(ceilplacements,indent=2));(out/'private-ground-cap-changes.json').write_text(json.dumps(cap_changes,indent=2));print('plinth cells',len(cap_changes),'new snow flats',len(flat_frames),'new immutable-prefix terrain templates',len(pool)-len(chunks)//512,flush=True)
    sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();m=json.loads((base/'candidate-manifest.json').read_text());m['mountain_top_proposal']={'intentional_visual_enhancement':True,'approval':'PENDING_OWNER_VISUAL_REVIEW','parent_manifest_sha256':expected,'recipe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'private_input_receipt_sha256':hashlib.sha256((r/'proposal-inputs.json').read_bytes()).hexdigest(),'visible_roof_lift':15,'new_ceiling_lift':15,'new_ceiling_floor_cells':sum(ceilmask),'original_roofs_retained':True,'Map01_unchanged':True};m.update(stage='WP8_MAP00_MOUNTAIN_TOP_PROPOSAL_PENDING_VISUAL_APPROVAL',installable_for_compatibility_testing=False);m['output_sha256']={p.relative_to(out/'patch').as_posix():sha(p)for p in (out/'patch').rglob('*')if p.is_file()};(out/'candidate-manifest.json').write_text(json.dumps(m,indent=2));(out/'.incomplete').write_text('Review-only mountain-top proposal. Owner visual approval required before installation.');(out/'private-roofs.json').write_text(json.dumps(placements));print('Map00 tiles',sum(mask),'new shapes',len(shapeids),'roof objects',len(placements))


if __name__ == "__main__":
    main()
