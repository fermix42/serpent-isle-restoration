"""Install a conventional native mod and verified official runtime locally.

No installer execution, desktop launch, existing-save copy or game-directory write.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
from xml.sax.saxutils import escape

ROOT=Path(__file__).resolve().parents[1]
MOD='sirnative01'


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('candidate','official-runtime','game-path','output'):
        p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();target=a.output.resolve()
    if target.exists() or not target.is_relative_to(ROOT.parents[1]/'test-output'):
        raise ValueError('Use a fresh isolated workspace test-output root')
    for source in (a.candidate,a.official_runtime,a.game_path):
        if target.is_relative_to(source.resolve()) or source.resolve().is_relative_to(target):
            raise ValueError('Installation output overlaps an input root')
    manifest=json.loads((a.candidate/'candidate-manifest.json').read_text())
    if manifest['stage']!='NATIVE_COMPATIBILITY_CANDIDATE' or manifest['private_runtime_metadata']:
        raise ValueError('Expected native compatibility candidate')
    runtime=json.loads((a.official_runtime/'official-provenance.json').read_text())
    if runtime['engine_modifications']:
        raise ValueError('Expected unmodified official runtime')
    for base,entries in ((a.candidate/'patch',manifest['output_sha256']),(a.official_runtime,runtime['files'])):
        for name,digest in entries.items():
            source=(base/name).resolve()
            if not source.is_relative_to(base.resolve()) or sha(source)!=digest:
                raise ValueError('Input path/digest mismatch: '+name)
    target.mkdir(parents=True)
    for name in runtime['files']:
        destination=target/name;destination.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(a.official_runtime/name,destination)
    mod=target/'mods/serpentisle'/MOD
    for name in manifest['output_sha256']:
        destination=mod/'patch'/name;destination.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(a.candidate/'patch'/name,destination)
    shutil.copyfile(a.candidate/'candidate-manifest.json',mod/'candidate-manifest.json')
    (mod.parent/(MOD+'.cfg')).write_text(f'''<mod_info>
 <display_string>Serpent Isle Restoration - Native Compatibility Candidate</display_string>
 <required_version>1.12.1</required_version>
 <patch>__MOD_PATH__/patch</patch>
 <gamedat_path>__MOD_PATH__/gamedat</gamedat_path>
 <savegame_path>__MOD_PATH__</savegame_path>
 <show_display_string>yes</show_display_string>
</mod_info>
''')
    cfg=f'''<config><disk><data_path>data</data_path><game><serpentisle><path>{escape(a.game_path.resolve().as_posix())}</path><mods>mods/serpentisle</mods><gamedat_path>gamedat/serpentisle</gamedat_path><savegame_path>saves/serpentisle</savegame_path></serpentisle></game></disk><video><fullscreen>no</fullscreen><scale>2</scale><display><width>640</width><height>480</height></display></video><audio><enabled>no</enabled></audio></config>'''
    (target/'exult.cfg').write_text(cfg.replace('><','>\n<'))
    (target/'Launch-Native-Restoration.cmd').write_text('@echo off\r\nsetlocal\r\npushd "%~dp0"\r\nExult.exe -p --si --mod '+MOD+' -c "%~dp0exult.cfg"\r\npopd\r\n')
    (target/'CANDIDATE.txt').write_text('Native compatibility development candidate; not fidelity-qualified or released.\nKnown failures: '+ '; '.join(manifest['known_failures'])+'\nPending: '+ '; '.join(manifest['pending'])+'\nNo old saves copied. Use a fresh game in this isolated sirnative01 profile.\nDo not copy/import original SI, sirdev, earlier partition or other mod saves. Same-base SI saves can load WITHOUT an identity warning and replace this world with incompatible state. The native profile separates normal save locations; it does not enforce the former pre-extraction partition/ABI protection. A different IDENTITY can prompt Open anyway, which is user-overridable.\nThis protection difference requires owner review before acceptance.\nAudio disabled in this disposable review configuration. Official manual acceptance pending.\n')
    report={'mod':MOD,'candidate_manifest_sha256':sha(a.candidate/'candidate-manifest.json'),
        'official_runtime_version':runtime['version_output'],'official_installer_sha256':runtime['installer_sha256'],
        'runtime_sha256':runtime['files'],'installed_patch_files':len(manifest['output_sha256']),
        'desktop_launch_performed':False,'saves_copied':False,'final_acceptance':'PENDING',
        'save_protection':'Native mod/profile isolation only; copied same-base SI saves can load without warning; strict pre-extraction ABI protection not equivalent',
        'installer_tool_sha256':sha(Path(__file__)),
        'patch_copy_policy':'Explicit manifest entries only'}
    (target/'installation-manifest.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'installed_root':str(target),'mod':MOD,'patch_files':report['installed_patch_files']}))


if __name__=='__main__':main()
