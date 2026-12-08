"""Upgrade the existing private planner around an exact current WP7 baseline.

Only copies verified imagery and local advisory inventories. No game writes.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import struct
import subprocess
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
 p=argparse.ArgumentParser(description=__doc__)
 for k in ('exports','inventory','game-static','candidate','map0-roofed','map0-roofless','map1-roofed','map1-roofless','world-records','actor-receipt','output'):p.add_argument('--'+k,type=Path,required=True)
 a=p.parse_args();out=a.output.resolve()
 if out.exists() or not out.is_relative_to(ROOT.parents[1]/'test-output'):raise ValueError('Use a fresh private workspace test-output bundle; old planner/drafts are preserved')
 manifest=json.loads((a.candidate/'candidate-manifest.json').read_text())
 if 'WP7_coastline' not in manifest:raise ValueError('Current WP7 baseline required')
 for n,h in manifest['output_sha256'].items():
  if sha(a.candidate/'patch'/n)!=h:raise ValueError('Candidate resource mismatch: '+n)
 original=json.loads(a.inventory.read_text())
 if sha(a.inventory)!=json.loads((ROOT/'inventory/monitor-boundary-alternatives.json').read_text())['input_sha256']['inventory']:raise ValueError('Reuse frozen original research inventory')
 sources={n:sha(a.game_static/n)for n in ('u7map','u7chunks','initgame.dat','tfa.dat')}
 baseline={'manifestSha256':sha(a.candidate/'candidate-manifest.json'),'resources':manifest['output_sha256'],'stage':'CURRENT_WP7_INSTALLED_CANDIDATE'}
 dataset=hashlib.sha256(json.dumps({'baseline':baseline,'original':sources,'precision':1},sort_keys=True).encode()).hexdigest()
 imagery={m:{}for m in ('original','map0','map1')};pieces=[]
 out.mkdir(parents=True)
 for mv in imagery:
  for mode in ('roofed','roofless'):
   if mv=='original':
    run=a.exports/('si-native-atlas-20261205-'+mode);m=json.loads((run/'export-manifest.json').read_text())
    if not m['complete']or m['initgame_sha256']!=sources['initgame.dat']:raise ValueError('Original imagery provenance mismatch')
    expected={v['name']:v['sha256']for v in m['pieces']}
   else:
    run=getattr(a,mv+'_'+mode);config=ET.parse(run/'exult.cfg').getroot();patch=Path(config.findtext('disk/game/serpentisle/patch'))
    if any(sha(patch/n)!=h for n,h in manifest['output_sha256'].items()):raise ValueError('Current imagery export uses a different candidate')
    capture=json.loads((run/'planner-export-manifest.json').read_text())
    if capture['baseline_manifest_sha256']!=baseline['manifestSha256']or capture['map']!=int(mv[-1])or capture['layer']!=mode or capture['source_resource_hashes']!=manifest['output_sha256']:raise ValueError('Current export capture provenance mismatch')
    expected={v['name']:v['sha256']for v in capture['pieces']}
   dest=out/'imagery'/mv/mode;dest.mkdir(parents=True)
   for i in range(144):
    name=f'u7map{i:02x}.png';source=run/'saves'/name;digest=sha(source)
    if struct.unpack_from('>II',source.read_bytes(),16)!=(2048,2048)or expected is not None and expected.get(name)!=digest:raise ValueError('Native image mismatch: '+name)
    shutil.copy2(source,dest/name);pieces.append({'view':mv,'layer':mode,'name':name,'sha256':digest})
   poster=dest/'overview.png'
   subprocess.run([shutil.which('pwsh') or 'powershell.exe','-NoProfile','-ExecutionPolicy','Bypass','-File',str(ROOT/'tools/create_planner_poster.ps1'),'-Images',str(dest),'-Output',str(poster)],check=True,stdout=subprocess.DEVNULL)
   imagery[mv][mode]={'poster':poster.relative_to(out).as_posix(),'tiles':dest.relative_to(out).as_posix()}
 wanted={c['id']for c in json.loads((ROOT/'inventory/architectural-candidates.json').read_text())['candidates']}
 groups=[{'id':c['id'],'bounds':c['bounds'],'area':sum(z-b+1 for y,b,z in c['floor_spans']),'spans':c['floor_spans']}for c in original['chambers']if c['id']in wanted]
 from reproduce_floor_model import MOUNTAINS
 tfa=(a.game_static/'tfa.dat').read_bytes()
 records=json.loads(a.world_records.read_text())['records'];anchors=[]
 for r in records:
  if r['parent_id']is not None or not r.get('world_xyz'):continue
  x,y,z=r['world_xyz'];w,h=r.get('barge_dimensions_xy',r['dimensions_xy'])
  native_roof=r.get('shape_class')==14 and r['shape']in MOUNTAINS
  if native_roof and r['shape']not in {436,437,444,448,466,477}and r['frame']==0 and tfa[r['shape']*3+2]&128:x,y,w,h=x//16*16+15,y//16*16+15,16,16
  if native_roof or 'barge_dimensions_xy'in r or r.get('solid') and w*h>1 or r['height']>=3 and w*h>=4:
   lo,top=max(0,x-w+1),max(0,y-h+1);groups.append({'id':'object:'+r['id'],'bounds':[lo,top,x,y],'area':(x-lo+1)*(y-top+1),'spans':[[yy,lo,x]for yy in range(top,y+1)],'protectedRaft':r['id']=='u7ireg1b:00011E'})
  if r['kind']=='IREG'and(r.get('encoded_length')in(12,14)or 'barge'in r['name']or 'egg'in r['name']):anchors.append({'id':r['id'],'x':x,'y':y})
 actor=json.loads(a.actor_receipt.read_text())['actors_loaded']
 for n in actor:
  for d in [n]+n['duties']:
   if 0<=d['x']<3072 and 0<=d['y']<3072:anchors.append({'id':'person:'+str(n['npc']),'x':d['x'],'y':d['y']})
 for r in json.loads((ROOT/'inventory/owner-directed-computed-destinations.json').read_text())['rows']:
  for d in r.get('destinations',[]):
   x,y,*_=d['xyz']
   if 0<=x<3072 and 0<=y<3072:anchors.append({'id':'story:'+r['site'],'x':x,'y':y})
 for r in json.loads((ROOT/'inventory/transitions.json').read_text())['teleport_eggs']:
  x,y,*_=r['source_xyz'];anchors.append({'id':r['id'],'x':x,'y':y})
 raft=next(r for r in records if r['id']=='u7ireg1b:00011E');rx,ry,_=raft['world_xyz']
 data={'version':2,'datasetId':dataset,'world':{'width':3072,'height':3072,'nativePixelsPerTile':8},'baseline':baseline,'imagery':imagery,'groups':groups,'anchors':anchors,'raft':{'x':rx,'y':ry,'bounds':[rx-11,ry-11,rx,ry]},'standingDecisions':[json.loads((ROOT/'inventory/owner-northwest-raft-enclosure-decision.json').read_text())],'precision':1,'previewMeaning':'EXACT_TILE_ILLUSTRATION; AMBER_STRUCTURE_STORY_CASES_REQUIRE_NATIVE_PROPOSED_RESULT_REVIEW; NO_IMPLEMENTATION'}
 for n in ('index.html','planner.css','core.js','planner.js'):shutil.copy2(ROOT/'planner'/n,out/n)
 (out/'planner-data.js').write_text('window.SI_PLANNER_DATA='+json.dumps(data,separators=(',',':'))+';\n',encoding='utf-8')
 report={'schema_version':2,'datasetId':dataset,'baseline':baseline,'verified_native_images':len(pieces),'pieces':pieces,'coordinate_contract':'2048 native pixels /256 world tiles; tile index12*sy+sx; exact1-tile intent; no snapping/expansion','advisory_structure_groups':len(groups),'story_person_anchors':len(anchors),'application_sha256':{n:sha(ROOT/'planner'/n)for n in ('index.html','planner.css','core.js','planner.js')},'original_source_sha256':sources,'writes':'Fresh local bundle only; no engine/mod/save/config writes','private_assets':True}
 (out/'bundle-manifest.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print(json.dumps({'entry':str(out/'index.html'),'dataset':dataset,'images':len(pieces),'groups':len(groups),'anchors':len(anchors)}))
if __name__=='__main__':main()
