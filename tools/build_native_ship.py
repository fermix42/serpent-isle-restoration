"""Build the owner-directed SI ship from lawful local originals; outputs private.

Retains original native vessel routines, adapting only this ship's ownership and
serialized-wreck completion. Copyrighted resource bytes are never public outputs.
"""
import argparse,hashlib,json,shutil,struct
from pathlib import Path
from native_usecode import read_functions,descriptors,intrinsic_ids
from usecode_native_ship import build,REPAIRS,PARTS
from native_resources import read_flex,write_flex
from read_world_records import WorldRecords


def complete_initial_world(payload,static):
 members=read_flex(payload);matches=[i for i,b in enumerate(members) if b[:13].split(b'\0')[0]==b'u7ireg7b']
 if len(matches)!=1:raise ValueError('Initial wreck superchunk missing')
 i=matches[0];header=members[i][:13];data=members[i][13:];w=WorldRecords(static);w.ireg_list(data,0,0x7b,'u7ireg7b',None,None);edits=[]
 for sh,fr,x,y,nf in REPAIRS:
  rows=[v for v in w.records if v['shape']==sh and v['frame']==fr and v['world_xyz'] and v['world_xyz'][:2]==[x,y]]
  if len(rows)!=1:raise ValueError('Expected original wreck leaf differs')
  v=rows[0];start=v['record_offset'];end=v['subtree_end'];raw=bytearray(data[start:end])
  if end-start!=v['encoded_length']+1:raise ValueError('Wreck leaf unexpectedly owns contents')
  if nf is None:raw=bytearray()
  else:raw[4]=(raw[4]&3)|(nf<<2)
  edits.append((start,end,raw))
 holds=[v for v in w.records if v['shape']==405 and v['world_xyz']==[995,2788,1]]
 if len(holds)!=1:raise ValueError('Original hold identity differs')
 add=bytearray()
 for sh,fr,x,y,z,q in PARTS:add.extend(bytes([6,x%256,y%256,sh&255,(sh>>8)|(fr<<2),z<<4,q]))
 # Native barge dimensions/heading, followed by its empty permanent-member list.
 add.extend(bytes([12,996%256,2791%256,961&255,961>>8,6,22,0x7b,0,0,3,0,0,0]))
 edits.append((holds[0]['record_offset'],holds[0]['record_offset'],add));result=bytearray();cursor=0
 for start,end,blob in sorted(edits):
  if start<cursor:raise ValueError('Overlapping wreck edits')
  result.extend(data[cursor:start]);result.extend(blob);cursor=end
 result.extend(data[cursor:]);members[i]=header+result
 return write_flex(members,payload[:128])


def main():
 p=argparse.ArgumentParser(description=__doc__)
 for n in ('base','static','engine-source','output'):p.add_argument('--'+n,type=Path,required=True)
 a=p.parse_args();out=a.output.resolve();base=a.base.resolve()
 if out.exists() or out.is_relative_to(base) or not out.is_relative_to(Path(__file__).resolve().parents[3]/'test-output'):raise ValueError('Fresh private output required')
 sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
 if sha(base/'candidate-manifest.json')!='8a2a0ab6a2d67723f8df544eed34a4946515c8043ea71fc5abcc7baf4b0de6a5':raise ValueError('Expected accepted maritime baseline')
 m=json.loads((base/'candidate-manifest.json').read_text())
 for n,v in m['output_sha256'].items():
  f=(base/'patch'/n).resolve()
  if not f.is_relative_to(base/'patch') or sha(f)!=v:raise ValueError('Baseline mismatch '+n)
 fs=read_functions((base/'patch/usecode').read_bytes());existing={f.id:f for f in fs};original={f.id:f for f in read_functions((a.static/'usecode').read_bytes())};original.update(existing)
 patched,helpers=build(original,intrinsic_ids(a.engine_source),descriptors(a.engine_source));new=[patched.get(f.id,f) for f in fs]+[f for n,f in patched.items() if n not in existing]+helpers
 shutil.copytree(base/'patch',out/'patch');(out/'patch/usecode').write_bytes(b''.join(f.encode() for f in new));(out/'patch/initgame.dat').write_bytes(complete_initial_world((base/'patch/initgame.dat').read_bytes(),a.static));m['output_sha256']['initgame.dat']=sha(out/'patch/initgame.dat');m['stage']='WP8_NATIVE_SHIP_CANDIDATE';m['native_ship']={'owner_authorized':True,'map':0,'berth_xyz':[996,2791,0],'native_dimensions':[6,22],'mechanics':'Original SI ship functions parallel to BG; native Exult barge movement/rotation/collision','free_ship_only_sail_quality':250,'original_raft_preserved':True,'existing_save_migration':'Scoped original plank interaction completes serialized wreck','initial_world_completion':True,'recipe_sha256':sha(Path(__file__)),'usecode_recipe_sha256':sha(Path(__file__).with_name('usecode_native_ship.py'))};m['output_sha256']['usecode']=sha(out/'patch/usecode');(out/'candidate-manifest.json').write_text(json.dumps(m,indent=2)+'\n');print(json.dumps({'output':str(out),'manifest_sha256':sha(out/'candidate-manifest.json')}))

if __name__=='__main__':main()
