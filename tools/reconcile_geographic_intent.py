"""Read owner planner JSON as geographic intent, never as raw conversion cuts.

Read-only preview against retained SI inventories. Full reports remain local.
Unselected areas receive no direction. Existing approvals cannot be overwritten
by a painted rectangle; conflicts and whole-object boundary crossings are explicit.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
WORLD=3072
BASE=16
CATEGORIES={'migration','retain','investigate'}


def validate_intent(data,dataset_id):
    if data.get('schema')!='serpent-isle-geographic-intent' or data.get('version')!=1:
        raise ValueError('Unsupported intent schema/version')
    if data.get('datasetId')!=dataset_id:raise ValueError('Original map dataset mismatch')
    world=data.get('world',{})
    if any(world.get(k)!=v for k,v in {'width':3072,'height':3072,'unit':'world_tile','xDirection':'east','yDirection':'south'}.items()) or data.get('baseGrid')!=16 or data.get('defaultCategory')!='unclassified':
        raise ValueError('World coordinates/default classification mismatch')
    regions={}
    if not isinstance(data.get('regions'),list) or len(data['regions'])>512:raise ValueError('Invalid regions')
    for r in data['regions']:
        import re
        if not isinstance(r.get('id'),str) or not re.fullmatch(r'[-\w]{1,80}',r['id'],flags=re.ASCII) or r['id'] in regions or r.get('category') not in CATEGORIES:
            raise ValueError('Invalid/duplicate intent region')
        if not isinstance(r.get('name'),str) or len(r['name'])>160 or not isinstance(r.get('notes'),str) or len(r['notes'])>4000:
            raise ValueError('Invalid intent metadata')
        regions[r['id']]={k:r[k] for k in ('id','category','name','notes')}
    if not isinstance(data.get('cells'),list) or len(data['cells'])>192*192:raise ValueError('Invalid intent cells')
    cells={}
    for c in data['cells']:
        if not isinstance(c,list) or len(c)!=3 or type(c[0]) is not int or type(c[1]) is not int or not(0<=c[0]<192 and 0<=c[1]<192) or not isinstance(c[2],str) or c[2] not in regions or (c[0],c[1]) in cells:
            raise ValueError('Invalid, duplicate or out-of-world intent cell')
        cells[c[0],c[1]]=c[2]
    return regions,cells


def preview(data,dataset_id,inventory,records=None,transitions=None,approved_components=(),tfa=None):
    regions,cells=validate_intent(data,dataset_id)
    def intent(x,y):
        if not(0<=x<WORLD and 0<=y<WORLD):return 'OUT_OF_WORLD'
        rid=cells.get((x//16,y//16))
        return regions[rid]['category'] if rid else 'unclassified'
    def flags(counts,approved=False):
        out=[]
        if counts.get('migration') and counts.get('retain'):out.append('CONFLICTING_MIGRATION_AND_RETENTION')
        if counts.get('unclassified') and any(counts.get(c) for c in CATEGORIES):out.append('CROSSES_OWNER_INTENT_BOUNDARY')
        if counts.get('investigate'):out.append('INVESTIGATION_REQUESTED')
        if approved and counts.get('migration'):out.append('CONFLICT_WITH_EXISTING_OWNER_APPROVAL_O1')
        if any(counts.get(c) for c in CATEGORIES):out.append('WHOLE_REGION_ROOT_TERRAIN_ROOF_SCRIPT_RECONCILIATION_REQUIRED')
        return out
    components=[];totals=Counter();approved=set(approved_components)
    for c in inventory['chambers']:
        counts=Counter(intent(x,y) for y,lo,hi in c['floor_spans'] for x in range(lo,hi+1))
        directed=sum(counts.get(k,0) for k in CATEGORIES)
        if directed or c['id'] in approved:
            row={'component':c['id'],'tile_counts':dict(counts),'flags':flags(counts,c['id'] in approved),
                 'existing_O1_retention':c['id'] in approved,'assigned_map':None}
            components.append(row);totals.update(row['flags'])
    roots=[];descendants=Counter()
    if records:
        from reproduce_floor_model import MOUNTAINS
        for r in records:
            if r['parent_id'] is not None:descendants[r['root_id']]+=1
        for r in records:
            if r['parent_id'] is not None:continue
            x,y,z=r['world_xyz'];w,h=r.get('barge_dimensions_xy',r['dimensions_xy'])
            native_roof=r.get('shape_class')==14 and r['shape'] in MOUNTAINS
            if native_roof and tfa is not None and r['shape'] not in {436,437,444,448,466,477} and r['frame']==0 and tfa[r['shape']*3+2]&128:
                x,y,w,h=x//16*16+15,y//16*16+15,16,16
            counts=Counter(intent((x-dx)%3072,(y-dy)%3072) for dy in range(h) for dx in range(w))
            if any(counts.get(k) for k in CATEGORIES):
                fs=flags(counts)
                if native_roof and tfa is None:fs.append('NATIVE_ROOF_CONTEXT_NOT_EVALUATED; SUPPLY_STATIC_TFA')
                roots.append({'root_id':r['id'],'contained_descendants_follow_root':descendants[r['id']],
                              'footprint_intent_counts':dict(counts),'flags':fs,'assigned_map':None})
    def points(rows,kind):
        out=[]
        for index,row in enumerate(rows):
            x,y=row['x'],row['y'];category=intent(x,y)
            if category!='unclassified':out.append({'kind':kind,'original_index':index,'id':row.get('id'),
                'category':category,'required':'Preserve identity and resolve entire scene/duty, not a coordinate-only cut','assigned_map':None})
        return out
    links=[]
    for row in transitions or []:
        source=intent(*row['source_xyz'][:2]);xyz=row.get('destination_xyz')
        if xyz is None and row.get('mode')=='coordinate' and row.get('destination'):
            xyz=[int(v,16) for v in row['destination'].split(',')]
        destination=intent(*xyz[:2]) if xyz else 'DYNAMIC_OR_UNMATCHED_MARKER'
        if source in CATEGORIES or destination in CATEGORIES:links.append({'id':row['id'],'source_intent':source,'destination_intent':destination,'map_assignment':'NOT_DERIVED_FROM_PAINT; preserve original mechanism then reconcile owners'})
    return {'schema_version':1,'scope':'Authoritative owner-directed geographic focus; preview only, no final selectors or game writes',
            'input_authority':'Owner-supplied planner JSON; existing approvals remain separate constraints',
            'datasetId':dataset_id,'default_direction':'UNCLASSIFIED; no migration/retention inferred',
            'generation_authorized':False,'input_regions':list(regions.values()),'directed_base_cells':len(cells),
            'indexed_components':len(inventory['chambers']),'flag_counts':dict(totals),'components':components,'world_roots':roots,
            'initial_actors':points(inventory.get('npcs',[]),'INITIAL_ACTOR'),
            'schedule_points':points(inventory.get('schedules',[]),'SCHEDULE'),
            'transition_endpoints':links,
            'next_step':'Reconcile whole regions, contained identities, terrain/templates, native roof context, NPC/schedule, original transition and usecode domains. Resolve conflicts before proposing exact selectors; never cut a raw selection rectangle.'}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--selection',type=Path,required=True)
    p.add_argument('--bundle-manifest',type=Path,required=True)
    p.add_argument('--inventory',type=Path,required=True)
    p.add_argument('--records',type=Path)
    p.add_argument('--static',type=Path)
    p.add_argument('--output',type=Path,required=True,help='Fresh local report path outside public repository')
    a=p.parse_args();target=a.output.resolve()
    if target==ROOT or ROOT in target.parents:raise ValueError('Full reconciliation reports must remain local')
    if target.exists():raise ValueError('Use a fresh report path; retained evidence is never overwritten')
    load=lambda x:json.loads(x.read_text(encoding='utf-8-sig'))
    data=load(a.selection);manifest=load(a.bundle_manifest)
    approved=load(ROOT/'inventory/approved-monitor-retention.json')
    fixture=load(a.records) if a.records else None
    tfa=(a.static/'tfa.dat').read_bytes() if a.static else None
    if tfa and fixture and hashlib.sha256(tfa).hexdigest()!=fixture['source_sha256']['tfa.dat']:raise ValueError('TFA source mismatch')
    report=preview(data,manifest['datasetId'],load(a.inventory),fixture['records'] if fixture else None,
                   load(ROOT/'inventory/transitions.json')['teleport_eggs'],approved['component_ids'],tfa)
    report['owner_selection_sha256']=hashlib.sha256(a.selection.read_bytes()).hexdigest()
    target.parent.mkdir(parents=True,exist_ok=True)
    with target.open('x',encoding='utf-8') as f:json.dump(report,f,indent=2);f.write('\n')
    print(json.dumps({'report':str(target),'directed_cells':report['directed_base_cells'],'flagged_component_counts':report['flag_counts'],'generation_authorized':False}))


if __name__=='__main__':main()
