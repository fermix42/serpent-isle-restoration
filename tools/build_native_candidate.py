"""Generate a conventional native mod from original assets and approved selectors.

Known fidelity gaps remain explicit. No DWD candidate or production engine source
is an input; official opcode/intrinsic headers provide code-generation tables.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path
import shutil
import subprocess
import sys
from native_usecode import descriptors, instructions, intrinsic_ids, intrinsic_table, read_functions

ROOT = Path(__file__).resolve().parents[1]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('static','private-selectors','fixtures','engine-source','output'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--official-source-ref',required=True)
    p.add_argument('--native-camera-context',action=argparse.BooleanOptionalAction,default=True,
        help='Use the tested native camera composition by default; disable only for incomplete diagnostic profiles')
    a = p.parse_args()
    target = a.output.resolve()
    if target.exists() or not target.is_relative_to(ROOT.parents[1]/'test-output'):
        raise ValueError('Use a fresh private workspace test-output directory')
    for source in (a.static,a.private_selectors,a.fixtures,a.engine_source):
        if source.resolve().is_relative_to(target):
            raise ValueError('Output overlaps an input root')
    target.mkdir(parents=True)
    (target/'.incomplete').write_text('Native mod generation in progress\n')
    world, gameplay, patch = (target/n for n in ('world-component','gameplay-component','patch'))
    subprocess.run([sys.executable,str(ROOT/'tools/convert_initial_world.py'),
        '--static',str(a.static),'--private-selectors',str(a.private_selectors),
        '--fixtures',str(a.fixtures),'--output',str(world),'--native-data-only'],check=True)
    movement_command=[sys.executable,str(ROOT/'tools/convert_movement_component.py'),
        '--engine-source',str(a.engine_source),'--usecode',str(a.static/'usecode'),
        '--private-selectors',str(a.private_selectors),'--output',str(gameplay),
        '--include-shared-helpers','--include-classifiers','--include-runtime-schedules',
        '--include-scene-queries','--stock-prototype']
    if a.native_camera_context:movement_command.append('--native-camera-context')
    subprocess.run(movement_command,check=True)
    w = json.loads((world/'initial-world-stage.json').read_text())
    g = json.loads((gameplay/'movement-component.json').read_text())
    if not w['native_data_only'] or g['unresolved_sites']:
        raise ValueError('Native component generation incomplete')
    patch.mkdir()
    for name,digest in w['terrain_ifix']['output_sha256'].items():
        if sha(world/name)!=digest:
            raise ValueError('World output changed: '+name)
        destination=patch/name
        destination.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(world/name,destination)
    shutil.copyfile(gameplay/'usecode-patch',patch/'usecode')
    forbidden={'sirpart.dat','sirnpc.map','sirsch.map','sirsched.dat'}
    if any(f.name in forbidden for f in patch.rglob('*')):
        raise ValueError('Private runtime metadata emitted')
    ids = intrinsic_ids(a.engine_source)
    table = intrinsic_table(a.engine_source)
    desc = descriptors(a.engine_source)
    from usecode_native_transports import apply as native_transports
    transport_stage = native_transports(patch, a.static,
        json.loads((ROOT/'inventory/owner-directed-transitions.json').read_text(encoding='utf-8'))['rows'],
        ids, desc)
    calls = []
    for function in read_functions((patch/'usecode').read_bytes()):
        for off,op,data in instructions(function.code,desc):
            if op not in (0x38,0x39):continue
            number,count=int.from_bytes(data[:2],'little'),data[2]
            if number not in table:raise ValueError('Unknown official intrinsic')
            if number in (ids['set_new_schedules'],ids['find_nearby']) and count!=4:
                raise ValueError('Non-native schedule/query argument count')
            calls.append(number)
    tools = ['build_native_candidate.py','convert_initial_world.py','convert_terrain_ifix.py',
        'native_resources.py','read_world_records.py','stock_initial_actors.py','stock_static_fixups.py',
        'convert_movement_component.py','native_usecode.py','usecode_shared_helpers.py',
        'usecode_runtime_schedules.py','usecode_scene_queries.py','usecode_classifier.py','usecode_stock_startup.py','usecode_native_camera.py',
        'usecode_native_transports.py','usecode_spatial_placements.py',
        'audit_computed_origins.py','audit_spatial_intrinsics.py']
    inventories=set()
    for name in tools:
        inventories.update(re.findall(r"['\"](inventory/[^'\"]+\.json)['\"]",(ROOT/'tools'/name).read_text()))
    manifest={'schema_version':1,'stage':'NATIVE_COMPATIBILITY_CANDIDATE',
        'installable_for_compatibility_testing':True,'fidelity_qualified':False,'release_ready':False,
        'official_source_ref':a.official_source_ref,
        'official_codegen_sha256':{n:sha(a.engine_source/n) for n in ('tools/uctools.h','usecode/siintrinsics.h')},
        'generator_source_sha256':{n:sha(ROOT/'tools'/n) for n in tools},
        'inventory_source_sha256':{n:sha(ROOT/n) for n in sorted(inventories)},
        'selector_sha256':{'canonical':w['terrain_ifix']['canonical_selector_sha256'],
                           'ocean':w['terrain_ifix']['ocean_selector_sha256']},
        'original_world_input_sha256':w['terrain_ifix']['input_sha256'],
        'original_usecode_sha256':g['input_sha256'],
        'output_sha256':{f.relative_to(patch).as_posix():sha(f) for f in sorted(patch.rglob('*')) if f.is_file()},
        'native_actors':w['native_actor_conversion'],'native_static_fixups':w['native_static_fixups'],
        'private_runtime_metadata':False,'fork_intrinsic_arguments':False,
        'experimental_native_camera_context':a.native_camera_context,
        'native_transport_cache_workaround':transport_stage,
        'known_failures':([] if a.native_camera_context else ['Original cross-map crystal-ball live view'])+['Inactive-map IFIX dungeon metadata loading'],
        'save_policy':{'fresh_game_required':True,'foreign_save_imports_supported':False,'owner_accepts_conventional_isolation':True},
        'pending':['Unexercised later story and future-duty contexts; not full campaign qualified',
                   'Official executable owner manual acceptance']+(['Remaining native camera site/egg coverage'] if a.native_camera_context else []),
        'excluded':['Full campaign qualification','Coast refinement','Sailing']}
    (target/'candidate-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    (target/'.incomplete').unlink()
    print(json.dumps({'stage':manifest['stage'],'files':len(manifest['output_sha256']),
                      'private_runtime_metadata':False,'fidelity_qualified':False}))


if __name__=='__main__':main()
