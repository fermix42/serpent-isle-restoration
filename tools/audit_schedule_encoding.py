"""Compare every original schedule row with the retained private inventory.

Mirror readnpcs.cc index handling and Schedule_change::set4, without exporting a
complete original NPC/schedule distribution. Emit aggregates and the one reviewed
Harnna/cave dependency, preserving surprising authored values without repair.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import struct


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--static', type=Path, required=True)
    parser.add_argument('--inventory', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    path = args.static/'schedule.dat'
    payload = path.read_bytes()
    count = struct.unpack_from('<I', payload)[0]
    if count != 256:
        raise ValueError('This audit expects original SI256-offset schedule format')
    offsets = struct.unpack_from('<'+'H'*count, payload, 4)
    start = 4+2*count
    if offsets[0] != 0 or list(offsets) != sorted(offsets) or start+offsets[-1]*4 != len(payload):
        raise ValueError('Invalid original schedule table or trailing data')
    original = json.loads(args.inventory.read_text())
    npcs = {n['id']: n for n in original['npcs']}
    rows = []
    mismatches = []
    for npc in range(1, count):
        decoded = []
        for index in range(offsets[npc-1], offsets[npc]):
            op, x, y, sc = payload[start+index*4:start+index*4+4]
            row = {'npc': npc, 'hour': (op & 7)*3, 'activity': op >> 3,
                   'xyz': [(sc % 12)*256+x, (sc // 12)*256+y, 0],
                   'source_index': index, 'source_byte_offset': start+index*4}
            decoded.append((row['hour'], row['activity'], *row['xyz'][:2]))
            rows.append(row)
        previous = [(r['time'], r['activity'], r['x'], r['y'])
                    for r in original['schedules'] if r['id'] == npc]
        if decoded != previous:
            mismatches.append(npc)
    counts = {'schedule_rows': len(rows), 'actors_with_rows': len({r['npc'] for r in rows}),
              'rows_for_active_npcs': sum(not npcs[r['npc']]['unused'] for r in rows),
              'rows_for_unused_npcs': sum(npcs[r['npc']]['unused'] for r in rows),
              'activity_counts': dict(sorted(Counter(r['activity'] for r in rows).items())),
              'mismatching_npc_lists': len(mismatches)}
    report = {'scope': 'Complete encoding/index reconciliation; no native campaign or schedule-route PASS',
              'source_sha256': hashlib.sha256(payload).hexdigest(),
              'inventory_sha256': hashlib.sha256(args.inventory.read_bytes()).hexdigest(),
              'counts': counts, 'mismatching_npc_ids': mismatches,
              'selected_dependency': {'npc': 67, 'name': 'Harnna',
                  'initial_xyz': [npcs[67][k] for k in ('x', 'y', 'z')],
                  'unused': npcs[67]['unused'], 'rows': [r for r in rows if r['npc'] == 67],
                  'cave_row_component': 'C-27F-9A4',
                  'cave_row_native_activity_name': 'tend_shop',
                  'correction': 'Earlier memorial-prayer description was unsupported; original activity7 is tend_shop. Preserve authored data and separately audit runtime script schedule replacement.'}}
    args.output.write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(counts))


if __name__ == '__main__':
    main()
