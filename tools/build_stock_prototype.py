"""Compose a private stock-data prototype; not a fidelity-certified candidate."""
import argparse
import json
from pathlib import Path
import shutil

from native_resources import read_flex, write_flex
from stock_initial_actors import convert
from stock_static_fixups import apply as static_fixups

ROOT = Path(__file__).resolve().parents[1]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('candidate', 'movement', 'static', 'output'):
        p.add_argument('--'+name, type=Path, required=True)
    a = p.parse_args()
    output = a.output.resolve()
    if output.exists() or not output.is_relative_to(ROOT.parents[1]/'test-output'):
        raise ValueError('Use a fresh private workspace test-output directory')
    owners = {r['npc']: r['map'] for r in json.loads(
        (ROOT/'inventory/owner-directed-actors.json').read_text())['rows']}
    source = a.candidate/'patch'
    movement = json.loads((a.movement/'movement-component.json').read_text())
    if not movement.get('stock_prototype'):
        raise ValueError('A separately generated stock movement prototype is required')
    private = {'sirpart.dat', 'sirnpc.map', 'sirsch.map', 'sirsched.dat'}
    shutil.copytree(source, output/'patch', ignore=shutil.ignore_patterns(*private))
    original = (a.static/'initgame.dat').read_bytes()
    actor_payload = next(m[13:] for m in read_flex(original)
                         if m[:13].split(b'\0')[0] == b'npc.dat')
    actors, receipt = convert(actor_payload, a.static, owners)
    archive = (source/'initgame.dat').read_bytes()
    members = []
    for m in read_flex(archive):
        name = m[:13].split(b'\0')[0].decode('ascii') if m else ''
        if name in private:
            continue
        members.append(m[:13]+actors if name == 'npc.dat' else m)
    archive, fixups = static_fixups(write_flex(members, archive[:128]), a.static)
    (output/'patch/initgame.dat').write_bytes(archive)
    shutil.copyfile(a.movement/'usecode-patch', output/'patch/usecode')
    report = {'status': 'INCOMPLETE_STOCK_PROTOTYPE',
              'official_gameplay': 'NOT TESTED', 'actors': len(receipt),
              'private_metadata_removed': sorted(private),
              'static_fixups': fixups,
              'remaining': ['camera/query execution contexts',
                            'delayed schedule handoffs', 'save identity review',
                            'unmodified official gameplay validation']}
    (output/'prototype.json').write_text(json.dumps(report, indent=2)+'\n')
    (output/'.incomplete').write_text('Private prototype, not owner playtest candidate\n')
    print(json.dumps(report))


if __name__ == '__main__':
    main()
