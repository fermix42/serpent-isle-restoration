"""Reconcile proposed root ownership rules without generating game resources.

Only aggregate counts and selection fingerprints are published. Unselected roots
retain original Map0 provisionally; this is not proof of final scene completeness.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
import struct
from pathlib import Path
from reproduce_floor_model import MOUNTAINS
from geographic_retention import Retention


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def audit_preserved_mask(args,read,records,owners,scenes,transitions,context_rows):
    mask = bytearray(args.floor_mask.read_bytes())
    cross = read('inventory/native-coverage-crosswalk-proposal.json')
    if len(mask)!=3072*3072 or set(mask)-{0,1} or hashlib.sha256(mask).hexdigest()!=cross['ownership_mask_sha256']:
        raise ValueError('Floor ownership mask mismatch')
    stages = {'original_proposed_floor':sum(mask)}
    approved=Retention(Path(__file__).resolve().parents[1],json.loads(args.inventory.read_text()),records,(args.static/'tfa.dat').read_bytes())
    for x,y in approved.xy:mask[y*3072+x]=0
    stages['after_approved_monitor_retention']=sum(mask)
    exclusions = [r for r in read('inventory/transition-endpoint-reviews.json')['areas']
                  if r.get('map1_floor_mask_exclusion')]
    for area in exclusions:
        x0,y0,z0,x1,y1,z1 = area['retention_volume_xyz_inclusive']
        if area['proposed_map']!=0 or (z0,z1)!=(0,255):
            raise ValueError('Full-column Map0 exclusion required for2D floor mask')
        for y in range(y0,y1+1):
            mask[y*3072+x0:y*3072+x1+1] = b'\0'*(x1-x0+1)
    stages['after_actual_site_retention_exclusions'] = sum(mask)
    for r in records:
        if r['parent_id'] is not None or owners[r['id']]!=1:
            continue
        x,y,z = r['world_xyz'];w,h = r['dimensions_xy']
        for dy in range(h):
            for dx in range(w):
                mask[((y-dy)%3072)*3072+(x-dx)%3072] = 1
    stages['with_map1_root_footprints'] = sum(mask)
    source_roots = {r['id']:r for r in records if r['parent_id'] is None}
    for context in context_rows:
        if context['projection_map']!=1:
            continue
        r = source_roots[context['canonical_id']]
        x,y,z = r['world_xyz'];w,h = r['dimensions_xy']
        for dy in range(h):
            for dx in range(w):mask[((y-dy)%3072)*3072+(x-dx)%3072] = 1
    stages['with_map1_linked_context_footprints'] = sum(mask)
    for scene in scenes['scenes']:
        x0,y0,x1,y1 = scene['anchor_xy_inclusive']
        for y in range(y0,y1+1):
            mask[y*3072+x0:y*3072+x1+1] = b'\1'*(x1-x0+1)
    stages['with_exact_detached_scenes'] = sum(mask)
    cuts = read('inventory/entrance-cut-proposals.json')
    for cut in cuts['entrances']:
        if cut.get('current_status')=='ELIMINATED_BY_OWNER_APPROVED_OPTION_A':continue
        collar = cut['context_collars'];ys = collar['y_inclusive']
        xs = collar.get('map1_retains_original_exterior_x_inclusive')
        if xs is None:
            x = collar['map1_retains_original_exit_ground_x'];xs = [x,x]
        for y in range(ys[0],ys[1]+1):
            for x in range(xs[0],xs[1]+1):mask[y*3072+x] = 1
        for direction in ('entry','exit'):
            leg = cut[direction]
            for y in range(leg['y_inclusive'][0],leg['y_inclusive'][1]+1):mask[y*3072+leg['source_x']] = 1
    stages['with_proposed_collar_planes'] = sum(mask)
    required_flats = read('inventory/mandatory-terrain-preservation-points.json')
    if required_flats['map']!=1:
        raise ValueError('Mandatory terrain point map mismatch')
    for row in required_flats['points']:
        x,y = row['xy'];mask[y*3072+x] = 1
    stages['with_authored_void_flat_preservation'] = sum(mask)
    map0_mask = bytearray(b'\1'*(3072*3072))
    for scene in scenes['scenes']:
        x0,y0,x1,y1 = scene['anchor_xy_inclusive']
        for y in range(y0,y1+1):map0_mask[y*3072+x0:y*3072+x1+1] = b'\0'*(x1-x0+1)
    map0_context_ids = {r['canonical_id'] for r in context_rows if r['projection_map']==0}
    map0_footprint_checks = 0;map0_footprint_conflicts = []
    for r in source_roots.values():
        if owners[r['id']]!=0 and r['id'] not in map0_context_ids:
            continue
        map0_footprint_checks += 1
        x,y,z = r['world_xyz'];w,h = r['dimensions_xy']
        if any(not map0_mask[((y-dy)%3072)*3072+(x-dx)%3072] for dy in range(h) for dx in range(w)):
            map0_footprint_conflicts.append(r['id'])
    for area in exclusions:
        x0,y0,z0,x1,y1,z1 = area['retention_volume_xyz_inclusive']
        if any(mask[y*3072+x] for y in range(y0,y1+1) for x in range(x0,x1+1)):
            raise ValueError('Map1 footprint/scene/collar conflicts with full-column Map0 retention')
    points = []
    map0_points = []
    def add(kind,label,xyz,mapnum):
        if mapnum==1:
            points.append({'kind':kind,'id':label,'xyz':xyz,'preserved':bool(mask[xyz[1]*3072+xyz[0]])})
        elif mapnum==0:
            map0_points.append({'kind':kind,'id':label,'xyz':xyz,'preserved':bool(map0_mask[xyz[1]*3072+xyz[0]])})
    for row in transitions['transitions']:
        add('transition_source',row['id'],row['source_xyz'],row['source_binding']['map'])
        if row['destination_xyz'] is not None:add('transition_destination',row['id'],row['destination_xyz'],row['destination_binding']['map'])
        for mark in row['destination_binding'].get('initial_matches',[]):add('initial_marker',row['id'],mark['xyz'],mark['binding']['map'])
    for row in read('inventory/literal-movement-bindings-proposal.json')['sites']:
        add('literal_move',row['id'],row['effective_destination_xyz'],row['proposed_binding']['map'])
    for row in read('inventory/computed-authored-bindings-proposal.json')['domains']:
        for n,d in enumerate(row['destinations']):add('computed_point',row['site']+'/'+str(n),d['xyz'],d['proposed_binding']['map'])
    for row in read('inventory/npc-placement-bindings-proposal.json')['destinations']:
        add('npc_table',str(row['npc_number'])+'/'+str(row['scene_values']),row['xyz'],row['proposed_binding']['map'])
    original = json.loads(args.inventory.read_text(encoding='utf-8'))
    actors = {r['id']:r for r in original['npcs']}
    bindings = read('inventory/actor-schedule-map-bindings-proposal.json')
    if hashlib.sha256(args.inventory.read_bytes()).hexdigest()!=bindings['inventory_sha256']:
        raise ValueError('Original actor/schedule inventory mismatch')
    for row in bindings['actors']:
        actor = actors[row['npc']];add('initial_actor',str(row['npc']),[actor['x'],actor['y'],actor['z']],row['proposed_binding']['map'])
    for row in bindings['schedules']:
        duty = original['schedules'][row['original_row_index']];add('original_schedule',str(row['original_row_index']),[duty['x'],duty['y'],0],row['proposed_binding']['map'])
    fill = read('inventory/candidate-exterior-terrain-proposal.json')
    mapdata = (args.static/'u7map').read_bytes();chunks = (args.static/'u7chunks').read_bytes()
    if hashlib.sha256(mapdata).hexdigest()!=fill['source_map_sha256'] or hashlib.sha256(chunks).hexdigest()!=fill['source_chunks_sha256']:
        raise ValueError('Candidate fill source terrain mismatch')
    for row in required_flats['points']:
        x,y = row['xy'];sc = y//256*12+x//256;chunk = y%256//16*16+x%256//16
        template = struct.unpack_from('<H',mapdata,(sc*256+chunk)*2)[0]
        wordval = struct.unpack_from('<H',chunks,template*512+(y%16*16+x%16)*2)[0]
        if wordval!=int(row['expected_original_word_hex'],16):
            raise ValueError('Mandatory authored void flat source mismatch')
    approved_overlap=sum(mask[y*3072+x] for x,y in approved.xy)
    if approved_overlap:raise ValueError('Map1 terrain leaks into approved Monitor context')
    outside = [r for r in points if not r['preserved']]
    for row in outside:
        x,y,z = row['xyz'];sc = y//256*12+x//256;chunk = y%256//16*16+x%256//16
        template = struct.unpack_from('<H',mapdata,(sc*256+chunk)*2)[0]
        wordval = struct.unpack_from('<H',chunks,template*512+(y%16*16+x%16)*2)[0]
        shape,frame = wordval&1023,(wordval>>10)&31
        row['original_flat'] = {'shape':shape,'frame':frame}
        row['original_cell_word_hex'] = f'{wordval:04x}'
        row['base_flat_matches_proposed_fill'] = wordval==int(fill['terrain_cell_word_hex'],16)
        row['scope'] = 'BASE_FLAT_ONLY; ROOF_VOLUME_IDENTITY_AND_SAFETY_NOT_CERTIFIED'
    if args.preserved_mask_output:
        target = args.preserved_mask_output.resolve()
        repo = Path(__file__).resolve().parents[1]
        if repo==target or repo in target.parents:
            raise ValueError('Raw analysis mask must stay outside public research repository')
        if target.exists():
            if target.read_bytes()!=mask:
                raise ValueError('Refuse to overwrite a different retained analysis mask')
        else:
            target.write_bytes(mask)
    if args.map0_preserved_mask_output:
        target = args.map0_preserved_mask_output.resolve()
        repo = Path(__file__).resolve().parents[1]
        if repo==target or repo in target.parents:
            raise ValueError('Raw Map0 analysis mask must remain local')
        if target.exists():
            if target.read_bytes()!=map0_mask:
                raise ValueError('Refuse to overwrite a different Map0 analysis mask')
        else:
            target.write_bytes(map0_mask)
    return {'scope':'Proposed2D preserved-terrain union only; not collision, complete volumes or a fill authorization',
            'approved_monitor_context_cells':len(approved.xy),'approved_monitor_map1_overlap':approved_overlap,
            'fill_authorized':False,'inventory_sha256':hashlib.sha256(args.inventory.read_bytes()).hexdigest(),
            'binding_policy_semantic_sha256':{name:digest(read('inventory/'+name)) for name in ('literal-movement-bindings-proposal.json','computed-authored-bindings-proposal.json','npc-placement-bindings-proposal.json','actor-schedule-map-bindings-proposal.json')},
            'floor_mask_sha256':cross['ownership_mask_sha256'],'mask_sha256':hashlib.sha256(mask).hexdigest(),
            'stages':stages,'cut_policy_semantic_sha256':digest(cuts),'point_counts':dict(Counter(r['kind'] for r in points)),
            'candidate_fill_policy_semantic_sha256':digest(fill),
            'mandatory_terrain_points_policy_semantic_sha256':digest(required_flats),
            'linked_context_policy_semantic_sha256':digest(read('inventory/shared-context-state-contract.json')),
            'map0_terrain_proposal':{'scope':'Retain original terrain outside the five exact detached-scene allocations before WP7; not full ocean restoration or native movement proof',
                                     'preserved_cells':sum(map0_mask),'mask_sha256':hashlib.sha256(map0_mask).hexdigest(),
                                     'reviewed_points':len(map0_points),'outside_preserved_mask':[r for r in map0_points if not r['preserved']],
                                     'root_and_context_footprint_checks':map0_footprint_checks,'footprint_conflicts':map0_footprint_conflicts,
                                     'fill_authorized':False},
            'outside_mask_base_flat_counts':dict(Counter('UNCHANGED_BASE_FLAT' if r['base_flat_matches_proposed_fill'] else 'BASE_FLAT_WOULD_CHANGE' for r in outside)),
            'outside_preserved_mask':outside}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--records',type=Path,required=True)
    p.add_argument('--contacts',type=Path,required=True)
    p.add_argument('--upper',type=Path,required=True)
    p.add_argument('--static',type=Path,required=True)
    p.add_argument('--floor-mask',type=Path)
    p.add_argument('--preserved-mask-output',type=Path,
                   help='Optional local-only analysis mask; never game resource output')
    p.add_argument('--map0-preserved-mask-output',type=Path,
                   help='Optional local-only conservative Map0 terrain mask; never game resources')
    p.add_argument('--inventory',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    a = p.parse_args()
    if bool(a.floor_mask)!=bool(a.inventory):
        p.error('--floor-mask and --inventory must be supplied together')
    repo = Path(__file__).resolve().parents[1]
    read = lambda name:json.loads((repo/name).read_text())
    fixture = json.loads(a.records.read_text());records = fixture['records']
    tfa = (a.static/'tfa.dat').read_bytes()
    if hashlib.sha256(tfa).hexdigest()!=fixture['source_sha256']['tfa.dat']:
        raise ValueError('TFA source mismatch')
    approved = Retention(repo,json.loads(a.inventory.read_text()),records,tfa)
    contacts = {r['root_id']:r for r in json.loads(a.contacts.read_text())['roots']}
    upper = {r['root_id']:r for r in json.loads(a.upper.read_text())['roots']}
    rules = read('inventory/root-layer-rules-proposal.json')
    scenes = read('inventory/detached-scene-selectors-proposal.json')
    shared = read('inventory/shared-snow-roof-boundary-proposal.json')
    if shared['source_records_sha256']!=hashlib.sha256(a.records.read_bytes()).hexdigest():
        raise ValueError('Shared roof policy source mismatch')
    shared_ids = set(shared['root_ids'])
    shared_terrain = {r['root_id']:r for r in shared['terrain_context_roots']}
    transition_policy = read('inventory/transition-dispositions-proposal.json')
    endpoint_policy = read('inventory/transition-endpoint-reviews.json')
    retention = [r for r in endpoint_policy['areas'] if 'retention_volume_xyz_inclusive' in r]
    reviewed_sources = {r['source_record_id']:r for r in transition_policy['transitions'] if r['source_binding']['basis'] in {'RETAIN_SOURCE_REVIEWED_OFF_ENVELOPE_PROPOSAL','EXACT_ENDPOINT_STATIC_CONTEXT_REVIEW'}}
    roofs = defaultdict(list)
    for r in records:
        if r['parent_id'] is not None or r['shape_class']!=14 or r['shape'] not in MOUNTAINS:
            continue
        x,y,z = r['world_xyz'];w,h = r['dimensions_xy']
        if r['shape'] not in {436,437,444,448,466,477} and r['frame']==0 and tfa[r['shape']*3+2]&128:
            x,y,w,h = x//16*16+15,y//16*16+15,16,16
        for cx,cy in {(xx%192,yy%192) for xx in range((x-w+1)//16,x//16+1) for yy in range((y-h+1)//16,y//16+1)}:
            roofs[cx,cy].append((r['id'],x,y,z,w,h))
    groups = {rid:g for g in rules['upper_exception_groups'] for rid in g['root_ids']}
    plan = [];counts = Counter();gates = Counter();scene_counts = Counter();conflicts = []
    for r in records:
        if r['parent_id'] is not None:
            continue
        rid = r['id'];c = contacts[rid];maps = c['candidate_maps'];x,y,z = r['world_xyz']
        selected = [s for s in scenes['scenes'] if s['anchor_xy_inclusive'][0]<=x<=s['anchor_xy_inclusive'][2] and s['anchor_xy_inclusive'][1]<=y<=s['anchor_xy_inclusive'][3]]
        retained = [s for s in retention if s['retention_volume_xyz_inclusive'][0]<=x<=s['retention_volume_xyz_inclusive'][3] and s['retention_volume_xyz_inclusive'][1]<=y<=s['retention_volume_xyz_inclusive'][4] and s['retention_volume_xyz_inclusive'][2]<=z<=s['retention_volume_xyz_inclusive'][5]]
        if len({s['proposed_map'] for s in retained})>1:
            raise ValueError('Conflicting actual-site retention volumes')
        if len(selected)>1:
            raise ValueError('Overlapping scene selectors')
        flags = []
        if rid in approved.roots:
            owner=0;tag='OWNER_APPROVED_MONITOR_WHOLE_ALLOCATION'
        elif retained:
            owner = retained[0]['proposed_map'];tag = 'EXACT_ACTUAL_SITE_RETENTION_VOLUME'
            if selected and owner!=selected[0]['proposed_map']:
                conflicts.append(rid)
        elif rid in groups:
            group = groups[rid];tag = 'EXACT_'+group['id']
            owner = 0 if group['treatment'].startswith('RETAIN_MAP0') else 1
            if group['id']=='ACTUAL_SITE_MEMORIAL_SUPERSTRUCTURE' and any(
                    1 in contacts[member]['candidate_maps'] for member in group['root_ids']):
                flags.append('SHARED_SUPERSTRUCTURE_CONTEXT_PENDING')
            if 'gate' in group:
                flags.append('CONTEXT_COPY_POLICY_PENDING')
            if selected and owner!=selected[0]['proposed_map']:
                conflicts.append(rid)
        elif c['barge_assembly']:
            owner = maps[0];tag = 'BARGE_ASSEMBLY'
        elif selected:
            owner = selected[0]['proposed_map'];tag = 'EXACT_DETACHED_SCENE'
            scene_counts[selected[0]['id']] += 1
            flags.append('DETACHED_SCENE_ACCEPTANCE_PENDING')
        elif retained:
            owner = retained[0]['proposed_map'];tag = 'EXACT_ACTUAL_SITE_RETENTION_VOLUME'
        elif rid=='TERRAIN:2B983E':
            owner = 0;tag = 'EXACT_SHARED_TERRAIN_CONTEXT'
            flags.append('CONTEXT_COPY_POLICY_PENDING')
        elif rid in shared_ids:
            if (r['shape'],r['frame'],z)!=(shared['expected_shape'],shared['expected_frame'],shared['expected_stored_lift']) or set(c['component_ids'])!=set(shared['expected_component_ids']):
                raise ValueError('Shared roof source identity/geometry mismatch')
            owner = shared['proposed_original_map'];tag = 'EXACT_SHARED_SNOW_ROOF_ORIGINAL'
            flags.append('SHARED_SNOW_ROOF_CONTEXT_PENDING')
        elif rid in shared_terrain:
            expected = shared_terrain[rid]
            if (r['shape'],r['frame'],r['world_xyz'])!=(expected['shape'],expected['frame'],expected['xyz']):
                raise ValueError('Shared terrain source identity mismatch')
            owner = shared['proposed_original_map'];tag = 'EXACT_SHARED_SNOW_TERRAIN_ORIGINAL'
            flags.append('CONTEXT_COPY_POLICY_PENDING')
        elif rid in reviewed_sources and not maps:
            row = reviewed_sources[rid];owner = row['source_binding']['map'];tag = 'EXACT_REVIEWED_TRANSITION_SOURCE'
            flags.append('SOURCE_ALLOCATION_STRUCTURAL_CLOSURE_PENDING')
            if row['conditional_aboveground_components']:
                flags.append('ABOVEGROUND_ELIGIBILITY_PENDING')
        elif len(maps)>1:
            owner = None;tag = 'MIXED_ROOT_UNRESOLVED'
        elif maps==[1] and z>=5 and rid not in upper:
            owner = 1;tag = 'MOUNTAIN_CONTEXT_OWNER'
            flags.append('ROOF_CONTEXT_POLICY_PENDING')
        elif maps==[1] and z>=5:
            if upper[rid]['classification']!='ANCHOR_BELOW_STORED_ROOF':
                raise ValueError('Unreviewed upper exception')
            owner = 1;tag = 'UPPER_INTERIOR'
        elif maps:
            owner = maps[0];tag = 'UNAMBIGUOUS_ROOT_CONTACT'
        else:
            roof_maps = set();conditional_roof = False
            for rr,rx,ry,rz,w,h in roofs[x//16,y//16]:
                if z<rz and (rx-x)%3072<w and (ry-y)%3072<h:
                    roof_maps.update(contacts[rr]['candidate_maps'])
                    conditional_roof |= bool(contacts[rr]['conditional_component_ids'])
            if len(roof_maps)==1:
                owner = next(iter(roof_maps));tag = 'NO_FLOOR_STORED_ROOF_CONTEXT'
                if conditional_roof:
                    flags.append('ABOVEGROUND_ELIGIBILITY_PENDING')
            elif roof_maps:
                owner = None;tag = 'NO_FLOOR_MIXED_ROOF_CONTEXT'
            else:
                owner = 0;tag = 'UNSELECTED_ORIGINAL_MAP0_RETENTION'
        if c['conditional_component_ids']:
            flags.append('ABOVEGROUND_ELIGIBILITY_PENDING')
        if owner==1 and rid in reviewed_sources and any('ABOVEGROUND_ALLOCATION_ELIGIBILITY' in flag for flag in reviewed_sources[rid]['inherited_review_flags']):
            flags.append('ABOVEGROUND_ELIGIBILITY_PENDING')
        flags = sorted(set(flags))
        for flag in flags:
            gates[flag] += 1
        counts[tag] += 1
        plan.append({'root_id':rid,'map':owner,'rule':tag,'gates':sorted(flags)})
    owners = {r['root_id']:r['map'] for r in plan}
    context_policy = read('inventory/shared-context-state-contract.json')
    context_gates = {'ROOF_CONTEXT_POLICY_PENDING','SHARED_SNOW_ROOF_CONTEXT_PENDING','CONTEXT_COPY_POLICY_PENDING','SHARED_SUPERSTRUCTURE_CONTEXT_PENDING'}
    context_rows = [{'canonical_id':r['root_id'],'canonical_map':r['map'],'projection_map':1-r['map'],
                     'source_gates':sorted(set(r['gates'])&context_gates)}
                    for r in plan if set(r['gates'])&context_gates]
    if counts['EXACT_SHARED_SNOW_ROOF_ORIGINAL']!=len(shared_ids) or len(shared_ids)!=len(shared['root_ids']):
        raise ValueError('Missing/duplicate shared roof identities')
    if counts['EXACT_SHARED_SNOW_TERRAIN_ORIGINAL']!=len(shared_terrain) or len(shared_terrain)!=len(shared['terrain_context_roots']):
        raise ValueError('Missing/duplicate shared terrain identities')
    descendants = Counter(str(owners[r['root_id']]) for r in records if r['parent_id'] is not None)
    checks = []
    for row in transition_policy['transitions']:
        checks.append({'transition':row['id'],'endpoint':'source','root_id':row['source_record_id'],
                       'expected_map':row['source_binding']['map'],'proposed_root_map':owners[row['source_record_id']]})
        for marker in row['destination_binding'].get('initial_matches',[]):
            checks.append({'transition':row['id'],'endpoint':'initial_marker','root_id':marker['root_id'],
                           'expected_map':marker['binding']['map'],'proposed_root_map':owners[marker['root_id']]})
    native = read('inventory/native-map-fixups.json')
    fixup_bindings = [{'id':r['id'],'candidate_root_maps':[{'root_id':rid,'map':owners[rid]} for rid in r['initial_candidate_ids']],
                       'scope':'INITIAL_CANDIDATE_MAPS_ONLY; NATIVE_FILTER_ORDER_AND_DYNAMIC_TARGETS_PRESERVED'} for r in native['fixups']]
    result = {'schema_version':1,'scope':'Proposed whole-root ownership reconciliation; not final geometry, context policy or conversion acceptance',
              'approved_retention_policy_semantic_sha256':digest(approved.policy),
              'approved_retention_summary':{'component_count':33,'floor_cells':10908,'context_xy_cells':len(approved.xy),'associated_roots':len(approved.roots),'native_roof_roots':len(approved.roofs),'associated_root_ids_sha256':digest(sorted(approved.roots)),'all_associated_roots_map0':all(owners[rid]==0 for rid in approved.roots),'new_monitor_seams':0},
              'input_sha256':{k:hashlib.sha256(path.read_bytes()).hexdigest() for k,path in [('records',a.records),('contacts',a.contacts),('upper',a.upper)]},
              'rule_policy_semantic_sha256':digest(rules),'scene_policy_semantic_sha256':digest(scenes),
              'shared_roof_policy_semantic_sha256':digest(shared),
              'transition_policy_semantic_sha256':digest(transition_policy),
              'endpoint_policy_semantic_sha256':digest(endpoint_policy),
              'native_fixup_policy_semantic_sha256':digest(native),'native_fixup_bindings':fixup_bindings,
              'transition_root_checks':len(checks),
              'transition_root_mismatches':[r for r in checks if r['expected_map']!=r['proposed_root_map']],
              'root_count':len(plan),'root_maps':dict(Counter(str(r['map']) for r in plan)),
              'descendant_maps':dict(descendants),'rule_counts':dict(counts),'gate_counts':dict(gates),
              'exact_scene_root_counts':dict(scene_counts),'scene_exception_conflicts':conflicts,
              'unresolved_root_ids':[r['root_id'] for r in plan if r['map'] is None],
              'plan_semantic_sha256':digest(plan)}
    result['linked_context_proposal'] = {
        'scope':'Residual counterfactual context candidates only; require geographically justified approved split, not a blanket engine requirement',
        'policy_semantic_sha256':digest(context_policy),'selection_semantic_sha256':digest(context_rows),
        'canonical_roots':len(context_rows),'projection_count':len(context_rows),
        'canonical_map_counts':dict(Counter(str(r['canonical_map']) for r in context_rows)),
        'projection_map_counts':dict(Counter(str(r['projection_map']) for r in context_rows)),
        'identity_rule':'One canonical original root; opposite-map representations share state and canonical identity under proposed engine contract'}
    if a.floor_mask:
        result['preserved_cell_mask_audit'] = audit_preserved_mask(a,read,records,owners,scenes,transition_policy,context_rows)
    a.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
