"""Make existing residual/context recommendations explicit for all1391 candidates.

This does not choose new cuts or approve3D ownership. Review envelopes identify
context only; exact floor selectors use the reproduced component seed recipe.
"""
from collections import Counter
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def build():
    candidates = json.loads((ROOT/'inventory/architectural-candidates.json').read_text())['candidates']
    residual = json.loads((ROOT/'inventory/residual-ownership-proposal.json').read_text())
    overrides = {r['id']: r for r in residual['components']}
    rules = residual['context_map_rules']
    retention=json.loads((ROOT/'inventory/approved-monitor-retention.json').read_text())
    approved=set(retention['component_ids'])
    rows = []
    for candidate in candidates:
        cid, units = candidate['id'], candidate['review_units']
        if cid in overrides:
            source = overrides[cid]
            owner, basis = source['proposed_map'], 'RESIDUAL_RECOMMENDATION:'+source['group']
        else:
            if not units:
                raise ValueError('Unassigned candidate missing residual recommendation')
            owner = rules['default_for_review_associated_candidates']
            basis = 'REVIEW_CONTEXT_RECOMMENDATION; NOT_ENVELOPE_CUT'
            for rule in rules['overrides']:
                if units != [rule['only_review_unit']]:
                    continue
                if 'bounds_wholly_inside' in rule:
                    x0, y0, x1, y1 = candidate['bounds']
                    a, b, c, d = rule['bounds_wholly_inside']
                    if not(a <= x0 <= x1 <= c and b <= y0 <= y1 <= d):
                        continue
                if 'maximum_x_exclusive' in rule and candidate['bounds'][2] >= rule['maximum_x_exclusive']:
                    continue
                owner, basis = rule['proposed_map'], 'EXISTING_SURFACE_CONTEXT_EXCEPTION'
        row = {'id': cid, 'proposed_map': owner, 'basis': basis,
               'review_units': units, 'floor_selector': 'REPRODUCED_COMPONENT_SEED',
               'lift_status': 'FINAL_3D_VOLUME_NOT_SPECIFIED', 'approval': 'PENDING'}
        if cid in overrides and 'migration_eligibility' in overrides[cid]:
            row['migration_eligibility'] = overrides[cid]['migration_eligibility']
            row['alternative_if_ineligible'] = 0
        if cid in approved:
            row.update(proposed_map=0,basis='OWNER_APPROVED_IN_PLACE_UNDERGROUND_RETENTION',approval='OWNER_APPROVED_O1_OPTION_A',lift_status='COMPLETE_NATIVE_ALLOCATION_RETAINED; ALL_LIFTS',prior_map_proposal=1)
        rows.append(row)
    return {'schema_version': 1,
            'status': 'EXPLICIT_COMPONENT_SCOPE_RECOMMENDATIONS; NOT_APPROVED_3D_CUTS',
            'model_sha256': residual['model_sha256'],
            'floor_recipe': 'inventory-v2-xy-recovered-v1',
            'counts': {'candidates': len(rows), 'maps': {str(k): v for k, v in Counter(r['proposed_map'] for r in rows).items()},
                       'conditional_aboveground': sum('migration_eligibility' in r for r in rows),
                       'approved': sum(r['approval']=='OWNER_APPROVED_O1_OPTION_A' for r in rows)},
            'approved_monitor_retention':'inventory/approved-monitor-retention.json',
            'geographic_migration_policy':'inventory/geographic-separation-principle.json',
            'components': rows}


def main():
    result = build()
    rows = result.pop('components')
    content = json.dumps(result, indent=2)[:-2]+',\n  "components": [\n'
    content += ',\n'.join('    '+json.dumps(r) for r in rows)
    (ROOT/'inventory/component-ownership-proposal.json').write_text(content+'\n  ]\n}\n', encoding='utf-8')
    print(json.dumps(result['counts']))


if __name__ == '__main__':
    main()
