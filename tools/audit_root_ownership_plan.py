"""Reconcile proposed root ownership rules without generating game resources.

Only aggregate counts and selection fingerprints are published. Unselected roots
retain original Map0 provisionally; this is not proof of final scene completeness.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
from reproduce_floor_model import MOUNTAINS


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--records',type=Path,required=True)
    p.add_argument('--contacts',type=Path,required=True)
    p.add_argument('--upper',type=Path,required=True)
    p.add_argument('--static',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    a = p.parse_args()
    repo = Path(__file__).resolve().parents[1]
    read = lambda name:json.loads((repo/name).read_text())
    fixture = json.loads(a.records.read_text());records = fixture['records']
    tfa = (a.static/'tfa.dat').read_bytes()
    if hashlib.sha256(tfa).hexdigest()!=fixture['source_sha256']['tfa.dat']:
        raise ValueError('TFA source mismatch')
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
        if rid in groups:
            group = groups[rid];tag = 'EXACT_'+group['id']
            owner = 0 if group['treatment'].startswith('RETAIN_MAP0') else 1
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
        for flag in flags:
            gates[flag] += 1
        counts[tag] += 1
        plan.append({'root_id':rid,'map':owner,'rule':tag,'gates':sorted(flags)})
    owners = {r['root_id']:r['map'] for r in plan}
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
    a.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
