"""Reconcile every movement site with its reviewed correction domain.

This builds research ledgers only. It emits no game/usecode/map resources and
does not establish final destination-map ownership or M1 acceptance.
"""
from collections import Counter
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads((ROOT/path).read_text(encoding='utf-8'))


def build():
    sites = read('inventory/movement-sites.json')['sites']
    origins = {r['id']: r for r in read('inventory/computed-origin-analysis.json')['sites']}
    overrides = read('inventory/computed-origin-overrides.json')['overrides']
    rules = {r['id'] for r in read('inventory/movement-correction-rules.json')['rules']}
    specific = {r['id'] for r in read('inventory/computed-player-travel.json')['sites']}
    rows = []
    for site in sites:
        sid = site['id']
        literal = site['direct_literal_destination']
        row = {'id': sid, 'target': site['target'],
               'destination_kind': 'DIRECT_LITERAL' if literal is not None else 'COMPUTED',
               'destination_xyz': literal, 'rule': 'AUTHORED_COORDINATES',
               'basis': 'Original immediate authored XYZ destination; branch guards and identity remain unchanged.',
               'status': 'CORRECTION_DOMAIN_SPECIFIED; FINAL_SPATIAL_SELECTOR_ASSIGNMENT_PENDING',
               'implementation': 'WP5 restoration usecode/data transformation; no game implementation in this ledger',
               'validation': 'Rule-specific checks in inventory/movement-correction-rules.json',
               'specific_player_review': sid in specific}
        if literal is None:
            origin = origins[sid]
            row['analysis_diagnostics'] = origin['analysis_diagnostics']
            if sid in overrides:
                row.update(overrides[sid])
                row['evidence_method'] = 'MANUAL_ORIGINAL_SOURCE_REVIEW'
            else:
                if origin['analysis_diagnostics']:
                    raise ValueError('Unreviewed diagnostic at ' + sid)
                if origin['position_capture_sites']:
                    row['rule'] = 'LIVE_POSITION'
                    row['capture_sites'] = origin['position_capture_sites']
                    row['basis'] = 'Destination provenance includes the indexed live-position capture; preserve its map through existing arithmetic.'
                elif any(a.startswith(('OPAQUE_', 'ARGUMENT:', 'UNKNOWN')) for a in origin['destination_origin_atoms']):
                    raise ValueError('Unreviewed helper/argument domain at ' + sid)
                else:
                    row['basis'] = 'Destination is an authored constant/array/formula domain, possibly branch-selected or randomized; it is not a captured live world position.'
                row['evidence_method'] = 'CONSERVATIVE_PROVENANCE_WITHOUT_DIAGNOSTIC'
        if row['rule'] not in rules:
            raise ValueError('Unknown correction rule')
        if row.get('rule') == 'LIVE_POSITION' and len(row.get('capture_sites', [])) > 1 and sid != '526:4F0':
            raise ValueError('Multiple destination anchors require explicit review: ' + sid)
        if row['rule']=='LIVE_POSITION' or sid=='124:277':
            row['map_strategy']='CAPTURED_DESTINATION_BASE_MAP; NO_GEOGRAPHIC_LOOKUP'
            row['status']='MAP_RULE_RESOLVED; IMPLEMENTATION_AND_VALIDATION_PENDING'
        elif row.get('proposed_destination_map') is not None:
            row['map_strategy']='FIXED_PROPOSED_MAP_FROM_ACTUAL_GEOGRAPHIC_SITE_POLICY'
            row['status']='PROPOSED_MAP_BINDING_SPECIFIED; IMPLEMENTATION_AND_VALIDATION_PENDING'
        else:
            row['map_strategy']='AUTHORED_REGION_OR_CALLER_MAP_BINDING_REQUIRED'
        rows.append(row)
    if set(origins) != {r['id'] for r in rows if r['destination_kind'] == 'COMPUTED'}:
        raise ValueError('Computed coverage mismatch')
    if set(overrides) - {r['id'] for r in rows}:
        raise ValueError('Unused source-review override')
    return {'schema_version': 1,
            'scope': 'All263 movement sites have actionable provenance/correction rules. This is not final map allocation, branch feasibility, completed implementation or converted-world certification.',
            'source_sha256': read('inventory/computed-origin-analysis.json')['source_sha256'],
            'map_policy': 'Use live destination-base map for captured positions, authored region/lift selectors for authored locations, explicit caller map for spatial arguments; elevation alone is not migration eligibility.',
            'counts': {'sites': len(rows), 'literal': sum(r['destination_kind']=='DIRECT_LITERAL' for r in rows),
                       'computed': sum(r['destination_kind']=='COMPUTED' for r in rows),
                       'computed_rules': dict(Counter(r['rule'] for r in rows if r['destination_kind']=='COMPUTED')),
                       'manual_computed_overrides': len(overrides),
                       'runtime_map_rules_without_geographic_lookup': sum(r['map_strategy'].startswith('CAPTURED_') for r in rows),
                       'fixed_proposed_map_bindings': sum(r['map_strategy'].startswith('FIXED_') for r in rows),
                       'region_or_caller_map_bindings_pending': sum(r['map_strategy'].startswith('AUTHORED_') for r in rows)},
            'sites': rows}


if __name__ == '__main__':
    report = build()
    (ROOT/'inventory/movement-dispositions.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(report['counts']))
