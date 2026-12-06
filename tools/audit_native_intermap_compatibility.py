"""Bounded reassessment using retained SI indexes, not a new usecode inventory.

The output is an engineering recommendation, not exhaustive alias/quest proof.
Optional native evidence is curated to assertions/hashes, never full fixtures.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--native-result', type=Path, action='append', default=[])
    p.add_argument('--engine-source', type=Path)
    p.add_argument('--output', type=Path, required=True)
    a = p.parse_args()
    names = ['transition-dispositions-proposal.json', 'quality-consumer-provenance.json',
             'teleport-quality-consumer-reviews.json', 'quality-6b6-initial-domain.json']
    data = {n: json.loads((ROOT/'inventory'/n).read_text(encoding='utf-8')) for n in names}
    matrix, quality, review, domain = (data[n] for n in names)
    selected = [r for r in matrix['transitions'] if r['treatment'] == 'CONVERT_TO_NATIVE_INTERMAP_TYPE11']
    assert len(selected) == 83
    assert all(r['mode'] == 'coordinate' and r['preserve']['original_coordinate_or_marker_selector'] == 255
               and r['preserve']['frame'] in (0, 5) and not r['native_hatch_dependency'] for r in selected)
    direct = {k for k, v in quality['queries'].items() if v['arguments'][1] == ['LITERAL:275']}
    assert len(direct) == 14
    assert not any(r['intrinsic'] == 'set_item_quality' and direct.intersection(r['receiver_query_sites'])
                   for r in quality['sites'])
    assert len(domain['initial_type5_callers']) == 10
    assert all(not r['within_query_radius30'] and r['wrapped_xy_chebyshev_distance'] > 30
               for r in domain['initial_type5_callers'])
    assert domain['transition_policy_semantic_sha256'] == digest(matrix)
    native = []
    for path in a.native_result:
        result = json.loads(path.read_text(encoding='utf-8'))
        native.append({'evidence_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
                       'scope': result['scope'], 'executable_sha256': result['init']['executable_sha256'],
                       'checks': result['checks'], 'result': result['result']['result'],
                       'exit_code': result['result']['exit_code'],
                       'cleanup_complete': result['result']['shutdown']['cleanup_complete']})
    rows = [{'id': r['id'], 'source_record_id': r['source_record_id'],
             'source_map': r['source_binding']['map'], 'destination_map': r['destination_binding']['map'],
             'original_frame': r['preserve']['frame'], 'original_selector': 255,
             'recommendation': 'NATIVE_TYPE11; NO_DEMONSTRATED_SELECTED_DEPENDENCY',
             'evidence_basis': ['COORDINATE_MODE_NOT_MARKER', 'FRAME0_OR5_NOT6_OR7',
                                'FIXED_OTHER_QUALITY_BRANCHES_UNCHANGED', '6B6_INITIAL_SPATIAL_EXCLUSION'],
             'native_original_observation': r['runtime_status'],
             'selected_converted_runtime_status': 'NOT_TESTED'} for r in selected]
    result = {'schema_version': 1, 'status': 'BOUNDED_REVIEW_COMPLETE; NATIVE_TYPE11_RECOMMENDED',
              'scope': 'All83 selected rows; retained index and bounded source review, not exhaustive alias/quest proof',
              'documentation': 'https://exult.info/studio.html',
              'source_policy_digests': {n: digest(v) for n, v in data.items()},
              'counts': {'selected': len(rows), 'frames': dict(Counter(str(r['original_frame']) for r in rows)),
                         'directions': dict(Counter(str(r['source_map'])+'->'+str(r['destination_map']) for r in rows)),
                         'demonstrated_selected_incompatibilities': 0, 'required_teleport_engine_enhancements': 0,
                         'direct_shape275_quality_queries': 14, 'direct_shape275_quality_writes': 0},
              'bounded_source_followup': {
                  'fixed_shape_query_prefixes': ['414:323', '44B:40A', '44B:611', '4B3:24F',
                                                '4CA:1CF', '4CA:245', '4CA:272', '4CA:29C'],
                  'array_shape_domains': {'1C7:288': [270,376,432,433], '8E4:031': [270,376,432,433]},
                  '930:00C': 'Generic helper accepts shape argument but returns only quality108;255 and fresh native11 quality0 both fail that guard',
                  'limits': 'Retain21 function diagnostics and indirect/dynamic uncertainty; no selected mutation dependency demonstrated. These are not engine defects.'},
              'rows': rows, 'native_representatives': native,
              'rejected_scope': ['siregg.map', 'parallel restoration teleport routing',
                                 'engine quality/selector emulation without demonstrated selected dependency'],
              'candidate_gate': 'Preserve original frame/activation/XYZ/high destination bytes; change kind and destination-map byte. Validate representative converted links later; ordinary map-qualified usecode changes remain WP5.'}
    if a.engine_source:
        result['engine_source_files_sha256'] = {name: hashlib.sha256((a.engine_source/name).read_bytes()).hexdigest()
                                                for name in ('objs/egg.cc', 'objs/objs.h')}
    a.output.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result['counts']))


if __name__ == '__main__':
    main()
