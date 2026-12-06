"""Batch audit component ownership against world-root contacts and lift layers.

No conversion. Raw root selections stay private. Contacts and tiny-fragment
inheritance are proposed XY ownership evidence, not native3D reachability.
"""
import argparse
from array import array
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path

from audit_sector_closure import contacts
from geographic_retention import Retention
from reproduce_floor_model import MOUNTAINS, N, fixed_anchor_xy


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--records', type=Path, required=True)
    parser.add_argument('--inventory', type=Path, required=True)
    parser.add_argument('--ownership', type=Path, required=True)
    parser.add_argument('--static', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--private-output', type=Path, required=True)
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    private = args.private_output.resolve()
    if private.is_relative_to(repo) and not private.is_relative_to(repo/'local'):
        raise ValueError('Complete root contact fixtures must remain private/local')
    records = json.loads(args.records.read_text())['records']
    original_inventory = json.loads(args.inventory.read_text())
    chambers = original_inventory['chambers']
    ownership = json.loads(args.ownership.read_text())
    root_rules = json.loads((repo/'inventory/root-layer-rules-proposal.json').read_text())
    barge_owners = {r['root_id']: r['proposed_map'] for r in root_rules['barge_assembly_owner_proposals']}
    retention = Retention(repo, original_inventory, records, (args.static/'tfa.dat').read_bytes())
    by_id = {r['id']: r for r in ownership['components']}
    fixed = {i: by_id[c['id']]['proposed_map'] for i, c in enumerate(chambers, 1) if c['id'] in by_id}
    fixed.update({i:0 for i,c in enumerate(chambers,1) if c['id'] in retention.components})
    conditional = {i for i, c in enumerate(chambers, 1) if c['id'] in by_id and 'migration_eligibility' in by_id[c['id']]}
    labels = array('H', [0])*(N*N)
    for i, chamber in enumerate(chambers, 1):
        for y, x0, x1 in chamber['floor_spans']:
            labels[y*N+x0:y*N+x1+1] = array('H', [i])*(x1-x0+1)
    parent = list(range(len(chambers)+1))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[b] = a

    roots = [r for r in records if r['parent_id'] is None]
    root_contacts = []
    for record in roots:
        touched = contacts(record, labels)
        root_contacts.append(touched)
        if record['world_xyz'][2] < 5 and 'barge_dimensions_xy' not in record and 'barge_attachment_id' not in record:
            tiny = sorted(touched-fixed.keys())
            for other in tiny[1:]:
                union(tiny[0], other)
    group_seeds, group_conditional = defaultdict(set), defaultdict(set)
    for record, touched in zip(roots, root_contacts):
        if record['world_xyz'][2] >= 5 or 'barge_dimensions_xy' in record or 'barge_attachment_id' in record:
            continue
        tiny = touched-fixed.keys()
        for small in tiny:
            group = find(small)
            group_seeds[group] |= {fixed[n] for n in touched & fixed.keys()}
            group_conditional[group] |= touched & conditional
    tiny_groups = defaultdict(list)
    for i in range(1, len(chambers)+1):
        if i not in fixed:
            tiny_groups[find(i)].append(i)
    domains = {i: {owner} for i, owner in fixed.items()}
    conditional_influence = {i: {i} for i in conditional}
    group_counts, tiny_cell_counts = Counter(), Counter()
    contested_groups = []
    for group, members in tiny_groups.items():
        domain = group_seeds[group]
        tag = 'MAP'+str(next(iter(domain))) if len(domain) == 1 else 'CONFLICT' if domain else 'NO_LARGE_COMPONENT_SEED'
        group_counts[tag] += len(members)
        tiny_cell_counts[tag] += sum(chambers[n-1]['floor_tiles'] for n in members)
        for n in members:
            domains[n] = domain
            if group_conditional[group]:
                conditional_influence[n] = group_conditional[group]
        if len(domain) > 1:
            contested_groups.append({'component_ids': [chambers[n-1]['id'] for n in members],
                                     'candidate_maps': sorted(domain)})
    counts, kinds, high_shapes = Counter(), defaultdict(Counter), Counter()
    mixed, crossing, elevated_eggs, private_roots = [], [], [], []
    per_component = defaultdict(Counter)
    for record, touched in zip(roots, root_contacts):
        domain = set().union(*(domains[n] for n in touched)) if touched else set()
        contact_domain = set(domain)
        assembly = record.get('barge_attachment_id', record['id'] if 'barge_dimensions_xy' in record else None)
        if assembly:
            if assembly not in barge_owners:
                raise ValueError('Barge assembly needs explicit owner: '+assembly)
            domain = {barge_owners[assembly]}
            counts['BARGE_ASSEMBLY_WORLD_ROOTS'] += 1
        if record['id'] in retention.roots:
            if assembly and domain!={0}:raise ValueError('Approved retention conflicts with barge owner')
            domain={0}
        influences = set().union(*(conditional_influence.get(n, set()) for n in touched)) if touched else set()
        low = record['world_xyz'][2] < 5
        base = 'MAP'+str(next(iter(domain))) if len(domain) == 1 else 'MIXED_MAPS' if domain else 'NO_CLASSIFIED_FLOOR_CONTACT'
        tag = ('LOW_' if low else 'HIGH_')+base
        counts[tag] += 1
        kinds[tag][record['kind']] += 1
        if influences:
            counts['CONDITIONAL_ABOVEGROUND_INFLUENCE'] += 1
        ids = [chambers[n-1]['id'] for n in sorted(touched)]
        if low and len(domain) > 1:
            mixed.append({'root_id': record['id'], 'component_ids': ids,
                          'conditional_aboveground_influence': bool(influences)})
        if low and 1 in domain and record['world_xyz'][2]+record['height'] > 5:
            crossing.append({'root_id': record['id'], 'base_lift': record['world_xyz'][2],
                             'height': record['height'], 'component_ids': ids})
        if not low and 1 in domain:
            roof = record['shape_class'] == 14 and record['shape'] in MOUNTAINS
            counts['HIGH_MAP1_MOUNTAIN_CONTEXT' if roof else 'HIGH_MAP1_NON_MOUNTAIN'] += 1
            if not roof:
                high_shapes[(record['shape'], record['name'])] += 1
            if record.get('egg_type') == 7:
                elevated_eggs.append({'root_id': record['id'], 'source_xyz': record['world_xyz'], 'component_ids': ids})
        for n in touched & fixed.keys():
            per_component[chambers[n-1]['id']][tag] += 1
        private_roots.append({'root_id': record['id'], 'component_ids': ids,
                              'candidate_maps': sorted(domain), 'layer_class': tag,
                              'contact_maps_before_assembly_override': sorted(contact_domain) if assembly else None,
                              'barge_assembly': assembly, 'owner_approved_retention': record['id'] in retention.roots,
                              'conditional_component_ids': [chambers[n-1]['id'] for n in sorted(influences)]})
    unseeded_anchors = []
    anchors = fixed_anchor_xy(original_inventory, repo)
    for kind, aid, x, y in anchors:
        if 0 <= x < N and 0 <= y < N:
            label = labels[y*N+x]
            if label and not domains[label]:
                unseeded_anchors.append({'kind': kind, 'id': aid, 'component': chambers[label-1]['id']})
    public = {'approved_retention_policy':retention.policy, 'scope': 'Global proposed XY/root/lift audit, not complete3D volumes or native traversal certification',
              'ownership_semantic_sha256': hashlib.sha256(json.dumps(ownership, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
              'root_rules_semantic_sha256': hashlib.sha256(json.dumps(root_rules, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
              'input_sha256': {k: hashlib.sha256(p.read_bytes()).hexdigest() for k, p in [('records', args.records), ('inventory', args.inventory), ('ownership', args.ownership)]},
              'large_component_counts': ownership['counts'],
              'tiny_component_counts': dict(group_counts), 'tiny_floor_cell_counts': dict(tiny_cell_counts),
              'tiny_policy': 'Inherit only through shared low-root XY contact graph. No seed is unresolved, not automatically Map0/Map1. Mixed seeds are explicit conflicts.',
              'fixed_anchor_checks': len(anchors), 'unseeded_tiny_fixed_anchors': unseeded_anchors,
              'root_counts': dict(counts), 'root_kind_counts': {k: dict(v) for k, v in kinds.items()},
              'low_mixed_map_contacts': mixed, 'low_roots_crossing_lift5': crossing,
              'elevated_type7_sources_with_map1_contact': elevated_eggs,
              'high_map1_non_mountain_shapes': [{'shape': s, 'name': name, 'count': count} for (s, name), count in high_shapes.most_common()],
              'contested_tiny_groups': contested_groups,
              'per_large_component_counts': dict(sorted(per_component.items()))}
    private.write_text(json.dumps({'scope': 'PRIVATE_ROOT_CONTACT_FIXTURE', 'roots': private_roots,
                                   'tiny_components': [{'id': chambers[n-1]['id'], 'candidate_maps': sorted(domains[n])} for n in range(1, len(chambers)+1) if n not in fixed]}, separators=(',', ':'))+'\n', encoding='utf-8')
    args.output.write_text(json.dumps(public, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({'tiny_components': dict(group_counts), 'roots': dict(counts),
                      'low_mixed': len(mixed), 'low_crossing_lift5': len(crossing),
                      'elevated_type7': len(elevated_eggs)}))


if __name__ == '__main__':
    main()
