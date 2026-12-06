"""Join approximate owner intent to retained research, without producing game cuts.

This supplement requires the owner's explicit unpainted-retention clarification.
The original export remains immutable and continues to say unclassified; the
clarification is separately recorded rather than silently rewriting that file.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
from reconcile_geographic_intent import validate_intent

ROOT = Path(__file__).resolve().parents[1]


def disposition(counts, evidence, approved=False):
    """Paint supplies focus; existing surface/approval evidence takes priority."""
    if approved:
        return 'RETAIN_APPROVED_O1'
    if counts.get('investigate'):
        return 'INVESTIGATE_OWNER_REQUEST'
    if not counts.get('migration'):
        return 'RETAIN_OWNER_UNPAINTED'
    if evidence.get('geographic_status') == 'RETAIN_EXISTING_MAP0':
        return 'PROTECT_EXISTING_SURFACE_CONTEXT_REVIEW_PAINT_OVERLAP'
    if counts.get('unclassified') or counts.get('retain'):
        return 'REVIEW_WHOLE_COMPONENT_AT_OWNER_FOCUS_EDGE'
    if evidence.get('migration_justification_present'):
        return 'RELOCATION_CANDIDATE_SUPPORTED_BY_EXISTING_EVIDENCE'
    return 'REVIEW_SELECTED_GEOGRAPHIC_DOMAIN'


def build(selection, manifest, original, preview, contacts):
    regions, cells = validate_intent(selection, manifest['datasetId'])
    if preview['datasetId'] != manifest['datasetId']:
        raise ValueError('Preview dataset mismatch')
    root_ids = [r['root_id'] for r in contacts['roots']]
    if len(root_ids) != len(set(root_ids)):
        raise ValueError('Duplicate root contacts')
    read = lambda n: json.loads((ROOT/'inventory'/n).read_text(encoding='utf-8'))
    eligibility = {r['id']: r for r in read('geographic-migration-eligibility.json')['rows']}
    candidates = {r['id']: r for r in read('architectural-candidates.json')['candidates']}
    approved = set(read('approved-monitor-retention.json')['component_ids'])
    sampled = {r['component']: r for r in preview['components']}
    rows = []
    for chamber in original['chambers']:
        cid = chamber['id']
        if cid not in candidates and cid not in approved:
            continue
        counts = sampled.get(cid, {}).get('tile_counts', {'unclassified': sum(hi-lo+1 for y,lo,hi in chamber['floor_spans'])})
        evidence = eligibility.get(cid, {})
        rows.append({'id': cid, 'review_units': candidates.get(cid, {}).get('review_units', []),
                     'intent_floor_tile_counts': counts,
                     'treatment': disposition(counts, evidence, cid in approved),
                     'existing_evidence': evidence.get('evidence', []),
                     'previous_numeric_map': evidence.get('numeric_design_map'),
                     'final_migration_selector': None, 'conversion_authorized': False})
    byid = {r['id']: r for r in rows}
    if set(byid) != set(candidates) | approved:
        raise ValueError('Incomplete indexed component coverage')
    touched_roots = {r['root_id']: r for r in preview['world_roots']}
    root_counts = Counter(); root_review = []
    for root in contacts['roots']:
        rid = root['root_id']; ids = root['component_ids']
        treatments = {byid[c]['treatment'] for c in ids if c in byid}
        if root.get('owner_approved_retention'):
            treatment = 'RETAIN_APPROVED_O1'
        elif any(t.startswith(('RETAIN_', 'PROTECT_')) for t in treatments):
            treatment = 'PROTECT_WHOLE_ROOT_AND_CONTENTS_REVIEW_SHARED_CONTEXT' if len(treatments)>1 else 'RETAIN_WHOLE_ROOT_CONTEXT'
        elif treatments and treatments == {'RELOCATION_CANDIDATE_SUPPORTED_BY_EXISTING_EVIDENCE'}:
            treatment = 'RELOCATION_ASSOCIATION_REQUIRES_TERRAIN_ROOF_SCRIPT_RECONCILIATION'
        elif rid in touched_roots or treatments:
            treatment = 'REVIEW_WHOLE_ROOT_NO_COORDINATE_CUT'
        else:
            treatment = 'RETAIN_UNPAINTED_OR_UNASSOCIATED_NO_MIGRATION_INFERRED'
        root_counts[treatment] += 1
        if rid in touched_roots or treatments:
            root_review.append({'root_id': rid, 'component_ids': ids, 'treatment': treatment,
                                'descendants_follow_root': touched_roots.get(rid, {}).get('contained_descendants_follow_root'),
                                'final_map': None})
    groups = defaultdict(list)
    for row in rows:
        if row['intent_floor_tile_counts'].get('migration'):
            groups[tuple(row['review_units'])].append(row)
    units = {r['id']: r for r in read('regions.json')['regions']}
    domains = []
    for key, group in sorted(groups.items()):
        dependencies = {d['function'] for u in key for d in units[u].get('script_dependencies', [])}
        domains.append({'review_units': list(key), 'titles': [units[u]['title'] for u in key],
                        'components': [r['id'] for r in group],
                        'treatment_counts': dict(Counter(r['treatment'] for r in group)),
                        'existing_usecode_dependency_functions': sorted(dependencies),
                        'script_action': 'Rebind only after whole-region ownership is resolved; dependency listing is not a required rewrite'})
    public = {'schema_version': 1, 'scope': 'Owner-directed reconciliation; proposed treatments, not final selectors or M1 acceptance',
              'owner_selection_sha256': hashlib.sha256(json.dumps(selection,sort_keys=True).encode()).hexdigest(),
              'datasetId': manifest['datasetId'],
              'owner_clarifications': ['Paint is approximate investigation/relocation focus; protect authentic mainland on Map0',
                                       'Unpainted geography must NOT be relocated; retain on Map0',
                                       'Amber selection is the one ocean structure of unknown purpose'],
              'original_export_default': selection['defaultCategory'],
              'effective_unpainted_direction': 'RETAIN_MAP0_BY_EXPLICIT_OWNER_CLARIFICATION',
              'painted_base_cells': dict(Counter(regions[r]['category'] for r in cells.values())),
              'component_counts': dict(Counter(r['treatment'] for r in rows)),
              'indexed_candidates': len(candidates), 'approved_additional_fragments': len(approved-set(candidates)),
              'root_treatment_counts': dict(root_counts),
              'point_and_transition_review_counts': {k:len(preview[k]) for k in ('initial_actors','schedule_points','transition_endpoints')},
              'domains': domains, 'components': rows,
              'ocean_structure': {'intent_bounds_xy_inclusive': [1984,2432,2175,2559],
                                  'status': 'INVESTIGATE; RETAIN_NATIVE_UNTIL_PURPOSE_RESOLVED',
                                  'evidence': 'Original records: 323 roots by anchor in intent extent, 322 terrain instances and one movable ring at2086,2518,0; no placed shape275 teleport egg in this extent',
                                  'caution': 'Intent extent is not an object/terrain preservation mask; purpose and scripted/dynamic access remain unverified'},
              'constraints': ['No selected rectangle becomes a migration mask',
                              'Unpainted portion of a crossing component remains protected pending whole-region resolution',
                              'Associated walls, roof, terrain, objects and NPCs must resolve together; never copy all roots in a painted cell',
                              'No ocean fill or speculative coastline; no new artificial seams inferred',
                              'Native Type11 compatibility remains accepted; count83 is historical until final revised owners exist'],
              'conversion_authorized': False, 'M1_accepted': False}
    return public, root_review


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for flag in ('selection','manifest','inventory','preview','contacts','output','private-output'):
        p.add_argument('--'+flag, type=Path, required=True)
    p.add_argument('--owner-confirmed-unpainted-retention', action='store_true', required=True)
    a=p.parse_args();load=lambda f:json.loads(f.read_text(encoding='utf-8-sig'))
    if a.private_output.resolve().is_relative_to(ROOT):raise ValueError('Root-level fixtures must remain private')
    for target in (a.output,a.private_output):
        if target.exists():raise ValueError('Use fresh evidence paths')
    selection, preview = load(a.selection), load(a.preview)
    if preview['owner_selection_sha256'] != hashlib.sha256(a.selection.read_bytes()).hexdigest():
        raise ValueError('Preview does not belong to this exact owner export')
    public, private=build(selection,load(a.manifest),load(a.inventory),preview,load(a.contacts))
    public['owner_selection_file_sha256']=hashlib.sha256(a.selection.read_bytes()).hexdigest()
    for path,data in ((a.output,public),(a.private_output,private)):
        path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'components':public['component_counts'],'roots':public['root_treatment_counts']}))


if __name__=='__main__':main()
