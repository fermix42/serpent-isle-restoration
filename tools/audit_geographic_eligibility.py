"""Apply the permanent geographic-purpose gate to the existing partition index.

Does not invent coastlines, expand room research or certify practical conversion.
Pending numeric Map1 rows are counterfactual inputs, not relocation instructions.
"""
from collections import Counter
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(v):
    return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def build():
    read=lambda n:json.loads((ROOT/'inventory'/n).read_text(encoding='utf-8'))
    component=read('component-ownership-proposal.json')
    residual=read('residual-ownership-proposal.json')
    approved=read('approved-monitor-retention.json')
    scenes=read('detached-scene-selectors-proposal.json')
    candidates={r['id']:r for r in read('architectural-candidates.json')['candidates']}
    rr={r['id']:r for r in residual['components']}
    # These existing review domains explicitly identify displaced cellars/pods,
    # remote authored interiors, or separate dream/time storage. Mixed domains
    # (Furnace, Freedom, Skullcrusher, etc.) are deliberately not generalized.
    displaced={'U05','U06','U07','U08','U09','U10','U11','U16','U21','U22','U23','U30','U35','U36','U37'}
    groups={'OFFSTAGE_NORTH','OFFSTAGE_ROW','POD_FRAGMENTS','EAST_FURNACE_ANNEX'}
    rows=[]
    for r in component['components']:
        cid=r['id'];c=candidates[cid];units=set(r['review_units']);source=rr.get(cid,{})
        references=[]
        if cid in approved['component_ids']:
            status='APPROVED_IN_PLACE_MAP0';references=['approved-monitor-retention.json']
        elif r['proposed_map']==0:
            status='RETAIN_EXISTING_MAP0';references=['component-ownership-proposal.json']
        else:
            status='GEOGRAPHIC_JUSTIFICATION_PENDING; NOT_AUTHORIZED_FOR_CONVERSION'
            x0,y0,x1,y1=c['bounds']
            matched=[s['id'] for s in scenes['scenes'] if s['anchor_xy_inclusive'][0]<=x0<=x1<=s['anchor_xy_inclusive'][2]
                     and s['anchor_xy_inclusive'][1]<=y0<=y1<=s['anchor_xy_inclusive'][3]]
            if matched:
                status='EXISTING_EXACT_DETACHED_SCENE_EVIDENCE';references=['detached-scene-selectors-proposal.json#'+x for x in matched]
            elif source.get('group') in groups:
                status='EXISTING_EXPLICIT_OFFSTAGE_OR_DETACHED_EVIDENCE';references=['residual-ownership-proposal.json#'+source['group']]
            elif units and units<=displaced and 'migration_eligibility' not in r:
                status='EXISTING_DISPLACED_OR_SEPARATE_WORLD_DOMAIN_EVIDENCE';references=['regions.json#'+x for x in sorted(units)]
        rows.append({'id':cid,'numeric_design_map':r['proposed_map'],'geographic_status':status,
                     'evidence':references,'migration_justification_present':status.startswith('EXISTING_'),
                     'conversion_authorized':False,'approval':r['approval'],
                     'pending_treatment':'Preserve native geography; do not create cuts/context-engine work from an underground-only classification' if status.startswith('GEOGRAPHIC_') else None})
    # Fragments inherit evidence, never acquire it merely from sharing a box.
    byid={r['id']:r for r in rows}
    for _ in range(len(rows)):
        changed=False
        for row in rows:
            if not row['geographic_status'].startswith('GEOGRAPHIC_'):continue
            parents=rr.get(row['id'],{}).get('context_component_ids',[])
            if parents and all(p in byid and byid[p]['migration_justification_present'] for p in parents):
                row.update(geographic_status='INHERITED_JUSTIFIED_ALLOCATION_EVIDENCE',evidence=['component:'+p for p in parents],migration_justification_present=True,pending_treatment=None);changed=True
        if not changed:break
    return {'schema_version':1,'scope':'Existing1391 candidates plus approved fragment selector; bounded geographic evidence gate, not coastline design or blanket migration acceptance',
            'principle_semantic_sha256':digest(read('geographic-separation-principle.json')),
            'component_policy_semantic_sha256':digest(component),'residual_policy_semantic_sha256':digest(residual),
            'approved_monitor_semantic_sha256':digest(approved),'counts':dict(Counter(r['geographic_status'] for r in rows)),
            'approved_fragment_component_ids':sorted(set(approved['component_ids'])-set(byid)),
            'gate':'S0/converter must reject a selected Map1 domain without positive geographic justification and applicable owner approval. Numeric hypothesis is not permission.',
            'continuous_engine_scope':'No active Monitor seams. Other seams/linked contexts require a demonstrated, geographically justified split; otherwise preserve native co-location.',
            'rows':rows}


if __name__=='__main__':
    d=build();(ROOT/'inventory/geographic-migration-eligibility.json').write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8');print(json.dumps(d['counts']))
