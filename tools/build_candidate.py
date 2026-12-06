"""Compose the approved native two-map development patch from lawful local inputs.

Generated proprietary resources must stay in private workspace test-output.
This creates no release and never writes the original game or a player install.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

from native_resources import read_flex, write_flex

ROOT = Path(__file__).resolve().parents[1]


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':')) + '\n').encode()


def sha(value):
    return hashlib.sha256(value).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ['static', 'private-selectors', 'fixtures', 'engine-source', 'output']:
        parser.add_argument('--' + name, type=Path, required=True)
    args = parser.parse_args()
    target = args.output.resolve()
    if target.exists() or not target.is_relative_to(ROOT.parents[1] / 'test-output'):
        raise ValueError('Use a fresh private workspace test-output directory')
    for source in [args.static, args.private_selectors, args.fixtures, args.engine_source]:
        if target == source.resolve() or source.resolve().is_relative_to(target):
            raise ValueError('Candidate output overlaps an input root')
    target.mkdir(parents=True)
    incomplete = target / '.incomplete'
    incomplete.write_text('Candidate composition in progress\n')
    world, gameplay, patch = target / 'world-component', target / 'gameplay-component', target / 'patch'
    subprocess.run([sys.executable, str(ROOT / 'tools/convert_initial_world.py'),
        '--static', str(args.static), '--private-selectors', str(args.private_selectors),
        '--fixtures', str(args.fixtures), '--output', str(world)], check=True)
    subprocess.run([sys.executable, str(ROOT / 'tools/convert_movement_component.py'),
        '--engine-source', str(args.engine_source), '--usecode', str(args.static / 'usecode'),
        '--private-selectors', str(args.private_selectors), '--output', str(gameplay),
        '--include-shared-helpers', '--include-classifiers', '--include-runtime-schedules',
        '--include-scene-queries'], check=True)
    world_report = json.loads((world / 'initial-world-stage.json').read_text())
    gameplay_report = json.loads((gameplay / 'movement-component.json').read_text())
    if gameplay_report['unresolved_sites'] or gameplay_report['applied_sites'] != 261 or gameplay_report['preserved_dormant_sites'] != 2:
        raise ValueError('Movement closure is incomplete')
    if len(gameplay_report['scene_queries']['mapped_query_sites']) != 12 or len(gameplay_report['runtime_schedules']['rows']) != 8:
        raise ValueError('Reviewed query/schedule closure is incomplete')
    patch.mkdir()
    for name, digest in world_report['terrain_ifix']['output_sha256'].items():
        source = world / name
        if sha(source.read_bytes()) != digest:
            raise ValueError('World component digest mismatch: ' + name)
        destination = patch / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
    sparse = (gameplay / 'usecode-patch').read_bytes()
    if sha(sparse) != gameplay_report['patch_sha256']:
        raise ValueError('Sparse native Usecode digest mismatch')
    (patch / 'usecode').write_bytes(sparse)
    rules = {p.name: sha(p.read_bytes()) for p in (ROOT / 'tools').glob('*.py')
        if p.name in ['build_candidate.py', 'native_resources.py', 'convert_initial_world.py',
        'convert_terrain_ifix.py', 'convert_movement_component.py', 'native_usecode.py',
        'usecode_shared_helpers.py', 'usecode_classifier.py', 'usecode_runtime_schedules.py', 'usecode_scene_queries.py', 'read_world_records.py']}
    inventories = set()
    for name in list(rules):
        inventories.update(re.findall(r"['\"](inventory/[^'\"]+\.json)['\"]", (ROOT/'tools'/name).read_text()))
    inventory_hashes = {name: sha((ROOT/name).read_bytes()) for name in sorted(inventories)}
    engine_inputs = {name: sha((args.engine_source/name).read_bytes()) for name in
        ['tools/uctools.h', 'usecode/siintrinsics.h', 'data/game_time_si.uc', 'data/quiz_si.uc']}
    marker = json.loads((patch / 'sirpart.dat').read_text())
    marker['usecode_abi'] = 2
    marker['inputs_sha256'] = sha(canonical({'native_world_inputs': world_report['terrain_ifix']['input_sha256'],
        'original_usecode': gameplay_report['input_sha256'], 'engine_codegen_inputs': engine_inputs}))
    marker['generator_rules_sha256'] = sha(canonical({'tools': rules, 'inventories': inventory_hashes}))
    encoded_marker = canonical(marker)
    (patch / 'sirpart.dat').write_bytes(encoded_marker)
    initgame = (patch / 'initgame.dat').read_bytes()
    members = read_flex(initgame)
    matches = [i for i, member in enumerate(members) if member[:13].split(b'\0')[0] == b'sirpart.dat']
    if len(matches) != 1:
        raise ValueError('Expected one native partition marker')
    members[matches[0]] = b'sirpart.dat' + bytes(2) + encoded_marker
    (patch / 'initgame.dat').write_bytes(write_flex(members, initgame[:128]))
    manifest = {'schema_version': 1, 'stage': 'INTEGRATED_DEVELOPMENT_PATCH',
        'campaign_fidelity': 'NOT_QUALIFIED', 'release_ready': False,
        'partition': marker, 'generator_source_sha256': rules, 'inventory_source_sha256': inventory_hashes,
        'engine_codegen_input_sha256': engine_inputs,
        'native_world_summary': {k: world_report[k] for k in ['ireg_records', 'ireg_map_counts',
            'native_type11_conversions', 'native_type7_and_marker_records_unchanged', 'npc_assignments', 'schedule_assignments']},
        'gameplay_summary': {k: gameplay_report[k] for k in ['movement_sites', 'applied_sites',
            'preserved_dormant_sites', 'paired_capture_sites', 'native_builtin_overrides_preserved']},
        'output_sha256': {p.relative_to(patch).as_posix(): sha(p.read_bytes()) for p in sorted(patch.rglob('*')) if p.is_file()},
        'requires': 'DWD Exult native partition ABI2 plus explicit-map nearby query prerequisite',
        'pending': ['Integrated native checks, isolated installation, visual review and owner handoff',
            'WP6 full campaign qualification (separate authorization gate)', 'WP7 and WP8 not started']}
    (target / 'candidate-manifest.json').write_bytes(canonical(manifest))
    incomplete.unlink()
    print(json.dumps({'stage': manifest['stage'], 'files': len(manifest['output_sha256']),
        'manifest_sha256': sha((target / 'candidate-manifest.json').read_bytes())}))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
