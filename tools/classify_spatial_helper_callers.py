"""Classify caller map domains without clearing provenance diagnostics."""
from collections import Counter
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def build():
    source = json.loads((ROOT/'inventory/spatial-helper-callers.json').read_text())
    blocks = json.loads((ROOT/'inventory/spatial-helper-call-block-reviews.json').read_text())
    source_digest = hashlib.sha256(json.dumps(source,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    if blocks['caller_index_semantic_sha256'] != source_digest:
        raise ValueError('Local call-block reviews do not match caller index')
    reviewed = {r['caller']:r for r in blocks['calls']}
    value_policy = json.loads((ROOT/'inventory/spatial-helper-value-reviews.json').read_text())
    if value_policy['source_sha256'] != source['source_sha256']:
        raise ValueError('Value-domain review source mismatch')
    value_reviews = {r['caller']:r for r in value_policy['reviews']}
    rows = []
    def literal(atoms):
        return int(atoms[0].split(':')[1]) if len(atoms)==1 and atoms[0].startswith('LITERAL:') else None
    for call in source['calls']:
        if call['callee'] != '9AC':
            continue
        values = call['arguments_local_order']
        x,y = (literal(values[2]),literal(values[1])) if values else (None,None)
        block = reviewed[call['id']]
        proved = block['status']=='VERIFIED_LOCAL_ARGUMENT_PREFIX'
        if proved:
            _,y,x = block['schedule_y_x']
        kind = ('DIAGNOSTIC_REVIEW_REQUIRED' if call['analysis_diagnostics'] and not proved else
                'NEGATIVE_X_CAPTURE_OR_MONK_FALLBACK; NO_IMMEDIATE_MOVE' if x is not None and x<0 else
                'EXACT_NONNEGATIVE_AUTHORED_XY' if x is not None and y is not None else
                'CALLER_VALUE_DOMAIN_REVIEW_REQUIRED')
        value_review = value_reviews.get(call['id'])
        if value_review is not None:
            if kind != 'CALLER_VALUE_DOMAIN_REVIEW_REQUIRED':
                raise ValueError('Value review unexpectedly replaces an already resolved local domain')
            kind = value_review['kind']
        rows.append({'caller':call['id'],'movement_site':'9AC:0A3','classification':kind,
                     'destination_xyz':[x,y,0] if kind=='EXACT_NONNEGATIVE_AUTHORED_XY' else None,
                     'argument_order':'local0=schedule; local1=Y; local2=X; local3=actor',
                     'local_argument_review':block['status'],
                     'function_analysis_diagnostics_retained':call['analysis_diagnostics'],
                     'value_domain_review':value_review,
                     'status':'PROPOSED_DOMAIN; NOT_FULL_SCHEDULE_OR_PATH_CLOSURE'})
    return {'schema_version':1,'scope':'All direct9AC calls; diagnostics are never silently converted to numeric bindings',
            'caller_index_semantic_sha256':source_digest,
            'local_block_reviews_semantic_sha256':hashlib.sha256(json.dumps(blocks,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
            'value_reviews_semantic_sha256':hashlib.sha256(json.dumps(value_policy,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
            'counts':dict(Counter(r['classification'] for r in rows)),'calls':rows}


if __name__ == '__main__':
    report = build()
    (ROOT/'inventory/spatial-helper-caller-dispositions.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report['counts']))
