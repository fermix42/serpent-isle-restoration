# Historical cropped-terrain analysis compiler. Canonical ownership and recovery
# selectors remain inputs to the simplified specification, but emitted viewport
# masks/terrain policies are superseded by native-two-map-architecture.json.
# This tool is not the authorized future WP4 converter.
"""Compile a review-only owner-directed partition from retained original fixtures.

Outputs are design inventories and private selectors, never game resources. All
maps remain proposals until consolidated owner review. Coordinates and IDs stay
original; every canonical root has one owner and contents inherit that owner.
"""
import argparse
from array import array
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
from reconcile_geographic_intent import validate_intent
from geographic_retention import Retention
from reproduce_floor_model import MOUNTAINS
from owner_surface_protection import retained_surface
from analyze_owner_terrain import analyze as analyze_terrain
from read_world_records import flex_entries
from owner_geographic_corrections import derive, UPPER_LEFT, spans as correction_spans
from owner_visible_surroundings import build as visible_surroundings

ROOT=Path(__file__).resolve().parents[1]
N=3072
def digest(v):return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8',newline='\n')
def inside(x,y,b):return b[0]<=x<=b[2] and b[1]<=y<=b[3]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('selection','manifest','fixtures','static','private-output'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();private=a.private_output.resolve()
    if not private.is_relative_to(ROOT.parents[1]/'test-output') or private.exists():raise ValueError('Use a fresh private analysis directory under workspace test-output')
    private.mkdir(parents=True)
    read=lambda n:json.loads((ROOT/'inventory'/n).read_text(encoding='utf-8'))
    load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
    selection=load(a.selection);manifest=load(a.manifest);regions,cells=validate_intent(selection,manifest['datasetId'])
    for name,sha in manifest['source_hashes'].items():
        if hashlib.sha256((a.static/name).read_bytes()).hexdigest()!=sha:raise ValueError('Native source dataset mismatch: '+name)
    original=load(a.fixtures/'inventory-v2.json');fixture=load(a.fixtures/'m1-world-records-barge-aware.json');records=fixture['records']
    for name,sha in fixture['source_sha256'].items():
        if Path(name).name!=name or hashlib.sha256((a.static/name).read_bytes()).hexdigest()!=sha:
            raise ValueError('Original record-source mismatch: '+name)
    contacts=load(a.fixtures/'global-partition-root-contacts-approved-monitor-A.json')['roots']
    tfa=(a.static/'tfa.dat').read_bytes()
    if hashlib.sha256(tfa).hexdigest()!=fixture['source_sha256']['tfa.dat']:raise ValueError('Original TFA mismatch')
    retention=Retention(ROOT,original,records,tfa)
    def paint(x,y):
        rid=cells.get((x//16,y//16));return regions[rid]['category'] if rid else 'retain'
    category_grid=bytearray(192*192)
    for (x,y),rid in cells.items():category_grid[y*192+x]=1 if regions[rid]['category']=='migration' else 2
    surface,surface_evidence=retained_surface(a.static,category_grid)
    upper_mask,cleanup_mask,corrections=derive(a.static,records)
    amber=[1984,2432,2175,2559]
    for b in (UPPER_LEFT,amber):
        for y in range(b[1],b[3]+1):surface[y*N+b[0]:y*N+b[2]+1]=b"\0"*(b[2]-b[0]+1)
    (private/"corner-ocean-cleanup-mask.bin").write_bytes(cleanup_mask)
    (private/"upper-left-context-mask.bin").write_bytes(upper_mask)
    # U34 is an authored detached Sunrise/Balance environment, not mainland.
    # Its source review frame is supported by the native brown rectangular
    # allocation and original trial scripts. Natural material alone cannot turn
    # that selected special world into mainland. This is a proposed geographic
    # exception requiring the consolidated owner decision, not a general rule.
    sunrise_context=[1280,0,2031,415]
    for y in range(sunrise_context[1],sunrise_context[3]+1):
        for x in range(sunrise_context[0],sunrise_context[2]+1):
            if paint(x,y)=='migration':surface[y*N+x]=0
    surface_evidence['proposed_authored_special_world_exception']=sunrise_context
    dream_context=[2816,1280,3071,1535]
    for y in range(dream_context[1],dream_context[3]+1):
        surface[y*N+dream_context[0]:y*N+dream_context[2]+1]=b'\0'*(dream_context[2]-dream_context[0]+1)
    surface_evidence['proposed_complete_Dream_context_exception']=dream_context
    # Exact source terrain checks put the duplicate shores' southern natural
    # cells at2639/2636 and the first shore's original stair at450,2613. Include
    # both complete chunk-aligned stage allocations, not just painted tails.
    opening=[[384,2432,463,2655],[464,2432,543,2655]]
    for b in opening:
        for y in range(b[1],b[3]+1):surface[y*N+b[0]:y*N+b[2]+1]=b'\0'*(b[2]-b[0]+1)
    surface_evidence['authored_opening_duplicate_shore_exceptions']=opening
    surface_evidence['effective_retention_guard_sha256']=hashlib.sha256(surface).hexdigest()
    surface_evidence['effective_retention_guard_tiles']=sum(surface)
    (private/'authentic-surface-retention-guard.bin').write_bytes(surface)
    chamber={c['id']:c for c in original['chambers']}
    initial={cid:int(cid not in retention.components and any(paint(x,y)=='migration' for y,lo,hi in c['floor_spans'] for x in range(lo,hi+1))) for cid,c in chamber.items()}
    # The only whole-root contact conflicts under these owners are five missed
    # floor fragments of the same offshore Dream World building. Extend the whole
    # environment, not the brush boundary. The owner reviews the exact extension.
    extensions={'C-B52-591','C-B6C-592','C-B6C-59D','C-B79-592','C-B7A-59C'}
    if not extensions<=chamber.keys() or extensions&retention.components:raise ValueError('Extension source changed')
    owners={**initial,**{cid:1 for cid in extensions}}
    for cid,c in chamber.items():
        if any(inside(x,y,UPPER_LEFT) or inside(x,y,amber) for y,lo,hi in c['floor_spans'] for x in range(lo,hi+1)):owners[cid]=1
    surface_components=[]
    for cid,c in chamber.items():
        if owners[cid] and any(surface[y*N+x] for y,lo,hi in c['floor_spans'] for x in range(lo,hi+1)):
            owners[cid]=0;surface_components.append(cid)
    floor=array('H',[0])*(N*N);ids=list(chamber);index={cid:i+1 for i,cid in enumerate(ids)}
    for cid,c in chamber.items():
        for y,lo,hi in c['floor_spans']:floor[y*N+lo:y*N+hi+1]=array('H',[index[cid]])*(hi-lo+1)
    floor_maps=[0]+[owners[cid] for cid in ids]
    city=[800,1632,1215,1951] # conservative protection guard, not a migration polygon
    amber=[1984,2432,2175,2559]
    def guard(x,y):return bool(surface[y*N+x]) or inside(x,y,city) or (x,y) in retention.xy
    def point(xyz):
        x,y=xyz[:2];x%=N;y%=N
        if guard(x,y):return 0
        if inside(x,y,UPPER_LEFT) or inside(x,y,amber):return 1
        if any(inside(x,y,b) for b in opening):return 1
        f=floor[y*N+x]
        if f:return floor_maps[f]
        return int(paint(x,y)=='migration')
    roots={r['id']:r for r in records if r['parent_id'] is None}
    if len(roots)!=292817 or len(contacts)!=len(roots):raise ValueError('Retained root corpus mismatch')
    ct={r['root_id']:r for r in contacts}
    if set(ct)!=set(roots):raise ValueError('Missing/duplicate canonical contacts')
    root_plan=[];root_owners={};mixed=[]
    def native_footprint(r):
        x,y,z=r['world_xyz'];w,h=r.get('barge_dimensions_xy',r['dimensions_xy'])
        if r['shape_class']==14 and r['shape'] in MOUNTAINS and r['shape'] not in {436,437,444,448,466,477} and r['frame']==0 and tfa[r['shape']*3+2]&128:x,y,w,h=x//16*16+15,y//16*16+15,16,16
        return x,y,w,h
    surface_roots=set()
    for rid,r in roots.items():
        x,y,w,h=native_footprint(r)
        if any(surface[((y-dy)%N)*N+(x-dx)%N] for dy in range(h) for dx in range(w)):
            surface_roots.add(rid)
            for cid in ct[rid]['component_ids']:
                if owners[cid]:owners[cid]=0;surface_components.append(cid)
    floor_maps=[0]+[owners[cid] for cid in ids]
    roof_context=defaultdict(list)
    for rid,r in roots.items():
        if r['shape_class']!=14 or r['shape'] not in MOUNTAINS:continue
        x,y,w,h=native_footprint(r);domain={owners[cid] for cid in ct[rid]['component_ids']}
        roof_map=next(iter(domain)) if len(domain)==1 else point(r['world_xyz'])
        for cx,cy in {(xx%192,yy%192) for xx in range((x-w+1)//16,x//16+1) for yy in range((y-h+1)//16,y//16+1)}:
            roof_context[cx,cy].append((x,y,w,h,r['world_xyz'][2],roof_map))
    for rid,r in roots.items():
        x,y,z=r['world_xyz'];maps={owners[cid] for cid in ct[rid]['component_ids']}
        if rid in retention.roots:owner=0;rule='APPROVED_MONITOR_COMPLETE_CONTEXT'
        elif rid in surface_roots:owner=0;rule='AUTHENTIC_CONNECTED_SURFACE_AND_COAST_PROTECTION'
        elif inside(x,y,city):owner=0;rule='OWNER_PROTECTED_FAWN_CITY'
        elif inside(x,y,amber):owner=1;rule='OWNER_DIRECTED_AMBER_MIGRATION'
        elif inside(x,y,UPPER_LEFT):owner=1;rule='OWNER_DIRECTED_UPPER_LEFT_VOID_ISLAND'
        elif any(inside(x,y,b) for b in opening):owner=1;rule='COMPLETE_OPENING_STAGE'
        elif len(maps)==1:owner=next(iter(maps));rule='WHOLE_ROOT_COMPONENT_CONTACT'
        elif len(maps)>1:owner=0;rule='UNRESOLVED_MIXED_CONTACT';mixed.append(rid)
        elif r['name'] in ('waves','surf') and not inside(x,y,sunrise_context) and not inside(x,y,dream_context):
            owner=int(any(z<rz and (rx-x)%N<w and (ry-y)%N<h and rm==1 for rx,ry,w,h,rz,rm in roof_context[x//16,y//16]));rule='WATER_EFFECT_WITH_STORED_INTERIOR_ROOF' if owner else 'ORIGINAL_OCEAN_EFFECT_RETAINED_NOT_PAINT_CUT'
        else:owner=point([x,y,z]);rule='WHOLE_ROOT_OWNER_DIRECTED_STORAGE_CONTEXT' if owner else 'UNPAINTED_NATIVE_RETENTION'
        root_owners[rid]=owner;root_plan.append({'id':rid,'map':owner,'rule':rule})
    if mixed:raise ValueError('Unexpected genuine mixed allocation: '+str(mixed[:8]))
    # Native barge assemblies are indivisible; surface transport and unpainted
    # Spinebreaker now remain0. Resolve attachment members with the assembly.
    assemblies={r['id']:[] for r in roots.values() if 'barge_dimensions_xy' in r}
    for r in roots.values():
        if r.get('barge_attachment_id') in assemblies:assemblies[r['barge_attachment_id']].append(r['id'])
    for rid,members in assemblies.items():
        for member in members:root_owners[member]=root_owners[rid]
    for row in root_plan:row['map']=root_owners[row['id']]
    descendants=[{'id':r['id'],'root_id':r['root_id'],'map':root_owners[r['root_id']]} for r in records if r['parent_id'] is not None]
    if len(descendants)!=3331:raise ValueError('Contained identity count mismatch')
    # The exact analysis preservation union uses component selectors, complete
    # original root footprints, native chunk roofs and explicit stage context.
    mask=bytearray(upper_mask)
    for cid,c in chamber.items():
        if owners[cid]:
            for y,lo,hi in c['floor_spans']:mask[y*N+lo:y*N+hi+1]=b'\1'*(hi-lo+1)
    footprint_crossings=[]
    for rid,r in roots.items():
        if not root_owners[rid]:continue
        x,y,z=r['world_xyz'];w,h=r.get('barge_dimensions_xy',r['dimensions_xy'])
        if r['shape_class']==14 and r['shape'] in MOUNTAINS and r['shape'] not in {436,437,444,448,466,477} and r['frame']==0 and tfa[r['shape']*3+2]&128:x,y,w,h=x//16*16+15,y//16*16+15,16,16
        for dy in range(h):
            for dx in range(w):
                xx,yy=(x-dx)%N,(y-dy)%N
                if guard(xx,yy):footprint_crossings.append([rid,xx,yy])
                mask[yy*N+xx]=1
    for b in opening:
        for y in range(b[1],b[3]+1):mask[y*N+b[0]:y*N+b[2]+1]=b'\1'*(b[2]-b[0]+1)
    # Protected authentic city and O1 context have absolute priority.
    if footprint_crossings:raise ValueError('Migration footprint intersects protected authentic context: '+str(footprint_crossings[:8]))
    transitions=[]
    for row in read('transition-dispositions-proposal.json')['transitions']:
        src=root_owners[row['source_record_id']];dest=row['destination_binding'];out={'id':row['id'],'source_record_id':row['source_record_id'],'source_map':src,'source_xyz':row['source_xyz'],'mode':row['mode'],'preserve':row['preserve'],'native_hatch_dependency':row.get('native_hatch_dependency')}
        if row['mode']=='coordinate':
            dst=point(row['destination_xyz']);out.update(destination_map=dst,destination_xyz=row['destination_xyz'],treatment='NATIVE_TYPE11' if src!=dst else 'NATIVE_TYPE7_MAP'+str(src))
        else:
            matches=[{'root_id':m['root_id'],'map':root_owners[m['root_id']]} for m in dest.get('initial_matches',[])];out.update(initial_matches=matches,treatment='PRESERVE_NATIVE_MARKER_QUERY' if matches else 'PRESERVE_ORIGINAL_UNMATCHED_NOOP')
        transitions.append(out)
    def bind(rows,xyzkey):
        out=[]
        for row in rows:
            c={k:v for k,v in row.items() if k not in ('proposed_binding','conditional_aboveground_components')};xyz=row.get(xyzkey)
            if xyz:c['revised_map']=point(xyz)
            out.append(c)
        return out
    literal=bind(read('literal-movement-bindings-proposal.json')['sites'],'effective_destination_xyz')
    computed=[]
    for d in read('computed-authored-bindings-proposal.json')['domains']:
        computed.append({'site':d['site'],'domain':d['domain'],'coverage':d['coverage'],'destinations':bind(d['destinations'],'xyz')})
    placement=bind(read('npc-placement-bindings-proposal.json')['destinations'],'xyz')
    actors=[{'npc':r['id'],'unused':r['unused'],'map':point([r['x'],r['y'],r['z']])} for r in original['npcs']]
    schedules=[{'row':i,'npc':r['id'],'map':point([r['x'],r['y'],0])} for i,r in enumerate(original['schedules'])]
    duties=defaultdict(set)
    for row in schedules:duties[row['npc']].add(row['map'])
    mixed_actors=[{'npc':r['npc'],'unused':r['unused'],'initial_map':r['map'],'schedule_maps':sorted(duties[r['npc']])} for r in actors if len(duties[r['npc']]|{r['map']})>1]
    replacements=[]
    for r in read('runtime-schedule-replacement-bindings-proposal.json')['replacements']:
        replacements.append({'site':r['site'],'receiver_npc':r['receiver_npc'],'duties':bind(r['duties'],'xyz')})
    fixups=[]
    for r in read('native-map-fixups.json')['fixups']:
        candidates=[{'id':rid,'map':root_owners[rid]} for rid in r['initial_candidate_ids']]
        domains={c['map'] for c in candidates}
        if len(domains)>1:raise ValueError('Native patch candidate domain requires explicit review')
        registration=next(iter(domains)) if domains else point(r['source_xyz'])
        fixups.append({'id':r['id'],'candidate_root_maps':candidates,'registration_map':registration,
                       'destination_map':point(r['destination_xyz']) if r['destination_xyz'] else None,
                       'native_action':r['action'],'source_contract':'native-map-fixups.json#'+r['id'],
                       'contract':'Keep original radius/shape/frame/quality/order/lift behavior; register on owning map, never whichever map is currently viewed; preserve original hatch rules'})
    # Preserve authored point terrain even where the recovered floor stencil has
    # no room. This closes a source-data requirement, not a walkability claim.
    mandatory=[]
    for r in literal:
        if r['revised_map']==1:mandatory.append(('literal:'+r['id'],r['effective_destination_xyz']))
    for d in computed:
        for r in d['destinations']:
            if r['revised_map']==1:mandatory.append((d['site']+':'+r['label'],r['xyz']))
    for r in placement:
        if r['revised_map']==1:mandatory.append(('placement:'+r['label'],r['xyz']))
    for r in original['npcs']:
        if point([r['x'],r['y'],r['z']])==1:mandatory.append(('actor:'+str(r['id']),[r['x'],r['y'],r['z']]))
    for i,r in enumerate(original['schedules']):
        if point([r['x'],r['y'],0])==1:mandatory.append(('schedule:'+str(i),[r['x'],r['y'],0]))
    for r in transitions:
        if r['source_map']==1:mandatory.append((r['id']+':source',r['source_xyz']))
        if r.get('destination_map')==1:mandatory.append((r['id']+':destination',r['destination_xyz']))
    added_points=0;corner_point_exemptions=[]
    for key,xyz in mandatory:
        x,y=xyz[:2]
        if cleanup_mask[y*N+x]:
            corner_point_exemptions.append({'site':key,'xyz':xyz,'treatment':'Preserve authored coordinate/map semantics; no original corner shore terrain copied toMap1; native void there'})
            continue
        if guard(x,y):raise ValueError('Authored Map1 point intersects protected geography')
        added_points+=not mask[y*N+x];mask[y*N+x]=1
    new11=[r for r in transitions if r['treatment']=='NATIVE_TYPE11']
    if not all(r['preserve']['frame'] in (0,5) and r['preserve']['original_coordinate_or_marker_selector']==255 and not r['native_hatch_dependency'] for r in new11):raise ValueError('Native intermap representative class changed')
    caller_distances=[]
    for c in read('quality-6b6-initial-domain.json')['initial_type5_callers']:
        x,y=c['xyz'][:2]
        distances=[max(min(abs(x-r['source_xyz'][0]),N-abs(x-r['source_xyz'][0])),min(abs(y-r['source_xyz'][1]),N-abs(y-r['source_xyz'][1]))) for r in new11]
        caller_distances.append({'root_id':c['caller_root_id'],'quality':c['initial_quality'],'nearest_native11_chebyshev':min(distances)})
    moves=read('movement-dispositions.json')['sites'];literal_byid={r['id']:r for r in literal}
    movement_contracts=[{'id':r['id'],'rule':r['rule'],'destination_map':literal_byid.get(r['id'],{}).get('revised_map'),
                         'contract':'EXPLICIT_AUTHORED_MAP' if r['id'] in literal_byid else 'CAPTURE_AUTHORED_OR_RUNTIME_DESTINATION_MAP_WITH_EXISTING_RULE; KEEP_GUARDS_AND_IDENTITY',
                         'source_rule_reference':'movement-dispositions.json#'+r['id']} for r in moves]
    scripted_created=[{'name':r['name'],'function':r['created_by_function'],'map':point([r['x'],r['y'],0])} for r in original['script_created_actors']]
    dependency_rows=[{'id':r['id'],'intrinsic':r['intrinsic'],'rule':r['rule'],
                      'revised_contract':'PRESERVE_GLOBAL_IDENTITY' if r['rule']=='GLOBAL_IDENTITY' else 'SAME_OWNING_MAP_NATIVE_BEHAVIOR; MAP_PROVENANCE_IF_CONTEXT_ESCAPES; NO_CONTINUOUS_SEAM_OR_PROJECTION_BACKEND',
                      'implementation_change_required':'SITE_RULE_AND_REVISED_OWNER_DEPENDENT; NOT_AN_ENGINE_DEFECT_COUNT'} for r in read('spatial-dependency-dispositions-proposal.json')['sites']]
    classifier=[{'id':r['id'],'xy':r['xy'],'owning_map':point(r['xy']),
                 'preserve_original_return':r['expected_return'],'opposite_map_contract':'Do not impersonate migrated authored allocation; apply original geographic fallback except retained authentic overlap'} for r in read('geographic-classifier-reference-probes.json')['probes']]
    source_geography=[]
    old_units={r['id']:r['review_units'] for r in read('architectural-candidates.json')['candidates']}
    for unit in read('regions.json')['regions']:
        members=[cid for cid,us in old_units.items() if unit['id'] in us]
        source_geography.append({'id':unit['id'],'title':unit['title'],'component_map_counts':dict(Counter(str(owners[cid]) for cid in members)),
                                 'component_ids':members,'usecode_dependencies':unit.get('script_dependencies',[]),
                                 'scope':'Selected component and complete context ownership; original review envelope is never a cut'})
    save(private/'mandatory-map1-authored-points.json',mandatory)
    component_rows=[{'id':cid,'map':owners[cid],'basis':'AUTHENTIC_MAINLAND_CONTEXT_OVERRIDES_APPROXIMATE_PAINT' if cid in surface_components else 'EXACT_DREAM_WHOLE_ENVIRONMENT_EXTENSION' if cid in extensions else 'OWNER_APPROVED_MONITOR' if cid in retention.components else 'OWNER_SELECTED_WHOLE_COMPONENT' if owners[cid] else 'OWNER_UNPAINTED_RETENTION','floor_tiles':c['floor_tiles']} for cid,c in chamber.items()]
    save(private/'canonical-root-selectors.json',root_plan);save(private/'contained-selectors.json',descendants)
    core_mask=bytearray(mask)
    mask,visible_halo,visible_needed,visible_conflicts,scenery_copies,retained_context_contacts,visible_summary=visible_surroundings(a.static,core_mask,records,root_owners,floor,floor_maps,surface,cleanup_mask,native_footprint)
    for name,value in [('map1-core-preservation-mask',core_mask),('map1-preservation-mask',mask),('map1-visible-background-mask',visible_halo),('map1-visible-required-mask',visible_needed),('map1-visible-conflict-mask',visible_conflicts)]:
        (private/(name+'.bin')).write_bytes(value)
    save(private/'map1-background-scenery-copies.json',scenery_copies)
    save(private/'map1-retained-visible-context-contacts.json',retained_context_contacts)
    save(ROOT/'inventory/owner-directed-visible-surroundings.json',visible_summary)
    def outside_spans(c):
        result=[]
        for y,lo,hi in c['floor_spans']:
            start=None
            for x in range(lo,hi+2):
                occupied=x<=hi and paint(x,y)!='migration'
                if occupied and start is None:start=x
                if not occupied and start is not None:result.append([y,start,x-1]);start=None
        return result
    extension_spans=[{'id':cid,'spans':outside_spans(c)} for cid,c in chamber.items() if owners[cid] and outside_spans(c)]
    # Keep exact data-derived pixels local. Public references use seed IDs and
    # semantic fingerprints rather than complete extracted floor resources.
    save(private/'extension-visual-selectors.json',extension_spans)
    changed_components=[r for r in component_rows if r['map'] and r['id'] not in set(read('approved-monitor-retention.json')['component_ids'])]
    ext_tiles=sum(1 for r in extension_spans for y,lo,hi in r['spans'] for x in range(lo,hi+1) if paint(x,y)!='migration')
    spans=[]
    for y in range(N):
        start=None
        for x in range(N+1):
            occupied=x<N and core_mask[y*N+x]
            if occupied and start is None:start=x
            if not occupied and start is not None:spans.append([y,start,x-1]);start=None
    save(private/'visual-selectors.json',{'migration':spans,'extensions':[s for r in extension_spans for s in r['spans']],
                                         'monitor':[s for cid in sorted(retention.components) for s in chamber[cid]['floor_spans']],
                                         'amber':amber,'opening':opening,'cleanup':correction_spans(cleanup_mask),'background':correction_spans(visible_halo),'context_conflicts':correction_spans(visible_conflicts)})
    terrain_audit=analyze_terrain(a.static,records,root_owners,mask,{r['source_root_id'] for r in scenery_copies})
    if not terrain_audit['fits_original_unsigned16_template_indices']:raise ValueError('Native terrain template capacity exceeded')
    root_extensions=[]
    for rid,r in roots.items():
        if root_owners[rid]!=1:continue
        x,y,w,h=native_footprint(r)
        if any(paint((x-dx)%N,(y-dy)%N)!='migration' for dy in range(h) for dx in range(w)):
            root_extensions.append(rid)
    save(private/'whole-root-extension-ids.json',root_extensions)
    # Future ocean candidates are a negative-space recovery proposal, not fill.
    # Retained roots, retained modeled floors and authentic surface dominate it.
    recovery=bytearray(core_mask) # Visible background copies never authorize Map0 ocean edits
    for (cx,cy),rid in cells.items():
        if regions[rid]['category']=='migration':
            for yy in range(cy*16,cy*16+16):recovery[yy*N+cx*16:yy*N+cx*16+16]=b'\1'*16
    for cid,c in chamber.items():
        if owners[cid]==0:
            for y,lo,hi in c['floor_spans']:recovery[y*N+lo:y*N+hi+1]=b'\0'*(hi-lo+1)
    for rid,r in roots.items():
        if root_owners[rid]!=0:continue
        x,y,w,h=native_footprint(r)
        for dy in range(h):
            for dx in range(w):recovery[((y-dy)%N)*N+(x-dx)%N]=0
    for at in range(N*N):
        if surface[at] or inside(at%N,at//N,city) or (at%N,at//N) in retention.xy:recovery[at]=0
    for at,yes in enumerate(cleanup_mask):
        if yes:recovery[at]=1
    (private/'future-ocean-recovery-candidates.bin').write_bytes(recovery)
    archive=(a.static/'initgame.dat').read_bytes();opaque=[]
    for offset,length in flex_entries(archive):
        if not length:continue
        member=archive[offset:offset+length];name=member[:13].split(b'\0')[0].decode('ascii')
        if name.lower() in ('npc.dat','schedule.dat'):
            opaque.append({'member':name,'payload_sha256':hashlib.sha256(member[13:]).hexdigest(),
                           'treatment':'Preserve original global resource once; NPC inventories inherit their unique actor, unchanged bytes; map assignments supplied separately'})
    summary={'schema_version':1,'visible_surroundings':{k:v for k,v in visible_summary.items() if k!='allocations'},'status':'OWNER_REVIEW_PROPOSAL; NO_CONVERSION','source_datasetId':manifest['datasetId'],'selection_file_sha256':hashlib.sha256(a.selection.read_bytes()).hexdigest(),'inputs':{n:hashlib.sha256((a.fixtures/n).read_bytes()).hexdigest() for n in ['inventory-v2.json','m1-world-records-barge-aware.json','global-partition-root-contacts-approved-monitor-A.json']},
             'component_maps':dict(Counter(str(r['map']) for r in component_rows)),'canonical_root_maps':dict(Counter(str(v) for v in root_owners.values())),'contained_maps':dict(Counter(str(r['map']) for r in descendants)),
             'canonical_root_selection_sha256':digest(root_plan),'contained_selection_sha256':digest(descendants),'map1_preserved_tiles':sum(mask),'map1_preservation_mask_sha256':hashlib.sha256(mask).hexdigest(),
             'opaque_native_actor_resources':opaque,'identity_count_scope':'Canonical world IFIX/IREG/terrain roots and their IREG contents; original NPC.DAT inventories are additionally preserved unchanged once, not counted as those3331 IREG descendants',
             'whole_roots_extending_beyond_paint':len(root_extensions),'whole_root_extension_ids_sha256':digest(root_extensions),
             'future_ocean_recovery_candidate_tiles':sum(recovery),'future_ocean_recovery_candidate_sha256':hashlib.sha256(recovery).hexdigest(),'future_ocean_fill_authorized':False,
             'map0_flat_policy':terrain_audit['Map0_rule'],
             'map1_flat_policy':terrain_audit['Map1_rule'],'terrain_template_dry_run':terrain_audit,
             'new_derived_object_projections':0,'mixed_root_contacts_after_whole_allocation_extension':len(mixed),'protected_footprint_intersections':len(footprint_crossings),'monitor_roots_retained':len(retention.roots),
             'authentic_surface_protection':surface_evidence,'surface_protected_component_ids':sorted(set(surface_components)),
             'corner_authored_point_terrain_exemptions':corner_point_exemptions,'mandatory_map1_authored_points':len(mandatory),'additional_authored_point_terrain_cells':added_points,
             'native11_bounded_review':{'frames':dict(Counter(str(r['preserve']['frame']) for r in new11)),'all_coordinate_selector255':True,'no_new_native_hatch_dependency':True,'6b6_initial_caller_distances':caller_distances,'representative_native_evidence':'Reuse existing22 passing assertions with recorded original fixture failures; same kind/frame class, no new runtime claims'},
             'exact_extension_component_ids':[r['id'] for r in extension_spans],'additional_floor_tiles_outside_paint':ext_tiles,'additional_wholly_unpainted_Dream_components':sorted(extensions),
             'opening_stage_context_boxes':opening,'fawn_city_conservative_retention_guard':city,'amber_migration_extent':amber,'owner_geographic_corrections':corrections,
             'transitions':dict(Counter(r['treatment'] for r in transitions)),'initial_actors':dict(Counter(str(r['map']) for r in actors)),'schedules':dict(Counter(str(r['map']) for r in schedules)),
             'mixed_actor_domains':mixed_actors,'literal_destinations':dict(Counter(str(r.get('revised_map')) for r in literal)),
             'computed_destinations':dict(Counter(str(r.get('revised_map')) for d in computed for r in d['destinations'])),
             'barge_assemblies':[{'root_id':rid,'map':root_owners[rid],'world_members':len(members)} for rid,members in assemblies.items()],
             'native_fixups':fixups,'required_owner_decisions':['Approve proposed exact complete selected offstage partition, including detached aboveground Sunrise/Balance and inert storage patches; authentic Fawn city stays0 under existing explicit direction','Approve exact Dream/crypt whole-component extensions, complete opening tails and associated whole-root context beyond paint','Approve complete Claw offstage allocation including isolated snowy turret context, avoiding an artificial turret/cave split','Accept or amend M1 engineering specification; separately authorize WP4/WP5 and retained prerequisites if desired; no approval assumed'],
             'binding_provisional_treatment':'Explicit owner corrections bind upper-left void/island and amber toMap1; corner shore cleanup is approved design scope, deferred to ocean work without preservation copy',
             'not_tested':['Converted-world collision/visual/gameplay fidelity','WP4/WP5 implementation','Ocean restoration/sailing'], 'conversion_authorized':False,'M1_accepted':False}
    save(ROOT/'inventory/owner-directed-partition-design.json',summary)
    for name,data in [('components',component_rows),('regions',source_geography),('transitions',transitions),('literal-movement',literal),('movement-contracts',movement_contracts),('computed-destinations',computed),('placement-table',placement),('actors',actors),('schedules',schedules),('runtime-replacements',replacements),('created-actors',scripted_created),('native-fixups',fixups),('spatial-dependencies',dependency_rows),('classifier-probes',classifier)]:
        save(ROOT/('inventory/owner-directed-'+name+'.json'),{'schema_version':1,'status':'PROPOSED_DESIGN_ONLY','partition_sha256':digest(summary),'rows':data})
    print(json.dumps(summary))


if __name__=='__main__':main()
