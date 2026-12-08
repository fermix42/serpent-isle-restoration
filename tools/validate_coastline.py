"""Independent native resource and preservation readback for WP7 outputs."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
from refine_native_coastline import grid, W


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for k in ('base', 'candidate', 'reproduction', 'static', 'ocean-mask', 'cleanup-mask', 'world-records', 'owners', 'actor-receipt', 'output'):
        p.add_argument('--'+k, type=Path, required=True)
    a = p.parse_args()
    checks = []

    def check(name, ok):
        checks.append({'check': name, 'pass': bool(ok)})
        print(name, bool(ok), flush=True)
        if not ok:
            raise AssertionError(name)

    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    before = a.base/'patch'
    after = a.candidate/'patch'
    replay = a.reproduction/'patch'
    files = sorted(p.relative_to(before).as_posix() for p in before.rglob('*') if p.is_file())
    changed = [n for n in files if sha(before/n) != sha(after/n)]
    check('only Map00 pointers and append-only shared terrain pool changed', changed == ['u7chunks', 'u7map'])
    check('all293 resources reproduce exactly', len(files) == 293 and all(sha(after/n) == sha(replay/n) for n in files))
    old_chunks, new_chunks = (before/'u7chunks').read_bytes(), (after/'u7chunks').read_bytes()
    check('complete accepted template prefix preserved', new_chunks.startswith(old_chunks))
    check('native unsigned16 terrain capacity respected', len(new_chunks)//512 < 65536 and len(new_chunks) % 512 == 0)
    check('Map01 pointers and all referenced original templates unchanged', (before/'map01/u7map').read_bytes() == (after/'map01/u7map').read_bytes())
    old = grid((before/'u7map').read_bytes(), old_chunks)
    new = grid((after/'u7map').read_bytes(), new_chunks)
    mask, cleanup = a.ocean_mask.read_bytes(), a.cleanup_mask.read_bytes()
    delta = [i for i, (x, y) in enumerate(zip(old, new)) if x != y]
    check('every terrain delta confined to ocean or verified empty strip', all(mask[i] or cleanup[i] for i in delta))
    check('all4540 exact empty-strip cells replaced with ocean', sum(cleanup) == 4540 and all(old[i] & 1023 == 48 and (new[i] & 1023) in (8, 3) for i, b in enumerate(cleanup) if b))
    tfa = (a.static/'tfa.dat').read_bytes()
    expected = tfa[24:27]
    check('every replacement has identical native ocean TFA physical properties', all(tfa[(new[i] & 1023)*3:(new[i] & 1023)*3+3] == expected for i in delta))
    changes = json.loads((a.candidate/'private-tile-changes.json').read_text())
    check('private change inventory exactly covers native grid delta', len(changes) == len(delta) and {y*W+x for x, y, *_ in changes} == set(delta))
    check('added ice/floe art occurs only far north Y<512', all(y < 512 for x, y, o, n, c in changes if c == 'far_north_native_floe_fringe'))
    check('no marsh swamp or glyph artwork introduced', all(new[i] & 1023 not in (7, 113, 114, 115, 116, 117) for i in delta))
    lost_water = sum(bool(tfa[(old[i] & 1023)*3] & 16) and not bool(tfa[(new[i] & 1023)*3] & 16) for i in delta)
    new_water = sum(not bool(tfa[(old[i] & 1023)*3] & 16) and bool(tfa[(new[i] & 1023)*3] & 16) for i in delta)
    check('water connectivity cannot shrink: zero water lost and4540 added', lost_water == 0 and new_water == 4540)
    records = json.loads(a.world_records.read_text())['records']
    owners = {x['id']: x['map'] for x in json.loads(a.owners.read_text())}
    overlaps = []
    for r in records:
        if owners.get(r['id']) != 0:
            continue
        x, y, z = r['world_xyz']
        w, h = r['dimensions_xy']
        if x+8 < 2032 or x-w-8 > 2303 or y-h-8 > 207:
            continue
        if any(cleanup[yy*W+xx] for yy in range(max(0, y-h-8), min(W, y+9)) for xx in range(max(0, x-w-8), min(W, x+9))):
            overlaps.append(r['id'])
    check('cleanup avoids every retained object footprint plus8tile guard', not overlaps)
    actors = json.loads(a.actor_receipt.read_text())['actors_loaded']
    actor_hits = [x['npc'] for x in actors if x['map'] == 0 and 0 <= x['x'] < W and 0 <= x['y'] < W and cleanup[x['y']*W+x['x']]]
    duty_hits = [x['npc'] for x in actors for d in x['duties'] if 0 <= d['x'] < W and 0 <= d['y'] < W and cleanup[d['y']*W+d['x']]]
    check('cleanup avoids all356 actor locations and duty destinations', len(actors) == 356 and not actor_hits and not duty_hits)
    manifest = json.loads((a.candidate/'candidate-manifest.json').read_text())
    check('manifest readback verifies every native resource', all(sha(after/n) == v for n, v in manifest['output_sha256'].items()))
    result = {'scope': __doc__, 'checks': checks, 'changed_resources': changed,
              'changed_tiles': len(delta), 'water_cells_lost': lost_water, 'water_cells_added': new_water,
              'counts': dict(Counter(x[4] for x in changes)), 'native_pool_templates': len(new_chunks)//512,
              'future_navigation': 'Water/land connectivity and clearance cannot worsen; no new geometry, unchanged existing blockers. Actual ships/docking/progression remain WP8, not tested.',
              'canonical_initial_world_usecode_IFIX_IREG_unchanged': True}
    a.output.write_text(json.dumps(result, indent=2)+'\n')


if __name__ == '__main__':
    main()
