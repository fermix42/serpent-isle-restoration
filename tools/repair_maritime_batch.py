"""Repair owner-reported maritime artwork families using conventional resources.

Private native renders and original assets are inputs, never public outputs.
Keep shared templates, original sprite frames, gameplay scripts and saves intact.
"""
import argparse,hashlib,json,math,struct,shutil,zlib
from array import array
from collections import deque,Counter
from functools import lru_cache
from pathlib import Path
from refine_native_coastline import grid,W
from native_resources import read_flex,write_flex
from read_world_records import WorldRecords
from owner_surface_protection import NATURAL
from mix_rotated_northern_ice import frames,pack_frames


def digest(b):return hashlib.sha256(b).hexdigest()
def smooth(v):
 v=max(0.,min(1.,v));return v*v*(3-2*v)


def edt_line(f):
 """Exact squared Euclidean lower envelope (not a chamfer approximation)."""
 n=len(f);v=[0]*n;z=[-1e30]+[1e30]*n;k=0
 for q in range(1,n):
  s=((f[q]+q*q)-(f[v[k]]+v[k]*v[k]))/(2*(q-v[k]))
  while s<=z[k]:
   k-=1;s=((f[q]+q*q)-(f[v[k]]+v[k]*v[k]))/(2*(q-v[k]))
  k+=1;v[k]=q;z[k]=s;z[k+1]=1e30
 out=array('I',[0])*n;k=0
 for q in range(n):
  while z[k+1]<q:k+=1
  out[q]=(q-v[k])**2+f[v[k]]
 return out


def euclidean(land):
 d=array('I',[100000000])*(W*W)
 for y in range(W):d[y*W:(y+1)*W]=edt_line([0 if b else 100000000 for b in land[y*W:(y+1)*W]])
 for x in range(W):
  col=edt_line(d[x::W]);d[x::W]=col
 return d


def png_indexed(path):
 """Read native indexed PNGs without optional image-package dependencies."""
 data=path.read_bytes();assert data[:8]==b'\x89PNG\r\n\x1a\n';p=8;packed=b''
 while p<len(data):
  n=struct.unpack_from('>I',data,p)[0];kind=data[p+4:p+8];b=data[p+8:p+8+n];assert zlib.crc32(kind+b)==struct.unpack_from('>I',data,p+8+n)[0];p+=n+12
  if kind==b'IHDR':w,h,dep,mode,c,f,inter=struct.unpack('>IIBBBBB',b);assert(dep,mode,c,f,inter)==(8,3,0,0,0)
  elif kind==b'IDAT':packed+=b
 raw=zlib.decompress(packed);out=bytearray();prev=bytearray(w)
 for y in range(h):
  start=y*(w+1);f=raw[start];row=bytearray(raw[start+1:start+1+w])
  for x in range(w):
   a=row[x-1]if x else 0;b=prev[x];c=prev[x-1]if x else 0
   if f==1:val=a
   elif f==2:val=b
   elif f==3:val=(a+b)//2
   elif f==4:
    v=a+b-c;ds=[abs(v-a),abs(v-b),abs(v-c)];val=(a,b,c)[ds.index(min(ds))]
   else:assert f==0;val=0
   row[x]=(row[x]+val)&255
  out.extend(row);prev=row
 return w,h,out


def decode_frame(b):
 right,left,above,below=struct.unpack_from('<4h',b);w=left+right+1;h=above+below+1;pix=bytearray([255])*(w*h);p=8
 while True:
  scan=struct.unpack_from('<H',b,p)[0];p+=2
  if not scan:break
  x,y=struct.unpack_from('<2h',b,p);p+=4;n=scan>>1;row=bytearray()
  if not scan&1:row.extend(b[p:p+n]);p+=n
  else:
   while len(row)<n:
    code=b[p];p+=1;k=code>>1
    if code&1:row.extend([b[p]]*k);p+=1
    else:row.extend(b[p:p+k]);p+=k
  i=(y+above)*w+x+left;pix[i:i+n]=row
 return w,h,pix


