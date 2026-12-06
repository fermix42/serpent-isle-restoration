"""Reconcile proposed root ownership rules without generating game resources.

Only aggregate counts and selection fingerprints are published. Unselected roots
retain original Map0 provisionally; this is not proof of final scene completeness.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--records',type=Path,required=True)
    p.add_argument('--contacts',type=Path,required=True)
    p.add_argument('--upper',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    a = p.parse_args()
    repo = Path(__file__).resolve().parents[1]
    read = lambda name:json.loads((repo/name).read_text())
    records = json.loads(a.records.read_text())['records']
    contacts = {r['root_id']:r for r in json.loads(a.contacts.read_text())['roots']}
    upper = {r['root_id']:r for r in json.loads(a.upper.read_text())['roots']}
    rules = read('inventory/root-layer-rules-proposal.json')
    scenes = read('inventory/detached-scene-selectors-proposal.json')
    groups = {rid:g for g in rules['upper_exception_groups'] for rid in g['root_ids']}
    plan = [];counts = Counter();gates = Counter();scene_counts = Counter();conflicts = []
    for r in records:
        if r['parent_id'] is not None:
            continue
        rid = r['id'];c = contacts[rid];maps = c['candidate_maps'];x,y,z = r['world_xyz']
        selected = [s for s in scenes['scenes'] if s['anchor_xy_inclusive'][0]<=x<=s['anchor_xy_inclusive'][2] and s['anchor_xy_inclusive'][1]<=y<=s['anchor_xy_inclusive'][3]]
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
        elif rid=='TERRAIN:2B983E':
            owner = 0;tag = 'EXACT_SHARED_TERRAIN_CONTEXT'
            flags.append('CONTEXT_COPY_POLICY_PENDING')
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
            owner = 0;tag = 'UNSELECTED_ORIGINAL_MAP0_RETENTION'
        if c['conditional_component_ids']:
            flags.append('ABOVEGROUND_ELIGIBILITY_PENDING')
        for flag in flags:
            gates[flag] += 1
        counts[tag] += 1
        plan.append({'root_id':rid,'map':owner,'rule':tag,'gates':sorted(flags)})
    owners = {r['root_id']:r['map'] for r in plan}
    descendants = Counter(str(owners[r['root_id']]) for r in records if r['parent_id'] is not None)
    result = {'schema_version':1,'scope':'Proposed whole-root ownership reconciliation; not final geometry, context policy or conversion acceptance',
              'input_sha256':{k:hashlib.sha256(path.read_bytes()).hexdigest() for k,path in [('records',a.records),('contacts',a.contacts),('upper',a.upper)]},
              'rule_policy_semantic_sha256':digest(rules),'scene_policy_semantic_sha256':digest(scenes),
              'root_count':len(plan),'root_maps':dict(Counter(str(r['map']) for r in plan)),
              'descendant_maps':dict(descendants),'rule_counts':dict(counts),'gate_counts':dict(gates),
              'exact_scene_root_counts':dict(scene_counts),'scene_exception_conflicts':conflicts,
              'unresolved_root_ids':[r['root_id'] for r in plan if r['map'] is None],
              'plan_semantic_sha256':digest(plan)}
    a.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
