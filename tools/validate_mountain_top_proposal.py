"""Independent resource/preservation readback for a private roof proposal.

Static assertions supplement native rendering and gameplay observations; they
do not certify a campaign or grant permission to install a review candidate.
"""
import argparse
from array import array
from collections import Counter
import hashlib
import json
from pathlib import Path
import struct

from native_resources import read_flex
from mix_rotated_northern_ice import frames
from refine_native_coastline import grid, W


def ifix_records(payload):
    version = struct.unpack_from('<I', payload, 88)[0]
    extended = version == 0xcc01
    stride = 5 if extended else 4
    result = []
    for member in read_flex(payload):
        if len(member) % stride:
            raise ValueError('Truncated native IFIX record')
        records = []
        for i in range(0, len(member), stride):
            a, z = member[i:i+2]
            shape = (struct.unpack_from('<H', member, i+2)[0] if extended
                     else member[i+2] | ((member[i+3] & 3) << 8))
            frame = member[i+4] if extended else member[i+3] >> 2
            records.append((a >> 4, a & 15, z if extended else z & 15, shape, frame))
        result.append(records)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('base', 'candidate', 'static', 'research', 'output'):
        parser.add_argument('--'+name, type=Path, required=True)
    args = parser.parse_args()
    repository = Path(__file__).resolve().parents[1]
    if args.output.exists() or args.output.resolve().is_relative_to(repository):
        raise ValueError('Fresh private validation output required')
    before, after = args.base/'patch', args.candidate/'patch'
    checks = []
    report = {'classification': 'STATIC_RESOURCE_READBACK_NOT_CAMPAIGN_QUALIFICATION',
              'checks': checks, 'completed': False}
    sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()

    def check(name, ok):
        checks.append({'check': name, 'pass': bool(ok)})
        if not ok:
            raise AssertionError(name)

    try:
        baseline = json.loads((args.base/'candidate-manifest.json').read_text())
        candidate = json.loads((args.candidate/'candidate-manifest.json').read_text())
        for folder, manifest in ((before, baseline), (after, candidate)):
            for name, digest in manifest['output_sha256'].items():
                check('manifest payload '+folder.parent.name+':'+name, sha(folder/name) == digest)
        check('installation remains explicitly gated',
              candidate['installable_for_compatibility_testing'] is False
              and candidate['mountain_top_proposal']['approval'] == 'PENDING_OWNER_VISUAL_REVIEW')
        check('exact parent manifest', candidate['mountain_top_proposal']['parent_manifest_sha256']
              == sha(args.base/'candidate-manifest.json'))
        check('private plan provenance', candidate['mountain_top_proposal']['private_input_receipt_sha256']
              == sha(args.research/'proposal-inputs.json'))
        old_files = set(baseline['output_sha256'])
        new_files = set(candidate['output_sha256'])
        check('only native shape metadata files added', new_files-old_files == {'tfa.dat', 'occlude.dat'})
        changed = sorted(name for name in old_files
                         if baseline['output_sha256'][name] != candidate['output_sha256'][name])
        allowed = {'u7map', 'u7chunks', 'shapes.vga'}
        check('only planned native resources changed',
              all(name in allowed or (len(name) == 8 and name.startswith('u7ifix')) for name in changed))
        map1 = [name for name in old_files if name.startswith('map01/')]
        check('all Map01 resources byte-identical', bool(map1) and
              all((before/name).read_bytes() == (after/name).read_bytes() for name in map1))
        for name in ('usecode', 'initgame.dat', 'npc.dat', 'schedule.dat'):
            if name in old_files:
                check('original story/state resource retained: '+name,
                      (before/name).read_bytes() == (after/name).read_bytes())

        original_shapes = read_flex((args.static/'shapes.vga').read_bytes())
        old_shapes = read_flex((before/'shapes.vga').read_bytes())
        new_shapes = read_flex((after/'shapes.vga').read_bytes())
        check('native shape capacity respected', len(new_shapes) <= 2048)
        for shape, original in enumerate(original_shapes):
            old = old_shapes[shape] if shape < len(old_shapes) and old_shapes[shape] else original
            new = new_shapes[shape] if shape < len(new_shapes) and new_shapes[shape] else original
            if shape == 48:
                check('original void-flat frames immutable; new frames remain native flat',
                      new.startswith(old) and len(new) % 64 == 0 and len(new)//64 <= 32)
            else:
                check('original shape retained '+str(shape), new == old)
        old_tfa = (args.static/'tfa.dat').read_bytes()
        tfa = (after/'tfa.dat').read_bytes()
        check('all original TFA including animation tail retained', tfa.startswith(old_tfa))
        check('native TFA shape count', len(tfa) == len(new_shapes)*3)
        old_occ = (args.static/'occlude.dat').read_bytes()
        occ = (after/'occlude.dat').read_bytes()
        check('original occlusion flags immutable', occ.startswith(old_occ))
        for shape in range(len(original_shapes)):
            old = bool(old_occ[shape//8] & (1 << (shape%8))) if shape//8 < len(old_occ) else False
            new = bool(occ[shape//8] & (1 << (shape%8))) if shape//8 < len(occ) else False
            check('original occlusion identity '+str(shape), old == new)

        visual = json.loads((args.candidate/'private-roofs.json').read_text())
        ceilings = json.loads((args.candidate/'private-ceiling-placements.json').read_text())
        expected_objects = Counter(tuple(row[:5]) for row in visual+ceilings)
        actual_objects = Counter()
        original_count = 0
        for sc in range(144):
            name = f'u7ifix{sc:02x}'
            old, new = ifix_records((before/name).read_bytes()), ifix_records((after/name).read_bytes())
            check('native IFIX chunk count '+name, len(old) == len(new) == 256)
            for ci, (a, b) in enumerate(zip(old, new)):
                check('all original XYZ/shape/frame/order retained '+name+':'+str(ci), b[:len(a)] == a)
                original_count += len(a)
                for x, y, z, shape, frame in b[len(a):]:
                    actual_objects[sc%12*256+ci%16*16+x,
                                   sc//12*256+ci//16*16+y, z, shape, frame] += 1
        check('only proposed fixed objects added', actual_objects == expected_objects)
        visual_ids, ceiling_ids = set(), set()
        for label, rows, first_tfa in (('visual', visual, 224), ('ceiling', ceilings, 40)):
            for x, y, z, shape, frame, n in rows:
                check('native '+label+' object descriptor',
                      1200 <= shape < len(new_shapes) and z == 15 and n in {1, 2, 4, 8}
                      and tfa[shape*3:shape*3+3] == bytes([first_tfa, 14, (n-1)|((n-1)<<3)]))
                check('native '+label+' frame bounds', 0 <= frame < len(frames(new_shapes[shape])) <= 32)
                (visual_ids if label == 'visual' else ceiling_ids).add(shape)
        check('ceiling and decorative shape roles separate', not visual_ids & ceiling_ids)
        check('no original shape slots reused', min(visual_ids | ceiling_ids) >= len(original_shapes))
        for shape in visual_ids | ceiling_ids:
            check('only visible canopy shapes gain occlusion flag '+str(shape),
                  bool(occ[shape//8] & (1 << (shape%8))) == (shape in visual_ids))
        ceiling_cells = Counter((xx, yy) for x, y, z, shape, frame, n in ceilings
                                for yy in range(y-n+1, y+1) for xx in range(x-n+1, x+1))
        ceiling_mask = (args.research/'proposed-ceiling-mask.bin').read_bytes()
        desired_cells = {(i % W, i//W) for i, yes in enumerate(ceiling_mask) if yes}
        check('exact ceiling cells; no chunk expansion or duplicates',
              set(ceiling_cells) == desired_cells and all(n == 1 for n in ceiling_cells.values()))
        blocks = array('I')
        blocks.frombytes((args.research/'original-static-blocks.bin').read_bytes())
        check('retained static architecture has no high support beneath new ceilings',
              all(not (blocks[y*W+x] & (15 << 11)) for x, y in desired_cells))

        old_chunks, new_chunks = (before/'u7chunks').read_bytes(), (after/'u7chunks').read_bytes()
        check('all shared terrain templates immutable', new_chunks.startswith(old_chunks))
        check('native unsigned16 terrain pool capacity', len(new_chunks) % 512 == 0 and len(new_chunks)//512 < 65536)
        old_grid = grid((before/'u7map').read_bytes(), old_chunks)
        new_grid = grid((after/'u7map').read_bytes(), new_chunks)
        edits = {i for i, (a, b) in enumerate(zip(old_grid, new_grid)) if a != b}
        caps = json.loads((args.candidate/'private-ground-cap-changes.json').read_text())
        check('only exact proposed plinth cells changed', edits == {y*W+x for x, y, *_ in caps} and len(edits) == 59)
        for x, y, old, new, *_ in caps:
            check('native plinth word and complete physical metadata retained',
                  old_grid[y*W+x] == old and new_grid[y*W+x] == new
                  and old & 1023 == new & 1023 == 48
                  and old_tfa[(old&1023)*3:(old&1023)*3+3] == tfa[(new&1023)*3:(new&1023)*3+3])
        old_map, new_map = (before/'u7map').read_bytes(), (after/'u7map').read_bytes()
        pointer_edits = [i for i in range(36864) if old_map[i*2:i*2+2] != new_map[i*2:i*2+2]]
        check('one mixed chunk instance changed; all other pointers retained', len(pointer_edits) == 1)
        m1 = (after/'map01/u7map').read_bytes()
        check('Map01 references only the immutable shared prefix',
              all(v < len(old_chunks)//512 for v in struct.unpack('<36864H', m1)))
        report.update(completed=True, base_manifest_sha256=sha(args.base/'candidate-manifest.json'),
                      candidate_manifest_sha256=sha(args.candidate/'candidate-manifest.json'),
                      resources=len(new_files), changed_original_resources=changed,
                      retained_original_ifix_objects=original_count, new_visual_roofs=len(visual),
                      new_invisible_ceilings=len(ceilings), ceiling_floor_cells=len(desired_cells),
                      changed_terrain_cells=len(edits), changed_chunk_instances=len(pointer_edits),
                      appended_terrain_templates=(len(new_chunks)-len(old_chunks))//512)
    finally:
        report.update(assertions=len(checks), failures=sum(not c['pass'] for c in checks))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in report.items() if k != 'checks'}))


if __name__ == '__main__':
    main()
