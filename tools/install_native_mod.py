"""Install native Restoration resources into an existing conventional mod list.

Never replaces an existing mod, engine, configuration, or save. The descriptor is
written last so an incomplete copy is not offered in the game menu.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--candidate',type=Path,required=True)
    p.add_argument('--mods',type=Path,required=True)
    a=p.parse_args();base=a.mods.resolve();target=base/'sirnative01';descriptor=base/'sirnative01.cfg'
    if not base.is_dir() or target.exists() or descriptor.exists():raise ValueError('Existing mod directory required; target mod must be absent')
    manifest=json.loads((a.candidate/'candidate-manifest.json').read_text());source=(a.candidate/'patch').resolve()
    if manifest['private_runtime_metadata'] or manifest['fork_intrinsic_arguments']:raise ValueError('Expected conventional native candidate')
    for name,digest in manifest['output_sha256'].items():
        path=(source/name).resolve()
        if not path.is_relative_to(source) or sha(path)!=digest:raise ValueError('Candidate digest/path mismatch: '+name)
    target.mkdir(exist_ok=False)
    for name,digest in manifest['output_sha256'].items():
        destination=(target/'patch'/name).resolve()
        if not destination.is_relative_to(target.resolve()):raise ValueError('Output escapes mod directory')
        destination.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source/name,destination)
        if sha(destination)!=digest:raise ValueError('Installed resource mismatch: '+name)
    shutil.copyfile(a.candidate/'candidate-manifest.json',target/'candidate-manifest.json')
    (target/'PLAYTEST.txt').write_text('Serpent Isle Restoration playtest. Select this mod in the normal game menu.\nStart a fresh game. Foreign save imports are unsupported.\nUses your existing engine graphics and audio settings.\nOfficial Exult compatibility and full campaign fidelity remain separate acceptance gates.\n')
    descriptor_text='''<mod_info>
 <display_string>Serpent Isle Restoration (Playtest)</display_string>
 <required_version>1.12.1</required_version>
 <patch>__MOD_PATH__/patch</patch>
 <gamedat_path>__MOD_PATH__/gamedat</gamedat_path>
 <savegame_path>__MOD_PATH__</savegame_path>
 <show_display_string>yes</show_display_string>
</mod_info>
'''
    with descriptor.open('x') as f:f.write(descriptor_text)
    report={'mod_id':'sirnative01','display_name':'Serpent Isle Restoration (Playtest)','patch_files_verified':len(manifest['output_sha256']),'candidate_manifest_sha256':sha(a.candidate/'candidate-manifest.json'),'engine_replaced':False,'config_changed':False,'saves_copied':False,'native_official_mod_resources':True}
    (target/'restoration-install.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))


if __name__=='__main__':main()