def infill_frame(w,h,pix,right,below):
 out=bytearray(struct.pack('<4h',right,w-1-right,h-1-below,below))
 for y in range(h):
  x=0
  while x<w:
   while x<w and pix[y*w+x]==255:x+=1
   start=x
   while x<w and pix[y*w+x]!=255:x+=1
   if x>start:out.extend(struct.pack('<Hhh',2*(x-start),start-(w-1-right),y-(h-1-below)));out.extend(pix[y*w+start:y*w+x])
 return bytes(out)+b'\0\0'


def black_components(counts,world,tfa):
 visited=bytearray(W*W);out=[]
 for i,n in enumerate(counts):
  if n<8 or visited[i]:continue
  q=deque([i]);visited[i]=1;cells=[]
  while q:
   p=q.popleft();cells.append(p);x=p%W
   for j in(p-W if p>=W else p,p+W if p<W*(W-1)else p,p-1 if x else p,p+1 if x<W-1 else p):
    if counts[j]>=8 and not visited[j]:visited[j]=1;q.append(j)
  if not 1<=len(cells)<=64 or max(counts[i]for i in cells)<64:continue
  x0=min(i%W for i in cells);x1=max(i%W for i in cells);y0=min(i//W for i in cells);y1=max(i//W for i in cells)
  floors=sum(world[i]in(4144,5168)for i in cells)
  if not floors or floors/len(cells)<.65:continue
  if not any(tfa[(world[y*W+x]&1023)*3]&16 for y in range(max(0,y0-4),min(W,y1+9))for x in range(max(0,x0-4),min(W,x1+9))):continue
  out.append({'bounds':[x0,y0,x1,y1],'cells':[[i%W,i//W]for i in cells],'black_pixels':sum(counts[i]for i in cells)})
 return out


def main():
 ap=argparse.ArgumentParser(description=__doc__)
 for n in('base','static','native-images','native-black-counts','output'):ap.add_argument('--'+n,type=Path,required=True)
 a=ap.parse_args();root=Path(__file__).resolve().parents[3]/'test-output';assert not a.output.exists()and a.output.resolve().is_relative_to(root)
 raw=(a.base/'candidate-manifest.json').read_bytes();assert digest(raw)=='3be341f7c1543548b0ff98ef340bcc0ad22b57423303585a71c221be41f7a809';m=json.loads(raw)
 for n,h in m['output_sha256'].items():assert digest((a.base/'patch'/n).read_bytes())==h,n
 chunks=(a.base/'patch/u7chunks').read_bytes();md=(a.base/'patch/u7map').read_bytes();before=grid(md,chunks);after=array('H',before);tfa=(a.static/'tfa.dat').read_bytes();src=read_flex((a.static/'shapes.vga').read_bytes());idx=WorldRecords(a.static)
 # Warm-water artwork, never cold water or decorative scenery.
 palette=read_flex((a.static/'palettes.flx').read_bytes())[0];pixels={}
 for sh in(2,8,19,20,26,30,64,65):
  b=src[sh]
  for f in range(min(32,len(b)//64)):
   tile=b[f*64:f*64+64]
   if set(tile)<=(set(range(73,83))|set(range(224,232))):pixels[sh+f*1024]=tile
 pixels.pop(8+14*1024,None);assert pixels[8200]==bytes([80])*64
 flats={s for s,b in enumerate(src[:1024])if len(b)>=64 and struct.unpack_from('<I',b)[0]!=len(b)}
 natural={s for s in flats if idx.names[s]in NATURAL and not tfa[s*3]&16}
 mountains={s for s in range(1024)if idx.names[s]in('mountain','snow mountain')and tfa[s*3]&8 and tfa[s*3]>>5>0}
 land=bytearray(v&1023 in natural for v in before);mountain_body=bytearray(W*W)
 for i,v in enumerate(before):
  if v&1023 in mountains:
   x,y=i%W,i//W;c=tfa[(v&1023)*3+2];dx=1+(c&7);dy=1+((c>>3)&7)
   for yy in range(max(0,y-dy+1),y+1):
    land[yy*W+max(0,x-dx+1):yy*W+x+1]=bytes([1])*min(dx,x+1);mountain_body[yy*W+max(0,x-dx+1):yy*W+x+1]=bytes([1])*min(dx,x+1)
 allowed=bytearray(bool(tfa[(v&1023)*3]&16)or idx.names[v&1023]in('waves','surf')for v in before)
 for i,v in enumerate(land):
  if v:allowed[i]=0
 ocean=bytearray(W*W);q=deque()
 for i in list(range(W))+list(range((W-1)*W,W*W))+[y*W+x for y in range(W)for x in(0,W-1)]:
  if allowed[i]and not ocean[i]:ocean[i]=1;q.append(i)
 while q:
  i=q.popleft();x=i%W
  for j in(i-W if i>=W else i,i+W if i<W*(W-1)else i,i-1 if x else i,i+1 if x<W-1 else i):
   if allowed[j]and not ocean[j]:ocean[j]=1;q.append(j)
 print('Connected ocean',sum(ocean),flush=True)
 distances=euclidean(land);print('Exact Euclidean coast field complete',flush=True)
 original_chunks=(a.static/'u7chunks').read_bytes();uses=Counter(struct.unpack('<36864H',(a.static/'u7map').read_bytes()));full=[]
 for pointer,count in uses.items():
  cells=struct.unpack_from('<256H',original_chunks,pointer*512)
  if set(v&1023 for v in cells)<={19,30}:full.append((count,pointer,cells))
 _,donor,atlas=max(full);words=sorted(pixels);bg=tuple(palette[240:243]);features=[tuple(palette[p*3+c]-bg[c]for p in pixels[w]for c in range(3))for w in words];cross=[[sum(x*y for x,y in zip(u,v))for v in features]for u in features];norm=[cross[i][i]for i in range(len(words))];wi={w:i for i,w in enumerate(words)}
 @lru_cache(None)
 def blend(first,second,level):
  if level<=0:return first
  if level>=32:return second
  ai,bi=wi[first],wi[second];return words[min(range(len(words)),key=lambda j:(32*norm[j]-2*((32-level)*cross[j][ai]+level*cross[j][bi]),words[j]))]
 changes=[];flecks=[]
 for i,old in enumerate(before):
  x,y=i%W,i//W;native=old&32767
  if y<1400 or not ocean[i]:continue
  if old&1023==6:
   native=8200;flecks.append([x,y,old])
  if native not in pixels:continue
  d=math.sqrt(distances[i]);warp=9*math.sin(x/47+y/61)+6*math.sin(x/83-y/39)+4*math.sin(x/19+y/31)
  strength=smooth((d-1)/9)*(1-smooth((d-(42+warp))/(55+warp/3)));target=blend(8200,atlas[y%16*16+x%16]&32767,round(32*strength))
  # A smooth northern join keeps accepted cold scenery and its transition intact.
  weight=smooth((y-1400)/128);new=blend(native,target,round(32*weight))
  if new!=old:after[i]=new;changes.append([x,y,old,new])
 assert 0<len(flecks)<=52;print('Connected southern ice flecks',len(flecks),flush=True)
 # Reconcile the single roof-only decorative assembly. It existed in original
 # water as well: no claim that map separation created its original placement.
 roof_only=[];roof_count=0;removed=[];ifix_changes={}
 for sc in range(144):
  n=f'u7ifix{sc:02x}';b=(a.base/'patch'/n).read_bytes();members=read_flex(b);modified=False
  for ci,mem in enumerate(members):
   keep=bytearray()
   for p in range(0,len(mem),4):
    rec=mem[p:p+4];sh=rec[2]+(rec[3]&3)*256;fr=rec[3]>>2;x=sc%12*256+ci%16*16+(rec[0]>>4);y=sc//12*256+ci//16*16+(rec[0]&15);z=rec[1]&15
    if idx.names[sh]in('mountain','snow mountain')and z>0:
     roof_count+=1;c=tfa[sh*3+2];dx=1+(c&7);dy=1+((c>>3)&7)
     if all(ocean[yy*W+xx]for yy in range(y-dy+1,y+1)for xx in range(x-dx+1,x+1)):
      roof_only.append([x,y,z,sh,fr])
    if (x,y,z,sh,fr)in((2207,1007,5,983,3),(2207,999,5,969,6),(2199,1007,5,983,9),(2199,999,5,969,0)):
     removed.append([x,y,z,sh,fr]);modified=True
    else:keep.extend(rec)
   members[ci]=bytes(keep)
  if modified:ifix_changes[n]=(members,b[:128])
 assert len(removed)==4 and sorted(roof_only)==sorted(removed), 'Every matching roof-only assembly needs a disposition'
 # Require a completely black8x8 tile: tiny native dark outline seams are not
 # missing cliff faces. Native-render scan excludes large void allocations.
 counts=a.native_black_counts.read_bytes();assert len(counts)==W*W;holes=black_components(counts,before,tfa);assert len(holes)==4
 patchraw=(a.base/'patch/shapes.vga').read_bytes();patchsh=read_flex(patchraw);original_frames=frames(src[195]);assert len(original_frames)==12 and not patchsh[195]
 dw,dh,dp=decode_frame(frames(src[395])[5]);sample=None
 for yy in range(8,dh-16):
  for xx in range(8,dw-16):
   tile=bytes(dp[(yy+k)*dw+xx+j]for k in range(8)for j in range(8))
   if not set(tile)&({0,255}|set(range(224,256))):sample=tile;break
  if sample:break
 assert sample is not None
 newframes=[];infill=[]
 for k,hole in enumerate(holes):
  x0,y0,x1,y1=hole['bounds'];black_bounds=list(hole['bounds']);sc=y0//256*12+x0//256
  iw,ih,ip=png_indexed(a.native_images/f'u7map{sc:02x}.png');assert(iw,ih)==(2048,2048)
  seed=next((yy%2048)*2048+xx%2048 for yy in range(y0*8,(y1+1)*8)for xx in range(x0*8,(x1+1)*8)if ip[(yy%2048)*2048+xx%2048]==0)
  component={seed};pending=deque([seed]);gap_colors={0}|set(range(73,83))|set(range(224,232))
  while pending and len(component)<10000:
   at=pending.popleft();xx=at%2048;yy=at//2048
   for j in(at-1 if xx else at,at+1 if xx<2047 else at,at-2048 if yy else at,at+2048 if yy<2047 else at):
    if ip[j]in gap_colors and j not in component:component.add(j);pending.append(j)
  closed=len(component)<4096 and not pending
  if closed:
   bx=sc%12*256;by=sc//12*256;x0=bx+min(i%2048 for i in component)//8;x1=bx+max(i%2048 for i in component)//8;y0=by+min(i//2048 for i in component)//8;y1=by+max(i//2048 for i in component)//8
  else:component={(yy%2048)*2048+xx%2048 for yy in range(y0*8,(y1+1)*8)for xx in range(x0*8,(x1+1)*8)if ip[(yy%2048)*2048+xx%2048]==0}
  width=(x1-x0+1)*8;height=(y1-y0+1)*8;pix=bytearray([255])*(width*height);images={sc:ip};painted=0
  for y in range(height):
   for x in range(width):
    wx=x0*8+x;wy=y0*8+y;sc=wy//2048*12+wx//2048
    if sc not in images:
     iw,ih,ip=png_indexed(a.native_images/f'u7map{sc:02x}.png');assert(iw,ih)==(2048,2048);images[sc]=ip
    if wy%2048*2048+wx%2048 in component:
     pix[y*width+x]=sample[((wy%8)*8)+(wx%8)];painted+=1
  safe=[(xx,yy)for yy in range(max(3,y1-12),min(W,y1+13))for xx in range(max(3,x1-12),min(W,x1+13))if xx%4==3 and yy%4==3 and all(mountain_body[j*W+i]for j in range(yy-3,yy+1)for i in range(xx-3,xx+1))];assert safe
  # Keep the collision footprint wholly inside existing solid mountain bodies.
  # Lift1 orders infill above ground sprites; adjusted origins retain exact
  # world-pixel alignment and finish at the existing roof-cap top (lift6).
  ax,ay=min(safe,key=lambda v:((v[0]-x1)**2+(v[1]-y1)**2,v));frame=12+k;newframes.append(infill_frame(width,height,pix,(x1-ax)*8+4,(y1-ay)*8+4));n=f'u7ifix{ay//256*12+ax//256:02x}'
  if n not in ifix_changes:
   b=(a.base/'patch'/n).read_bytes();ifix_changes[n]=(read_flex(b),b[:128])
  members,_=ifix_changes[n];ci=ay%256//16*16+ax%256//16;record=bytes([(ax%16)*16+ay%16,1,195,frame<<2]);assert record not in [members[ci][i:i+4]for i in range(0,len(members[ci]),4)];members[ci]+=record
  infill.append({**hole,'bounds':[x0,y0,x1,y1],'source_black_bounds':black_bounds,'closed_black_and_water_gap':closed,'source_gap_palette_counts':dict(Counter(ip[i]for i in component)),'anchor':[ax,ay,1],'shape':195,'frame':frame,'painted_pixels':painted})
 patchsh[195]=pack_frames(original_frames+newframes);assert frames(patchsh[195])[:12]==original_frames
 # Preserve every unedited map pointer, including byte-identical duplicate IDs.
 pool=[chunks[i:i+512]for i in range(0,len(chunks),512)];lookup={}
 for i,b in enumerate(pool):lookup.setdefault(b,i)
 outmap=bytearray(md);pointers=0
 for i in range(36864):
  sc,ci=divmod(i,256);x=sc%12*256+ci%16*16;y=sc//12*256+ci//16*16;tile=array('H')
  for yy in range(16):tile.extend(after[(y+yy)*W+x:(y+yy)*W+x+16])
  b=tile.tobytes();old=struct.unpack_from('<H',md,i*2)[0]
  if b==chunks[old*512:(old+1)*512]:continue
  if b not in lookup:assert len(pool)<65536;lookup[b]=len(pool);pool.append(b)
  struct.pack_into('<H',outmap,i*2,lookup[b]);pointers+=1
 a.output.mkdir();shutil.copytree(a.base/'patch',a.output/'patch');p=a.output/'patch';(p/'u7chunks').write_bytes(b''.join(pool));(p/'u7map').write_bytes(outmap);(p/'shapes.vga').write_bytes(write_flex(patchsh,patchraw[:128]))
 for n,(members,header)in ifix_changes.items():(p/n).write_bytes(write_flex(members,header))
 hashes={n:digest((p/n).read_bytes())for n in m['output_sha256']};report={'status':'CANDIDATE_NATIVE_VALIDATION_PENDING','baseline_manifest':digest(raw),'warm_water_changes':len(changes),'southern_ice_flecks':len(flecks),'native_full_map_black_scan_components':len(holes),'native_roof_objects_scanned':roof_count,'roof_only_over_water':roof_only,'removed_decorative_roof_records':removed,'infill':infill,'shared_terrain_prefix_preserved':True,'new_templates':len(pool)-len(chunks)//512,'changed_map_pointers':pointers,'changed_payloads':[n for n,h in hashes.items()if h!=m['output_sha256'][n]],'gameplay_resources_unchanged':True,'northern_water_unchanged_y_below1400':True,'WP7':'CLOSED_ACCEPTED','WP8':'OPEN'}
 m.update(stage='WP8_OWNER_BATCH_MARITIME_ARTWORK_CORRECTIONS',output_sha256=hashes,maritime_batch=report);(a.output/'candidate-manifest.json').write_text(json.dumps(m,indent=2)+'\n');(a.output/'private-water-changes.json').write_text(json.dumps(changes));(a.output/'private-flecks.json').write_text(json.dumps(flecks));(a.output/'private-infill.json').write_text(json.dumps(infill,indent=2));(a.output/'correction-stage.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)

if __name__=='__main__':main()
