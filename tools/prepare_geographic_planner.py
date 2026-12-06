"""Prepare a standalone local planner; copyrighted imagery never enters Git.

Copies accepted native PNGs as read-only inputs. No engine/game/config/save writes.
Open output/index.html directly in Edge/Chrome; no service or installation needed.
"""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import shutil
import struct

ROOT=Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--exports',type=Path,required=True,help='Existing native atlas runs directory')
    p.add_argument('--inventory',type=Path,required=True,help='Retained local inventory-v2.json')
    p.add_argument('--game-static',type=Path,required=True,help='Read-only original SI static directory')
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();out=a.output.resolve();repo=ROOT.resolve()
    if out==repo or repo in out.parents or out==a.game_static.resolve() or a.game_static.resolve() in out.parents:
        raise ValueError('Local bundle must stay outside the public repo and original game resources')
    original=json.loads(a.inventory.read_text(encoding='utf-8'))
    approved=json.loads((ROOT/'inventory/approved-monitor-retention.json').read_text(encoding='utf-8'))
    if sha(a.inventory)!=json.loads((ROOT/'inventory/monitor-boundary-alternatives.json').read_text())['input_sha256']['inventory']:
        raise ValueError('Use the frozen accepted inventory, not a new extraction')
    sources={n:sha(a.game_static/n) for n in ('u7map','u7chunks','initgame.dat','tfa.dat')}
    dataset=hashlib.sha256(json.dumps({'world':[3072,3072],'native_pixels_per_tile':8,'sources':sources},sort_keys=True).encode()).hexdigest()
    verified=[];imagery={}
    for mode in ('roofed','roofless'):
        run=a.exports/f'si-native-atlas-20261205-{mode}'
        m=json.loads((run/'export-manifest.json').read_text())
        if not m['complete'] or len(m['pieces'])!=144 or m['initgame_sha256']!=sources['initgame.dat']:
            raise ValueError('Native export source/completeness mismatch')
        for entry in m['pieces']:
            f=run/'saves'/entry['name']
            if sha(f)!=entry['sha256'] or struct.unpack_from('>II',f.read_bytes(),16)!=(2048,2048):
                raise ValueError('Native PNG mismatch: '+entry['name'])
            verified.append((f,Path('imagery')/mode/entry['name']))
        poster=run/f'si-map0-{mode}-3072.png'
        if struct.unpack_from('>II',poster.read_bytes(),16)!=(3072,3072):raise ValueError('Invalid overview atlas')
        verified.append((poster,Path('imagery')/f'{mode}-overview.png'))
        imagery[mode]={'poster':f'imagery/{mode}-overview.png','tiles':f'imagery/{mode}'}
    wanted={c['id'] for c in json.loads((ROOT/'inventory/architectural-candidates.json').read_text())['candidates']}
    owners={c['id']:c['proposed_map'] for c in json.loads((ROOT/'inventory/component-ownership-proposal.json').read_text())['components']}
    selected=set(approved['component_ids'])
    spans=[s for c in original['chambers'] if c['id'] in selected for s in c['floor_spans']]
    if sum(b-a+1 for y,a,b in spans)!=10908:raise ValueError('Monitor selector mismatch')
    rows=defaultdict(list)
    for y,lo,hi in spans:rows[y].append([lo,hi])
    data={'version':1,'datasetId':dataset,'world':{'width':3072,'height':3072,'nativePixelsPerTile':8},
          'imagery':imagery,'sourceHashes':sources,
          'components':[{'id':c['id'],'proposedMap':owners[c['id']],'spans':c['floor_spans']} for c in original['chambers'] if c['id'] in wanted],
          'teleports':[{'id':t['id'],'xyz':t['source_xyz']} for t in json.loads((ROOT/'inventory/transitions.json').read_text())['teleport_eggs']],
          'monitor':{'floorSpans':spans,'rows':dict(rows),'reference':{'id':'O1','status':'OWNER_APPROVED_MONITOR_RETENTION','map':0,'componentIds':approved['component_ids'],'floorTiles':10908,'policySha256':sha(ROOT/'inventory/approved-monitor-retention.json')}},
          'standingDirectives':{'playerControlledSailingMap':0,'openingDuplicateShorelines':'MIGRATE_BOTH_TO_MAP1; EXACT_SCENE_SELECTORS_PENDING','selectionMeaning':'GEOGRAPHIC_INTENT_AND_INVESTIGATION_SCOPE; WHOLE_OBJECT_RECONCILIATION_REQUIRED'}}
    out.mkdir(parents=True,exist_ok=True)
    for source,relative in verified:
        dest=out/relative;dest.parent.mkdir(parents=True,exist_ok=True)
        if not dest.exists() or sha(dest)!=sha(source):shutil.copy2(source,dest)
    for n in ('index.html','planner.css','core.js','planner.js'):shutil.copy2(ROOT/'planner'/n,out/n)
    (out/'planner-data.js').write_text('window.SI_PLANNER_DATA = '+json.dumps(data,separators=(',',':'))+';\n',encoding='utf-8')
    manifest={'schema_version':1,'datasetId':dataset,'native_tiles_verified':288,'native_pixel_mapping':'2048px/256 world tiles; section index12*sy+sx; no invented pixels',
              'application_sha256':{n:sha(ROOT/'planner'/n) for n in ('index.html','planner.css','core.js','planner.js')},
              'source_hashes':sources,'monitor_components':33,'monitor_floor_tiles':10908,
              'reference_components':len(data['components']),'teleport_sources':len(data['teleports']),
              'private_bundle':'Contains copyrighted imagery/local research selectors; do not publish',
              'writes':'Generated local planner files only; original resources/configs/saves untouched'}
    (out/'bundle-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'output':str(out),'entry':str(out/'index.html'),'datasetId':dataset,'verified_native_tiles':288}))


if __name__=='__main__':main()
