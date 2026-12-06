"""Bind all322 original teleport records to proposed spatial evidence.

Unresolved points inside review envelopes remain explicit; an envelope is never
used as a positive Map1 cut. Outside selected evidence, original Map0 retention
is a proposal, subject to non-roofed allocation overrides. No game data written.
"""
import argparse
from array import array
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path

from reproduce_floor_model import MOUNTAINS, N
from geographic_retention import Retention

NORMAL = MOUNTAINS-{436, 437, 444, 448, 466, 477}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inventory', type=Path, required=True)
    p.add_argument('--records', type=Path, required=True)
    p.add_argument('--root-contacts', type=Path, required=True)
    p.add_argument('--upper-layers', type=Path, required=True)
    p.add_argument('--static', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--movement-output', type=Path,
                   help='Optional proposed bindings for literal scripted movement destinations')
    p.add_argument('--computed-output', type=Path,
                   help='Optional proposed bindings for reviewed authored computed subdomains')
    p.add_argument('--npc-table-output', type=Path,
                   help='Optional proposed bindings for authored NPC placement helper84E')
    p.add_argument('--actor-map-output', type=Path,
                   help='Optional map-only initial actor/schedule dependency inventory')
    p.add_argument('--replacement-map-output', type=Path,
                   help='Optional proposed maps for source-verified selected runtime schedule replacements')
    args = p.parse_args()
    repo = Path(__file__).resolve().parents[1]
    read = lambda name: json.loads((repo/name).read_text())
    transitions = read('inventory/transitions.json')['teleport_eggs']
    component_policy = read('inventory/component-ownership-proposal.json')
    components = {r['id']: r for r in component_policy['components']}
    crosswalk = read('inventory/native-coverage-crosswalk-proposal.json')
    record_fixture = json.loads(args.records.read_text())
    roots = {r['id']: r for r in record_fixture['records'] if r['parent_id'] is None}
    contacts = {r['root_id']: r for r in json.loads(args.root_contacts.read_text())['roots']}
    tiny = {r['id']: r['candidate_maps'] for r in json.loads(args.root_contacts.read_text())['tiny_components']}
    upper = {r['root_id']: r for r in json.loads(args.upper_layers.read_text())['roots']}
    off_policy = read('inventory/off-envelope-dispositions-proposal.json')
    overrides = {r['id']: r for r in off_policy['transitions']}
    regions = read('inventory/regions.json')['regions']
    endpoint_reviews = read('inventory/transition-endpoint-reviews.json')
    anchor_policy = read('inventory/spatial-anchor-reviews.json')
    scene_policy = read('inventory/detached-scene-selectors-proposal.json')
    anchor_reviews = {}
    for area in anchor_policy['areas']:
        for xyz in area['points_xyz']:
            key = tuple(xyz)
            if key in anchor_reviews and anchor_reviews[key]['proposed_map'] != area['proposed_map']:
                raise ValueError('Conflicting exact anchor reviews')
            anchor_reviews[key] = area
    endpoint_overrides = {(b['transition'], b['endpoint']): area for area in endpoint_reviews['areas'] for b in area['bindings']}
    original_inventory = json.loads(args.inventory.read_text())
    chambers = original_inventory['chambers']
    floor = array('H', [0])*(N*N)
    for i, chamber in enumerate(chambers, 1):
        for y, x0, x1 in chamber['floor_spans']:
            floor[y*N+x0:y*N+x1+1] = array('H', [i])*(x1-x0+1)
    additions = {tuple(xy): r['proposed_map'] for r in crosswalk['new_roof_coverage_dispositions'] for xy in r['cells_xy']}
    tfa = (args.static/'tfa.dat').read_bytes()
    if hashlib.sha256(tfa).hexdigest() != record_fixture['source_sha256']['tfa.dat']:
        raise ValueError('TFA must match the record fixture')
    retention = Retention(repo, original_inventory, list(roots.values()), tfa)
    hatch = {rid: r['effect'] for r in read('inventory/native-map-fixups.json')['hatch_rules'] for rid in r['initial_egg_ids']}
    roof_chunks = defaultdict(list)
    for record in roots.values():
        if record['shape_class'] != 14 or record['shape'] not in MOUNTAINS:
            continue
        x, y, z = record['world_xyz']
        w, h = record['dimensions_xy']
        if record['shape'] in NORMAL and record['frame'] == 0 and tfa[record['shape']*3+2] & 128:
            x, y, w, h = (x//16)*16+15, (y//16)*16+15, 16, 16
        keys = {(xx % (N//16), yy % (N//16)) for xx in range((x-w+1)//16, x//16+1) for yy in range((y-h+1)//16, y//16+1)}
        for key in keys:
            roof_chunks[key].append((record['id'], x, y, z, w, h))

    def point(xyz):
        x, y, z = xyz
        if retention.contains(xyz):
            return {'map':0,'basis':'OWNER_APPROVED_MONITOR_ALLOCATION','component_ids':sorted(retention.components & {chambers[floor[y*N+x]-1]['id']}) if floor[y*N+x] else [],'source_reference':'inventory/approved-monitor-retention.json'}
        if tuple(xyz) in anchor_reviews:
            review = anchor_reviews[tuple(xyz)]
            return {'map': review['proposed_map'], 'basis': 'EXACT_REVIEWED_SURFACE_ANCHOR',
                    'component_ids': [], 'area': review['id'],
                    'source_reference': 'inventory/spatial-anchor-reviews.json'}
        for area in endpoint_reviews['areas']:
            if 'retention_volume_xyz_inclusive' in area:
                a, b, c, d, e, f = area['retention_volume_xyz_inclusive']
                if a <= x <= d and b <= y <= e and c <= z <= f:
                    return {'map': area['proposed_map'], 'basis': 'EXACT_ACTUAL_SITE_RETENTION_VOLUME', 'component_ids': [], 'area': area['id']}
        selected_scenes = [r for r in scene_policy['scenes'] if r['anchor_xy_inclusive'][0]<=x<=r['anchor_xy_inclusive'][2] and r['anchor_xy_inclusive'][1]<=y<=r['anchor_xy_inclusive'][3]]
        if len(selected_scenes)>1:
            raise ValueError('Overlapping exact scene selectors')
        if selected_scenes:
            scene = selected_scenes[0]
            return {'map':scene['proposed_map'],'basis':'EXACT_DETACHED_SCENE_SELECTOR','component_ids':[],
                    'area':scene['id'],'source_reference':'inventory/detached-scene-selectors-proposal.json'}
        label = floor[y*N+x]
        if label and z < 5:
            cid = chambers[label-1]['id']
            domain = [components[cid]['proposed_map']] if cid in components else tiny[cid]
            return {'map': domain[0] if len(domain) == 1 else 0 if not domain else None,
                    'basis': 'EXACT_AUTHORED_FLOOR' if domain else 'UNSEEDED_TINY_PRESERVE_MAP0', 'component_ids': [cid]}
        if (x, y) in additions and z < 5:
            return {'map': additions[x, y], 'basis': 'NATIVE_COVERAGE_ADDITION_CONTEXT', 'component_ids': []}
        candidates, roof_ids, cids = set(), [], set()
        for rid, rx, ry, rz, w, h in roof_chunks[x//16, y//16]:
            if z < rz and (rx-x) % N < w and (ry-y) % N < h:
                binding = contacts[rid]
                candidates.update(binding['candidate_maps'])
                roof_ids.append(rid)
                cids.update(binding['component_ids'])
        if len(candidates) == 1:
            return {'map': next(iter(candidates)), 'basis': 'STORED_ROOF_ALLOCATION_CONTEXT', 'component_ids': sorted(cids), 'roof_ids': roof_ids}
        boxes = [r['id'] for r in regions if any(a <= x <= c and b <= y <= d for a, b, c, d in r['review_boxes'])]
        if not boxes and not candidates:
            return {'map': 0, 'basis': 'OUTSIDE_RECORDED_ALLOCATION_EVIDENCE_RETAIN_MAP0', 'component_ids': []}
        return {'map': None, 'basis': 'EXACT_NON_ROOFED_OR_MIXED_ALLOCATION_BINDING_REQUIRED', 'component_ids': sorted(cids), 'review_context_units': boxes}

    def source(record):
        rid = record['id']
        if rid in retention.roots:return {'map':0,'basis':'OWNER_APPROVED_MONITOR_WHOLE_ROOT','component_ids':contacts[rid]['component_ids'],'source_reference':'inventory/approved-monitor-retention.json'}
        binding = contacts[rid]
        domain = binding['candidate_maps']
        xyz = record['world_xyz']
        if len(domain) == 1 and (xyz[2] < 5 or (rid in upper and upper[rid]['classification'] == 'ANCHOR_BELOW_STORED_ROOF')):
            return {'map': domain[0], 'basis': 'EXACT_SOURCE_ROOT_CONTACT_AND_LAYER', 'component_ids': binding['component_ids']}
        return point(xyz)

    rows = []
    for original in transitions:
        rid = original['source_ireg']+':'+format(original['record_offset'], '06X')
        record = roots[rid]
        assert record['world_xyz'] == original['source_xyz'] and record['data1'] & 255 == original['quality']
        assert record['egg_type'] == 7 and not(record['shape'] == 275 and record['frame'] == 6)
        src = source(record)
        if original['mode'] == 'coordinate':
            xyz = [int(v, 16) for v in original['destination'].split(',')]+[original['destination_z']]
            dst = point(xyz)
        else:
            xyz = None
            matches = []
            for xy in original['marker_matches']:
                x, y = (int(v, 16) for v in xy.split(','))
                for marker in roots.values():
                    if marker['world_xyz'][:2] == [x, y] and marker['shape'] == 275 and marker['frame'] == 6 and marker.get('data1', -1) & 255 == original['quality']:
                        matches.append({'root_id': marker['id'], 'xyz': marker['world_xyz'], 'binding': source(marker)})
            domains = {m['binding']['map'] for m in matches}
            dst = {'map': next(iter(domains)) if len(domains) == 1 else None, 'basis': 'INITIAL_MARKER_MAP_EVIDENCE; LOOKUP_REMAINS_DYNAMIC', 'initial_matches': matches}
        if original['id'] in overrides:
            manual = overrides[original['id']]
            src = {**src, 'map': manual['proposed_source_map'], 'basis': 'RETAIN_SOURCE_REVIEWED_OFF_ENVELOPE_PROPOSAL', 'source_reference': 'inventory/off-envelope-dispositions-proposal.json'}
            dst = {**dst, 'map': manual['proposed_destination_map'], 'basis': 'RETAIN_SOURCE_REVIEWED_OFF_ENVELOPE_PROPOSAL', 'source_reference': 'inventory/off-envelope-dispositions-proposal.json'}
        for which, binding in (('source', src), ('destination', dst)):
            if (original['id'], which) in endpoint_overrides:
                review = endpoint_overrides[original['id'], which]
                binding.update({'map': review['proposed_map'], 'basis': 'EXACT_ENDPOINT_STATIC_CONTEXT_REVIEW',
                                'area': review['id'], 'source_reference': 'inventory/transition-endpoint-reviews.json'})
        if original['mode'] == 'marker' and not original['marker_matches']:
            treatment = 'PRESERVE_ORIGINAL_UNMATCHED_MARKER_NOOP'
        elif src['map'] is None or dst['map'] is None:
            treatment = 'ENDPOINT_BINDING_PENDING'
        elif original['mode'] == 'marker':
            treatment = 'KEEP_NATIVE_SAME_MAP_MARKER' if src['map'] == dst['map'] else 'MAP_AWARE_MARKER_LOOKUP_REQUIRED'
        else:
            treatment = 'CONVERT_TO_NATIVE_INTERMAP_TYPE11' if src['map'] != dst['map'] else 'KEEP_NATIVE_TYPE7_ON_MAP'+str(src['map'])
        flags = record['egg_itype']
        def conditional_refs(binding):
            found = {cid for cid in binding.get('component_ids', []) if cid in components and 'migration_eligibility' in components[cid]}
            for match in binding.get('initial_matches', []):
                found |= conditional_refs(match['binding'])
            return found
        conditional = sorted(conditional_refs(src) | conditional_refs(dst))
        rows.append({'id': original['id'], 'source_record_id': rid, 'source_xyz': original['source_xyz'],
                     'mode': original['mode'], 'destination_xyz': xyz, 'source_binding': src, 'destination_binding': dst,
                     'treatment': treatment, 'conditional_aboveground_components': conditional,
                     'inherited_review_flags': overrides.get(original['id'], {}).get('flags', []),
                     'preserve': {'shape': record['shape'], 'frame': record['frame'],
                                  'criteria': original['criteria'], 'activation_distance': original['activation_distance'],
                                  'probability': record['probability'], 'nocturnal': bool(flags & 128),
                                  'once': bool(flags & 256), 'initial_hatched': bool(flags & 512), 'auto_reset': bool(flags & 32768),
                                  'original_coordinate_or_marker_selector': original['quality'], 'directionality': original['directionality']},
                     'type11_contract': 'Coordinate conversion replaces native egg kind and destination-map low byte; preserve activation fields/high destination bytes/XYZ. Native intermap script-visible quality semantics differ; audit quality-sensitive consumers separately.' if treatment == 'CONVERT_TO_NATIVE_INTERMAP_TYPE11' else None,
                     'native_hatch_dependency': hatch.get(rid),
                     'runtime_status': original['runtime_status'], 'approval': 'PENDING',
                     'scope': 'Proposed endpoint map disposition; exact structural allocation selectors and dynamic dependency closure remain separate gates'})
    counts = {'records': len(rows), 'treatments': dict(Counter(r['treatment'] for r in rows)),
              'source_binding_pending': sum(r['source_binding']['map'] is None for r in rows),
              'coordinate_destination_binding_pending': sum(r['mode'] == 'coordinate' and r['destination_binding']['map'] is None for r in rows)}
    report = {'schema_version': 1, 'status': 'PROPOSED_ALL322_MATRIX; NOT_APPROVED_OR_IMPLEMENTED',
              'input_sha256': {k: hashlib.sha256(v.read_bytes()).hexdigest() for k, v in [('inventory', args.inventory), ('records', args.records), ('root_contacts', args.root_contacts), ('upper_layers', args.upper_layers)]},
              'endpoint_policy_semantic_sha256': hashlib.sha256(json.dumps(endpoint_reviews, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
              'anchor_policy_semantic_sha256': hashlib.sha256(json.dumps(anchor_policy, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
              'scene_policy_semantic_sha256': hashlib.sha256(json.dumps(scene_policy, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
              'approved_retention_policy_semantic_sha256':hashlib.sha256(json.dumps(retention.policy,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
              'component_policy_semantic_sha256': hashlib.sha256(json.dumps(component_policy, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
              'off_envelope_policy_semantic_sha256': hashlib.sha256(json.dumps(off_policy, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
              'crosswalk_policy_semantic_sha256': hashlib.sha256(json.dumps(crosswalk, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
              'counts': counts, 'transitions': rows}
    args.output.write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    if args.replacement_map_output:
        entry = read('inventory/mixed-actor-entry-dependencies.json')
        replacements = []
        for call in entry['selected_schedule_replacements']:
            replacements.append({**call,'duties':[{**d,'proposed_binding':point(d['xyz'])} for d in call['duties']]})
        result = {'schema_version':1,'approval':'PENDING',
                  'scope':'Selected runtime replacement point maps; not final volumes or control-flow/native certification',
                  'entry_census_semantic_sha256':hashlib.sha256(json.dumps(entry,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
                  'transition_matrix_semantic_sha256':hashlib.sha256(json.dumps(report,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
                  'replacements':replacements}
        args.replacement_map_output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    if args.movement_output:
        # Reuse exactly the endpoint resolver, including explicit retention volumes.
        # Exact reviewed endpoint positions can contribute context; broad boxes cannot.
        endpoint_index = defaultdict(list)
        for row in rows:
            for key in ('source', 'destination'):
                xyz = row.get(key+'_xyz')
                if xyz is not None:
                    endpoint_index[tuple(xyz)].append({
                        'transition': row['id'], 'endpoint': key,
                        'binding': row[key+'_binding'],
                        'flags': row['inherited_review_flags'],
                        'conditional_components': row['conditional_aboveground_components']})
        movement_rows = []
        for move in read('inventory/movement-dispositions.json')['sites']:
            xyz = move['destination_xyz']
            if xyz is None:
                continue
            if len(xyz) not in (2, 3):
                raise ValueError('Unsupported literal movement array at '+move['id'])
            effective_xyz = xyz if len(xyz) == 3 else xyz+[0]
            binding = point(effective_xyz)
            evidence = endpoint_index.get(tuple(effective_xyz), [])
            maps = {e['binding']['map'] for e in evidence}
            if len(maps) == 1 and None not in maps:
                binding = {'map': next(iter(maps)),
                           'basis': 'EXACT_REVIEWED_TRANSITION_ENDPOINT_CONSENSUS',
                           'component_ids': sorted({c for e in evidence for c in e['binding'].get('component_ids', [])})}
            elif len(maps) > 1:
                binding = {'map': None, 'basis': 'CONFLICTING_EXACT_ENDPOINT_CONTEXT',
                           'component_ids': binding.get('component_ids', [])}
            conditional = sorted({c for c in binding.get('component_ids', [])
                                  if c in components and 'migration_eligibility' in components[c]} |
                                 {c for e in evidence for c in e['conditional_components']})
            movement_rows.append({'id': move['id'], 'target': move['target'],
                                  'destination_xyz': xyz, 'proposed_binding': binding,
                                  'effective_destination_xyz': effective_xyz,
                                  'exact_endpoint_evidence': evidence,
                                  'conditional_aboveground_components': conditional,
                                  'approval': 'PENDING',
                                  'status': 'PROPOSED_LITERAL_BINDING' if binding['map'] is not None else 'STRUCTURAL_OR_CALLER_REVIEW_REQUIRED'})
        movement_report = {'schema_version': 1,
                           'scope': 'All literal movement destinations; proposed spatial evidence only, not branch/caller/quest or final 3D closure',
                           'transition_matrix_semantic_sha256': hashlib.sha256(json.dumps(report, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
                           'counts': {'literal_sites': len(movement_rows),
                                      'proposed_maps': dict(Counter(str(r['proposed_binding']['map']) for r in movement_rows)),
                                      'conditional_sites': sum(bool(r['conditional_aboveground_components']) for r in movement_rows)},
                           'sites': movement_rows}
        args.movement_output.write_text(json.dumps(movement_report, indent=2)+'\n', encoding='utf-8')
        print(json.dumps(movement_report['counts']))
    if args.computed_output:
        policy = read('inventory/computed-authored-destination-domains.json')
        bound_domains = []
        for domain in policy['domains']:
            bound = []
            for destination in domain['destinations']:
                binding = point(destination['xyz'])
                exact_reviews = [{'transition': r['id'], 'endpoint': endpoint,
                                  'map': r[endpoint+'_binding']['map'],
                                  'flags': r['inherited_review_flags']}
                                 for r in rows for endpoint in ('source','destination')
                                 if r.get(endpoint+'_xyz') == destination['xyz']]
                bound.append({**destination, 'proposed_binding': binding,
                              'exact_endpoint_reviews': exact_reviews,
                              'conditional_aboveground_components': [c for c in binding.get('component_ids', [])
                                  if c in components and 'migration_eligibility' in components[c]]})
            bound_domains.append({**domain, 'destinations': bound, 'approval': 'PENDING'})
        computed_report = {'schema_version': 1,
                           'scope': 'Proposed bindings of reviewed authored computed subdomains; coverage limits apply per domain',
                           'transition_matrix_semantic_sha256': hashlib.sha256(json.dumps(report, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
                           'domain_policy_semantic_sha256': hashlib.sha256(json.dumps(policy, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
                           'counts': {'domains': len(bound_domains), 'points': sum(len(d['destinations']) for d in bound_domains),
                                      'proposed_maps': dict(Counter(str(p['proposed_binding']['map']) for d in bound_domains for p in d['destinations']))},
                           'domains': bound_domains}
        args.computed_output.write_text(json.dumps(computed_report, indent=2)+'\n', encoding='utf-8')
        print(json.dumps(computed_report['counts']))
    if args.npc_table_output:
        table = read('inventory/npc-placement-table.json')
        consumer_domains = read('inventory/npc-placement-consumer-domains.json')
        destinations = []
        for destination in table['destinations']:
            binding = point(destination['xyz'])
            destinations.append({**destination, 'proposed_binding': binding,
                                 'conditional_aboveground_components': [c for c in binding.get('component_ids', [])
                                     if c in components and 'migration_eligibility' in components[c]],
                                 'approval': 'PENDING'})
        result = {'schema_version': 1,
                  'scope': 'Authored84E table map proposals shared by four movement consumers; not new NPC initial/schedule state',
                  'table_semantic_sha256': hashlib.sha256(json.dumps(table, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
                  'consumer_domains_semantic_sha256': hashlib.sha256(json.dumps(consumer_domains, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
                  'transition_matrix_semantic_sha256': hashlib.sha256(json.dumps(report, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
                  'consumers': table['consumers'], 'unsupported_npc_return': table['unsupported_npc_return'],
                  'consumer_domains': consumer_domains['consumer_domains'],
                  'counts': {'destinations': len(destinations),
                             'proposed_maps': dict(Counter(str(d['proposed_binding']['map']) for d in destinations))},
                  'destinations': destinations}
        args.npc_table_output.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
        print(json.dumps(result['counts']))
    if args.actor_map_output:
        actors = {n['id']: n for n in original_inventory['npcs']}
        actor_rows = [{'npc': n['id'], 'unused': n['unused'],
                       'proposed_binding': point([n[k] for k in ('x', 'y', 'z')])}
                      for n in actors.values()]
        schedule_rows = []
        for index, row in enumerate(original_inventory['schedules']):
            schedule_rows.append({'original_row_index': index, 'npc': row['id'],
                                  'unused_actor': actors[row['id']]['unused'],
                                  'proposed_binding': point([row['x'], row['y'], 0])})
        for row in actor_rows+schedule_rows:
            row['conditional_aboveground_components'] = [c for c in row['proposed_binding'].get('component_ids', [])
                if c in components and 'migration_eligibility' in components[c]]
        domains = []
        for actor in actor_rows:
            duties = [r for r in schedule_rows if r['npc'] == actor['npc']]
            maps = {r['proposed_binding']['map'] for r in duties}
            if len(maps-{None}) > 1 or any(m is not None and actor['proposed_binding']['map'] is not None
                                         and m != actor['proposed_binding']['map'] for m in maps):
                domains.append({'npc': actor['npc'], 'unused_actor': actor['unused'],
                                'initial_map': actor['proposed_binding']['map'],
                                'schedule_map_domain': sorted(m for m in maps if m is not None),
                                'unresolved_schedule_rows': sum(r['proposed_binding']['map'] is None for r in duties),
                                'status': 'AUTHORED_MAP_DOMAIN_CANDIDATE; ACTIVITY_PARTY_FLAGS_AND_SCRIPT_OVERRIDES_REQUIRE_REVIEW'})
        result = {'schema_version': 1, 'approval': 'PENDING',
                  'scope': 'Map-only dependency assignments; original full NPC/schedule coordinates, duties and resources are not redistributed',
                  'limits': ['An authored schedule destination is not proof the duty executes or actor travels there',
                             'Unused actors remain unused; no record activates them',
                             'Party, waiting, dead and story/script overrides require separate native semantics',
                             'Point bindings are proposed evidence, not final actor-footprint or 3D structural closure'],
                  'inventory_sha256': hashlib.sha256(args.inventory.read_bytes()).hexdigest(),
                  'transition_matrix_semantic_sha256': hashlib.sha256(json.dumps(report, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
                  'counts': {'actors': len(actor_rows), 'active_actors': sum(not r['unused'] for r in actor_rows),
                             'initial_maps': dict(Counter(str(r['proposed_binding']['map']) for r in actor_rows)),
                             'active_initial_maps': dict(Counter(str(r['proposed_binding']['map']) for r in actor_rows if not r['unused'])),
                             'schedule_rows': len(schedule_rows), 'active_schedule_rows': sum(not r['unused_actor'] for r in schedule_rows),
                             'schedule_maps': dict(Counter(str(r['proposed_binding']['map']) for r in schedule_rows)),
                             'active_schedule_maps': dict(Counter(str(r['proposed_binding']['map']) for r in schedule_rows if not r['unused_actor'])),
                             'mixed_initial_schedule_domains': len(domains)},
                  'actors': actor_rows, 'schedules': schedule_rows, 'mixed_map_domain_candidates': domains}
        args.actor_map_output.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
        print(json.dumps(result['counts']))
    print(json.dumps(counts))
    print(json.dumps([{'id': r['id'], 'source_xyz': r['source_xyz'], 'destination_xyz': r['destination_xyz'], 'source': r['source_binding'], 'destination': r['destination_binding']} for r in rows if r['treatment'] == 'ENDPOINT_BINDING_PENDING']))


if __name__ == '__main__':
    main()
