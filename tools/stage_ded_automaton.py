"""Owner-directed native Map01 staging for Ded_Automaton; retain original XYZ.

Original actor/duties/handler remain. Existing saves repair through the actor's
ordinary native callback; no engine hook or player-save rewrite is introduced.
"""
import argparse, hashlib, json, shutil
from pathlib import Path
from native_usecode import read_functions, descriptors, intrinsic_ids, Function, Assembler, array_set, intrinsic, local, pop, push


def main():
 p=argparse.ArgumentParser(description=__doc__)
 for n in ('base','engine-source','static','output'):p.add_argument('--'+n,type=Path,required=True)
 a=p.parse_args();base=a.base.resolve();out=a.output.resolve()
 if out.exists() or out.is_relative_to(base) or not out.is_relative_to(Path(__file__).resolve().parents[3]/'test-output'):
  raise ValueError('Fresh private workspace output required')
 sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
 expected='20c2afd178da42a61744eb4f027e3976d8387e4aa0d30d028551680b28d420fc'
 if sha(base/'candidate-manifest.json')!=expected:raise ValueError('Expected accepted mountain-top baseline')
 m=json.loads((base/'candidate-manifest.json').read_text())
 for name,digest in m['output_sha256'].items():
  f=(base/'patch'/name).resolve()
  if not f.is_relative_to(base/'patch') or sha(f)!=digest:raise ValueError('Baseline mismatch '+name)
 fs=read_functions((base/'patch/usecode').read_bytes());by={f.id:f for f in fs};ids=intrinsic_ids(a.engine_source);desc=descriptors(a.engine_source)
 # Change only the established startup map literals; its call site is unchanged.
 startup=by[0xa102]
 for off in (0x4a,0x5e):
  if startup.code[off:off+3]!=push(0):raise ValueError('Startup185 binding changed')
 startup,_=startup.rewrite(desc,{0x4a:push(1),0x5e:push(1)})
 # Existing saves repair on the actor callback and before original raft boarding.
 # Map-1 means removed/unplaced: never revive or relocate such an actor.
 originals={f.id:f for f in read_functions((a.static/'usecode').read_bytes())}
 helper_id=0xa1f0
 if helper_id in by or helper_id in originals:raise ValueError('Helper ID collision')
 b=Assembler();b.emit(push(-185)+intrinsic(ids['get_map_num'],1)+push(0)+b'\x22')
 b.jump(0x05,'done')
 b.emit(push(-185)+intrinsic(ids['get_object_position'],1)+pop(0))
 b.emit(array_set(0,4,push(1))+local(0)+push(-185)+intrinsic(ids['move_object'],2,False))
 b.label('done');b.emit(b'\x25');helper=Function(helper_id,b'',0,1,b'',b.finish())
 call=b'\xa4'+helper_id.to_bytes(4,'little');overrides={}
 for fid in (0x4b9,0x1f8):
  original=by.get(fid,originals[fid]);overrides[fid],_=original.rewrite(desc,{},entry_prefix=call)
 shutil.copytree(base,out)
 output_functions=[startup if f.id==0xa102 else overrides.get(f.id,f) for f in fs]
 output_functions.extend(f for fid,f in overrides.items() if fid not in by)
 output_functions.append(helper)
 (out/'patch/usecode').write_bytes(b''.join(f.encode() for f in output_functions))
 m.update(stage='WP8_DED_AUTOMATON_MAP01_CANDIDATE',installable_for_compatibility_testing=True)
 m['ded_automaton_staging']={'owner_authorized':True,'npc':185,'map':1,'XYZ_preserved':True,'original_duties_preserved':True,'original_handler_preserved_after_prefix':True,'modified_functions':['1F8','4B9','A102','A1F0'],'existing_save_repair':'ordinary native actor callback or original raft boarding','parent_manifest_sha256':expected,'recipe_sha256':sha(Path(__file__))}
 m['output_sha256']['usecode']=sha(out/'patch/usecode');(out/'candidate-manifest.json').write_text(json.dumps(m,indent=2)+'\n')
 print(json.dumps({'output':str(out),'modified_functions':['1F8','4B9','A102','A1F0'],'manifest_sha256':sha(out/'candidate-manifest.json')}))

if __name__=='__main__':main()
