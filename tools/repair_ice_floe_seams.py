"""Replace visibly truncated background ice-floe tiles with complete native flecks.

Consumes a native-render seam audit. Only exact ocean-connected shape3 cells
are edited; collision metadata, solid iceberg scenery and shared templates stay
unchanged. Private output only; run the native audit again after each pass.
"""
import argparse,hashlib,json,shutil,struct
from array import array
from pathlib import Path
from native_resources import read_flex
from refine_native_coastline import grid,W


def sha(b):return hashlib.sha256(b).hexdigest()


def main():
 ap=argparse.ArgumentParser(description=__doc__)
 for n in('base','static','seams','output'):ap.add_argument('--'+n,type=Path,required=True)
 a=ap.parse_args();private=Path(__file__).resolve().parents[3]/'test-output';assert not a.output.exists()and a.output.resolve().is_relative_to(private)
 raw=(a.base/'candidate-manifest.json').read_bytes();m=json.loads(raw);ancestor='695e1a1e1577c3fa1e293697f6e216673dcc0b04641849e655ea38ecd2cc9dfe'
 assert sha(raw)==ancestor or m.get('ice_floe_seam_repair',{}).get('baseline_manifest')==ancestor
 for n,h in m['output_sha256'].items():assert sha((a.base/'patch'/n).read_bytes())==h,n
 md=(a.base/'patch/u7map').read_bytes();chunks=(a.base/'patch/u7chunks').read_bytes();before=grid(md,chunks);after=array('H',before);seams=json.loads(a.seams.read_text());assert seams
 tfa=(a.static/'tfa.dat').read_bytes();gfx=read_flex((a.static/'shapes.vga').read_bytes());pal=read_flex((a.static/'palettes.flx').read_bytes())[0]
 ice=lambda v:v==15 or 73<=v<=77
 assert all(pal[i*3]>22 and pal[i*3+1]>22 and pal[i*3+2]>27 for i in(15,73,74,75,76,77))
 assert tfa[9:12]==tfa[18:21]==bytes([24,0,0])
 for f in(9,25):
  b=gfx[6][f*64:f*64+64];assert not any(ice(b[y*8+x])for y in range(8)for x in range(8)if x in(0,7)or y in(0,7));assert sum(ice(v)for v in b)>4
 edits=[];seen=set()
 for e in seams:
  x,y,v=e['x'],e['y'],e['word'];i=y*W+x;assert 0<=x<W and 0<=y<1400 and i not in seen and before[i]==v and v&1023==3;seen.add(i)
  f=(9,25)[((x*73)^(y*151))&1];new=6+f*1024+(v&32768);after[i]=new;edits.append([x,y,v,new])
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
 a.output.mkdir();shutil.copytree(a.base/'patch',a.output/'patch');(a.output/'patch/u7chunks').write_bytes(b''.join(pool));(a.output/'patch/u7map').write_bytes(outmap)
 ledger=json.loads((a.base/'private-floe-changes.json').read_text())if(a.base/'private-floe-changes.json').exists()else[];ledger+=edits
 hashes={n:sha((a.output/'patch'/n).read_bytes())for n in m['output_sha256']};changed={n for n,h in hashes.items()if h!=m['output_sha256'][n]};assert 'u7map'in changed and changed<={'u7chunks','u7map'}
 receipt={'baseline_manifest':ancestor,'pass':m.get('ice_floe_seam_repair',{}).get('pass',0)+1,'changed_tiles_this_pass':len(edits),'changed_tiles_total':len(ledger),'appended_templates_this_pass':len(pool)-len(chunks)//512,'edited_map_pointers_this_pass':pointers,'native_TFA_preserved':True,'graphics_IFIX_IREG_Usecode_Map01_NPC_schedules_unchanged':True,'shared_terrain_prefix_immutable':True,'remaining_native_seams':'REQUIRES_NATIVE_RENDER_RESCAN'}
 m.update(stage='WP8_NATIVE_ICE_FLOE_SEAM_CORRECTION',output_sha256=hashes,ice_floe_seam_repair=receipt);(a.output/'candidate-manifest.json').write_text(json.dumps(m,indent=2)+'\n');(a.output/'private-floe-changes.json').write_text(json.dumps(ledger));(a.output/'private-grid.bin').write_bytes(after.tobytes());print(json.dumps(receipt))

if __name__=='__main__':main()
