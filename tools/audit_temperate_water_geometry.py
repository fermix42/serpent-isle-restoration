"""Detect enclosed rectangular water holes/islands independently of the generator.

Classify actual original flat pixels, not template IDs. Report rectangles at
least eight world tiles in both dimensions, completely bordered by the opposite
water texture, touching the revised or preceding restored-water treatment.
This diagnostic complements native rendering and owner visual review.
"""
from pathlib import Path
from collections import deque
import struct,json,sys
sys.path.insert(0,'restoration/serpent-isle-restoration/tools');from refine_native_coastline import grid,W
import argparse
parser=argparse.ArgumentParser(description='Audit large enclosed rectangles in native warm-water flat artwork; read-only inputs, private output.')
for name in ('before','after','static','previous-changes','output'):
 parser.add_argument('--'+name,type=Path,required=True)
a=parser.parse_args();P=Path
if a.output.exists() or not a.output.resolve().is_relative_to(Path(__file__).resolve().parents[3]/'test-output'):
 raise ValueError('Fresh private workspace output required')
old=a.before/'patch';new=a.after/'patch'
g=grid((old/'u7map').read_bytes(),(old/'u7chunks').read_bytes());h=grid((new/'u7map').read_bytes(),(new/'u7chunks').read_bytes());gfx=(a.static/'shapes.vga').read_bytes();valid=set();plain_words=set()
for sh in(2,8,19,20,26,30,64,65):
 off,n=struct.unpack_from('<II',gfx,128+8*sh);d=gfx[off:off+n]
 for f in range(min(32,n//64)):
  pix=d[f*64:f*64+64]
  if set(pix)<=(set(range(73,83))|set(range(224,232))):
   valid.add(sh+f*1024)
   if pix==bytes([80])*64:plain_words.add(sh+f*1024)
delta=bytearray(a!=b for a,b in zip(g,h))
for x,y,_,_ in json.loads(a.previous_changes.read_text()):delta[y*W+x]=1
report={}
for tag,world in [('installed',g),('preview',h)]:
 warm=bytearray((v&32767)in valid for v in world);plain=bytearray((v&32767)in plain_words for v in world);visited=bytearray(W*W);rectangles=[];N=W*W
 for mode in(1,0):
  visited[:]=bytes(N)
  for start in range(900*W,N):
   if visited[start]or not warm[start]or plain[start]!=mode:continue
   q=deque([start]);visited[start]=1;area=0;x0=x1=start%W;y0=y1=start//W;affected=False
   while q:
    i=q.popleft();x,y=i%W,i//W;area+=1;x0=min(x0,x);x1=max(x1,x);y0=min(y0,y);y1=max(y1,y);affected|=bool(delta[i])
    for j in(i-W if i>=W else i,i+W if i<N-W else i,i-1 if x else i,i+1 if x<W-1 else i):
     affected|=bool(delta[j])
     if not visited[j]and warm[j]and plain[j]==mode:visited[j]=1;q.append(j)
   if min(x1-x0+1,y1-y0+1)<8 or area!=(x1-x0+1)*(y1-y0+1)or not affected or x0==0 or y0==0 or x1==W-1 or y1==W-1:continue
   border=[(y0-1)*W+x for x in range(x0,x1+1)]+[(y1+1)*W+x for x in range(x0,x1+1)]+[y*W+x0-1 for y in range(y0,y1+1)]+[y*W+x1+1 for y in range(y0,y1+1)]
   if all(warm[i]and plain[i]!=mode for i in border):rectangles.append({'kind':'plain_hole'if mode else'textured_island','bounds':[x0,y0,x1,y1],'tiles':area})
 report[tag]={'large_enclosed_rectangles':len(rectangles),'examples':rectangles}
 print(tag,len(rectangles),rectangles[:12],flush=True)
a.output.write_text(json.dumps(report,indent=2))
