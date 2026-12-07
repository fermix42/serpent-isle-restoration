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
    p.add_argument('--sfx-pack',type=Path,required=True,help='Existing native SI digital SFX pack; copied locally, never downloaded implicitly')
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
    from native_resources import read_flex
    if not read_flex(a.sfx_pack.read_bytes()):raise ValueError('Empty native SFX pack')
    for base,entries in ((a.candidate/'patch',manifest['output_sha256']),(a.official_runtime,runtime['files'])):
        for name,digest in entries.items():
            source=(base/name).resolve()
            if not source.is_relative_to(base.resolve()) or sha(source)!=digest:
                raise ValueError('Input path/digest mismatch: '+name)
    target.mkdir(parents=True)
    # Official Exult's U7mkdir defaults to nonrecursive creation. A clean
    # installation must supply parents before native base/mod path discovery.
    writable_dirs=('gamedat/serpentisle','saves/serpentisle',
                   'saves/serpentisle/mods/'+MOD+'/gamedat')
    for name in writable_dirs:
        (target/name).mkdir(parents=True,exist_ok=True)
    for name in runtime['files']:
        destination=target/name;destination.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(a.official_runtime/name,destination)
    shutil.copyfile(a.sfx_pack,target/'data/sqsfxsi.flx')
    attribution=a.sfx_pack.parent/'readme_sqsfxsi.txt'
    if attribution.is_file():shutil.copyfile(attribution,target/'data/readme_sqsfxsi.txt')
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
    cfg=f'''<config><disk><data_path>data</data_path><game><serpentisle><path>{escape(a.game_path.resolve().as_posix())}</path><mods>mods/serpentisle</mods><gamedat_path>gamedat/serpentisle</gamedat_path><savegame_path>saves/serpentisle</savegame_path><waves>sqsfxsi.flx</waves></serpentisle></game></disk><video><fullscreen>no</fullscreen><scale>2</scale><display><width>640</width><height>480</height></display></video><audio><enabled>yes</enabled><midi><enabled>yes</enabled><driver>FMOpl</driver><use_oggs>no</use_oggs></midi><effects><enabled>yes</enabled><midi>no</midi></effects><speech><enabled>yes</enabled></speech></audio></config>'''
    (target/'exult.cfg').write_text(cfg.replace('><','>\n<'))
    (target/'Launch-Native-Restoration.cmd').write_text('@echo off\r\nsetlocal\r\npushd "%~dp0"\r\nExult.exe -p --si --mod '+MOD+' -c "%~dp0exult.cfg"\r\npopd\r\n')
    (target/'CANDIDATE.txt').write_text('Native compatibility development candidate; not fidelity-qualified or released.\nKnown failures: '+ '; '.join(manifest['known_failures'])+'\nPending: '+ '; '.join(manifest['pending'])+'\nA FRESH GAME IS REQUIRED. No old saves copied.\nImporting original SI, sirdev, earlier partition or other mod saves is UNSUPPORTED. Same-base SI saves can load without a warning and replace this world with incompatible state. The owner accepts conventional native save isolation; no additional engine save protection is required.\nNormal music, digital sound effects and speech are enabled. Official manual map-separation acceptance remains mandatory.\n')
    report={'mod':MOD,'candidate_manifest_sha256':sha(a.candidate/'candidate-manifest.json'),
        'official_runtime_version':runtime['version_output'],'official_installer_sha256':runtime['installer_sha256'],
        'runtime_sha256':runtime['files'],'installed_patch_files':len(manifest['output_sha256']),
        'desktop_launch_performed':False,'saves_copied':False,'final_acceptance':'PENDING',
        'save_protection':'Native mod/profile isolation only; copied same-base SI saves can load without warning; strict pre-extraction ABI protection not equivalent',
        'installer_tool_sha256':sha(Path(__file__)),
        'patch_copy_policy':'Explicit manifest entries only'}
    report['writable_directories_created']=list(writable_dirs)
    report['native_directory_policy']='Precreate full parent hierarchy; official U7mkdir is nonrecursive by default'
    report['audio']={'enabled':True,'music':'Native FMOpl','digital_sfx_sha256':sha(a.sfx_pack),'speech':True,'listening_acceptance':'NOT_TESTED'}
    report['save_policy']='Owner accepted conventional isolation; fresh game required; foreign save imports unsupported'
    (target/'installation-manifest.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'installed_root':str(target),'mod':MOD,'patch_files':report['installed_patch_files']}))


if __name__=='__main__':main()
