"""Write the current review manifest from curated owner-directed inventories."""
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def main():
    load=lambda p:json.loads(p.read_text(encoding='utf-8'))
    summary=load(ROOT/'inventory/owner-directed-partition-design.json')
    names=['visible-surroundings','partition-design','components','regions','transitions','literal-movement','movement-contracts',
           'computed-destinations','placement-table','actors','schedules','runtime-replacements','created-actors',
           'spatial-dependencies','classifier-probes','engine-scope','opening-and-ocean-review','native-fixups']
    matrix={n:{'path':'inventory/owner-directed-'+n+'.json','sha256':hashlib.sha256((ROOT/('inventory/owner-directed-'+n+'.json')).read_bytes()).hexdigest()} for n in names}
    d={'schema_version':1,'status':'OWNER_ACCEPTED_IMPLEMENTATION_AUTHORIZED','owner_review_ready':True,
       'independent_technical_work_remaining_for_proposed_variant':False,'M1_accepted':True,'implementation_authorized':True,
       'owner_package':'docs/M1_OWNER_REVIEW.md','implementation_specification':'docs/OWNER_DIRECTED_IMPLEMENTATION_SPEC.md',
       'architecture_contract':{'path':'inventory/native-two-map-architecture.json','sha256':hashlib.sha256((ROOT/'inventory/native-two-map-architecture.json').read_bytes()).hexdigest()},
       'historical_terrain_requirements':'visible-surroundings, cropped terrain fields/dry-run in partition-design and old preservation masks are superseded by architecture_contract; canonical ownership remains current',
       'matrix_files':matrix,'owner_decisions_pending':[],'approved_M1_decisions':['O1','R1','R2','R3','R4'],
       'implementation_approval':{'path':'inventory/approved-m1-implementation.json','sha256':hashlib.sha256((ROOT/'inventory/approved-m1-implementation.json').read_bytes()).hexdigest()},
       'R3_approval':{'path':'inventory/approved-r3-option-a.json','sha256':hashlib.sha256((ROOT/'inventory/approved-r3-option-a.json').read_bytes()).hexdigest()},
       'standing_owner_direction':['Unpainted staysMap0','Paint is approximate; preserve authentic mainland','Fawn city staysMap0; only black detached areas north are relocation focus','Both duplicate opening shoresMap1; genuine shoreMap0; ship stationary','Owner correction: upper-left void/island and amber structure Map1; three corner shores initial WP4 ocean; no canonical surf copies; full original Map01 terrain','Preserve complete original Map01 terrain; canonical objects unique; initial Map00 ocean in WP4; no viewport envelope or orange worklist','Player sailingMap0 only','Native Type11 preferred'],
       'source_checkpoint':'0a8ecdc872ceb71a236e00e157ef02493d87c4f7',
       'legacy_model_status':'Historical original research matrices retained for traceability; their83 intermap/root/projection totals are superseded by these owner-directed matrices',
       'future_validation_reference':'inventory/m1-validation-order-manifest.json; retain its20 candidate requirements, supersede old geographic/cut/projection scope with this specification',
       'candidate_runtime_status':'NOT_TESTED; NO_CANDIDATE_GENERATED',
       'next_action':'M1 accepted; execute authorized WP4/WP5 and demonstrated prerequisites. Stop at integrated candidate handoff before full WP6 campaigns, WP7/WP8 and release.'}
    (ROOT/'inventory/owner-directed-design-manifest.json').write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({'owner_review_ready':True,'matrices':len(matrix),'accepted':True}))


if __name__=='__main__':main()
