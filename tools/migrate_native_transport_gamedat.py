"""Prepare a private transport-only copy of this mod's pre-correction gamedat.

This is a one-time development-candidate upgrade, not foreign-save support.
The ordinary engine must load and save the result to a new save slot. Never
replace an installed gamedat tree or an existing save with this tool's output.
"""
import argparse
import hashlib
import json
from pathlib import Path

from native_resources import read_flex, write_flex
from native_usecode import descriptors, intrinsic_ids
from usecode_native_transports import apply

ROOT = Path(__file__).resolve().parents[1]


def prepare(source, previous_patch, corrected_patch, static, engine_source, output):
    source, output = source.resolve(), output.resolve()
    private_root = ROOT.parents[1] / 'test-output'
    if output.exists() or not output.is_relative_to(private_root) or output.is_relative_to(source):
        raise ValueError('Use a fresh private workspace test-output directory')
    if any(p.is_symlink() for p in source.rglob('*')):
        raise ValueError('Gamedat links are unsupported')
    original = {p.relative_to(source).as_posix(): p.read_bytes()
                for p in source.rglob('*') if p.is_file()}
    header = (previous_patch / 'initgame.dat').read_bytes()[:128]

    def pack(directory):
        members = []
        for path in sorted(directory.iterdir()):
            name = path.name.encode('ascii')
            if len(name) > 12:
                raise ValueError('Unexpected native game member name')
            content = pack(path) if path.is_dir() else path.read_bytes()
            members.append(name + bytes(13 - len(name)) + content)
        return write_flex(members, header)

    output.mkdir(parents=True)
    (output / '.exult-test-run').write_text('Transport-only candidate save-copy preparation\n')
    patch = output / 'private-patch'
    patch.mkdir()
    (patch / 'initgame.dat').write_bytes(pack(source))
    (patch / 'usecode').write_bytes((previous_patch / 'usecode').read_bytes())
    rows = json.loads((ROOT / 'inventory/owner-directed-transitions.json').read_text(encoding='utf-8'))['rows']
    stage = apply(patch, static, rows, intrinsic_ids(engine_source), descriptors(engine_source))
    if (patch / 'usecode').read_bytes() != (corrected_patch / 'usecode').read_bytes():
        raise ValueError('Save-copy transformation does not match corrected candidate Usecode')

    def unpack(data, destination):
        destination.mkdir()
        seen = set()
        for member in read_flex(data):
            if not member:
                continue
            name = member[:13].split(b'\0')[0].decode('ascii')
            if Path(name).name != name or name in seen or name in ('.', '..'):
                raise ValueError('Unexpected native member path')
            seen.add(name)
            target = destination / name
            if name == 'map01':
                unpack(member[13:], target)
            else:
                target.write_bytes(member[13:])

    unpack((patch / 'initgame.dat').read_bytes(), output / 'gamedat')
    result = {p.relative_to(output / 'gamedat').as_posix(): p.read_bytes()
              for p in (output / 'gamedat').rglob('*') if p.is_file()}
    if original.keys() != result.keys():
        raise ValueError('Migration changed the game member inventory')
    changed = [name for name in original if original[name] != result[name]]
    if any(not Path(name).name.startswith('u7ireg') for name in changed):
        raise ValueError('Migration changed non-IREG state')
    if any((source / name).read_bytes() != data for name, data in original.items()):
        raise ValueError('Source state changed during migration')
    receipt = {'scope': 'Same-mod pre-correction candidate only; foreign imports unsupported',
               'changed_ireg_files': len(changed), 'logical_portals': stage['logical_portals'],
               'non_ireg_state_byte_identical': True, 'source_untouched': True,
               'native_engine_save_and_reload_required': True,
               'source_sha256': {n: hashlib.sha256(b).hexdigest() for n, b in original.items()}}
    (output / 'private-migration-receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('gamedat', 'previous-patch', 'corrected-patch', 'static', 'engine-source', 'output'):
        parser.add_argument('--' + name, type=Path, required=True)
    args = parser.parse_args()
    result = prepare(args.gamedat, args.previous_patch, args.corrected_patch,
                     args.static, args.engine_source, args.output)
    print(json.dumps({k: v for k, v in result.items() if k != 'source_sha256'}))


if __name__ == '__main__':
    main()
