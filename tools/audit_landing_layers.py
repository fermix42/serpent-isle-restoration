"""Summarize stored geometry over disputed landings; never exports game resources."""
import argparse
import hashlib
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--records', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    raw = args.records.read_bytes()
    records = json.loads(raw)['records']
    points = [('T-136', 984, 1800), ('T-137', 948, 1778),
              ('T-192', 1669, 1746), ('T-218', 1671, 2225)]
    findings = []
    for transition, x, y in points:
        overlaps = []
        for record in records:
            if record.get('parent_id') is not None:
                continue
            rx, ry, _ = record['world_xyz']
            width, depth = record['dimensions_xy']
            # Original southeast-anchor footprint convention; not collision.
            if rx - width < x <= rx and ry - depth < y <= ry:
                overlaps.append({key: record[key] for key in (
                    'id', 'shape', 'frame', 'world_xyz', 'dimensions_xy',
                    'height', 'solid', 'kind')})
        findings.append({'transition': transition, 'landing_xyz': [x, y, 0],
                         'stored_root_footprint_overlaps': overlaps})
    report = {
        'schema_version': 1,
        'status': 'STATIC_LAYER_EVIDENCE_ONLY; OWNERSHIP_UNRESOLVED',
        'records_sha256': hashlib.sha256(raw).hexdigest(),
        'limitations': [
            'Stored rectangular footprints are not native collision, reachability or room boundaries.',
            'No overlap does not establish empty or safe space; terrain and adjacent geometry still matter.',
            'A floor above a landing does not establish below-ground geography or migration eligibility.',
            'Actual-site upper buildings remain Map0; no whole-XY migration is authorized.'
        ],
        'landings': findings,
    }
    args.output.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'landings': len(findings),
                      'overlapping_roots': sum(len(f['stored_root_footprint_overlaps']) for f in findings)}))


if __name__ == '__main__':
    main()
