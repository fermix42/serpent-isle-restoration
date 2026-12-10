"""Package an accepted native Unbound alpha using Exult's root-CFG ZIP layout.

Only manifest-listed derived mod resources and explicit public documentation are
eligible. Original game/runtime/profile trees are never bulk-archived.
"""
import argparse,hashlib,json,re,struct,subprocess,zipfile
from pathlib import Path,PurePosixPath
from native_resources import read_flex
from mix_rotated_northern_ice import frames

ROOT=Path(__file__).resolve().parents[1]
STAMP=(2026,12,9,0,0,0)
def digest(b):return hashlib.sha256(b).hexdigest()
def encode(v):return (json.dumps(v,indent=2,ensure_ascii=False)+'\n').encode('utf-8')

def main():
 p=argparse.ArgumentParser(description=__doc__)
 for n in ('candidate','game-static','output'):p.add_argument('--'+n,type=Path,required=True)
 a=p.parse_args();out=a.output.resolve();candidate=a.candidate.resolve();static=a.game_static.resolve()
 if out.exists() or not out.is_relative_to(ROOT.parents[1]/'test-output'):raise ValueError('Fresh private workspace output required')
 version=json.loads((ROOT/'packaging/version.json').read_text());commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
 if subprocess.check_output(['git','status','--porcelain','--untracked-files=no'],cwd=ROOT,text=True).strip():raise ValueError('Tracked source must be clean')
 raw=(candidate/'candidate-manifest.json').read_bytes()
 if digest(raw)!=version['accepted_candidate_manifest_sha256']:raise ValueError('Expected owner-accepted candidate')
 m=json.loads(raw);files={};bundled={};fallback={}
 for name,sha in m['output_sha256'].items():
  if not re.fullmatch(r'(?:map01/)?(?:u7map|u7ifix[0-9a-f]{2})|u7chunks|usecode|initgame\.dat|shapes\.vga|tfa\.dat|occlude\.dat',name):raise ValueError('Unexpected resource '+name)
  src=(candidate/'patch'/name).resolve()
  if not src.is_relative_to(candidate/'patch') or src.is_symlink():raise ValueError('Unsafe resource')
  b=src.read_bytes()
  if digest(b)!=sha:raise ValueError('Resource mismatch '+name)
  # Native Map00 IFIX lookup falls back to the original file. Omit byte-identical
  # copies rather than distributing untouched base-game resources.
  if re.fullmatch(r'u7ifix[0-9a-f]{2}',name) and (static/name).read_bytes()==b:fallback[name]=sha
  else:files['sirnative01/patch/'+name]=b;bundled[name]=sha
 if len(bundled)!=268 or len(fallback)!=28:raise ValueError('Unexpected accepted resource inventory')
 shapes=read_flex(files['sirnative01/patch/shapes.vga']);ice=frames(shapes[234]);original=frames(read_flex((static/'shapes.vga').read_bytes())[234]);slots=list(range(26,32))+list(range(58,64))
 if len(ice)!=64 or ice[:26]!=original or not all(ice[i] for i in slots):raise ValueError('Iceberg graphics missing or altered')
 if sum(bool(x) for x in shapes)!=62:raise ValueError('Expected sparse accepted graphics overlay')
 if files['sirnative01/patch/tfa.dat'][702:705]!=(static/'tfa.dat').read_bytes()[702:705]:raise ValueError('Ice footprint metadata differs')
 files['sirnative01.cfg']=b'''<mod_info>
 <display_string>UNBOUND
BY DARK WRAITH DRAGON</display_string>
 <required_version>1.12.1</required_version>
 <patch>__MOD_PATH__/patch</patch>
 <gamedat_path>__MOD_PATH__/gamedat</gamedat_path>
 <savegame_path>__MOD_PATH__</savegame_path>
 <show_display_string>yes</show_display_string>
</mod_info>
'''
 for src,dst in [('packaging/README.txt','README.txt'),('LICENSE','LICENSE.txt'),('NOTICE.md','NOTICE.txt'),('CHANGELOG.md','CHANGELOG.md')]:files['sirnative01/'+dst]=(ROOT/src).read_bytes()
 metadata={'format':1,'project':version['project'],'version':version['version'],'tag':version['tag'],'prerelease':True,'mod_id':'sirnative01','source_commit':commit,'accepted_candidate_manifest_sha256':digest(raw),'minimum_exult':'1.12.1','tested_official_windows_package':'1.12.1-1','full_playthrough_tested':False,'packaged_resource_sha256':bundled,'unchanged_base_IFIX_fallback_sha256':fallback,'iceberg_graphics':{'shape':234,'frames':64,'rotation_frame_slots':slots,'original_frames_unchanged':26,'sparse_populated_shape_entries':62,'sha256':bundled['shapes.vga'],'TFA_sha256':bundled['tfa.dat'],'occlusion_sha256':bundled['occlude.dat']},'saves_settings_engine_full_game_resources_included':False}
 files['sirnative01/release-manifest.json']=encode(metadata)
 out.mkdir(parents=True);name='Serpent-Isle-Unbound-'+version['version'];archive=out/(name+'.zip');dirs={'sirnative01/'}
 for n in files:
  for parent in PurePosixPath(n).parents:
   if str(parent)!='.':dirs.add(str(parent)+'/')
 with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9,allowZip64=False) as z:
  for n in sorted(dirs|set(files)):
   item=zipfile.ZipInfo(n,STAMP);item.create_system=3;item.external_attr=(0o40755 if n.endswith('/') else 0o100644)<<16;item.compress_type=zipfile.ZIP_DEFLATED;z.writestr(item,b'' if n.endswith('/') else files[n],compresslevel=9)
 with zipfile.ZipFile(archive) as z:
  if z.testzip() is not None:raise ValueError('ZIP CRC failure')
  if any(PurePosixPath(n).is_absolute() or '..' in PurePosixPath(n).parts or '\\' in n or ':' in n for n in z.namelist()):raise ValueError('Unsafe ZIP paths')
  if any(z.read(n)!=b for n,b in files.items()):raise ValueError('Archive readback mismatch')
 source=out/(name+'-source.zip');subprocess.run(['git','archive','--format=zip','--prefix=Serpent-Isle-Unbound-source/','--output='+str(source),commit],cwd=ROOT,check=True)
 metadata['zip_sha256']=digest(archive.read_bytes());metadata['source_zip_sha256']=digest(source.read_bytes());metadata['file_entries']=len(files);metadata['directory_entries']=len(dirs);(out/'release-metadata.json').write_bytes(encode(metadata))
 sums=''.join(digest(f.read_bytes())+'  '+f.name+'\n' for f in (archive,source,out/'release-metadata.json'));(out/'SHA256SUMS.txt').write_text(sums,encoding='ascii')
 print(json.dumps({'archive':str(archive),'sha256':metadata['zip_sha256'],'source_commit':commit,'files':len(files),'mod_resources':len(bundled),'original_base_fallbacks':len(fallback),'iceberg_rotation_frames':slots}))

if __name__=='__main__':main()
