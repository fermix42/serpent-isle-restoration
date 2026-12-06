"""Validate composed candidate resources and reuse independently checked components."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from native_resources import read_flex

ROOT=Path(__file__).resolve().parents[1]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ['static','private-selectors','fixtures','engine-source','first','second']:
        parser.add_argument('--'+name,type=Path,required=True)
    args=parser.parse_args();reports={};checks=[]
    def sha(data):return hashlib.sha256(data).hexdigest()
    def check(name,ok):checks.append({'check':name,'pass':bool(ok)})
    for name,tool,component in [('terrain','validate_terrain_ifix.py','world-component'),
                               ('world','validate_initial_world.py','world-component'),
                               ('usecode','validate_classifier_component.py','gameplay-component')]:
        command=[sys.executable,str(ROOT/'tools'/tool)]
        names=['engine-source','private-selectors'] if name=='usecode' else ['static','private-selectors','fixtures']
        for key in names:command+=['--'+key,str(getattr(args,key.replace('-','_')))]
        if name=='usecode':command+=['--usecode',str(args.static/'usecode')]
        command+=['--first',str(args.first/component),'--second',str(args.second/component)]
        result=subprocess.run(command,check=True,capture_output=True,text=True)
        reports[name]=json.loads(result.stdout)
        if not reports[name]['pass']:raise ValueError('Component validation failed: '+name)
    manifest=json.loads((args.first/'candidate-manifest.json').read_text())
    second=json.loads((args.second/'candidate-manifest.json').read_text())
    patch=args.first/'patch';world=args.first/'world-component'
    check('two complete candidate manifests identical',manifest==second)
    files=manifest['output_sha256']
    check('exact296 native patch resources and no unexpected payloads',len(files)==296 and set(files)=={p.relative_to(patch).as_posix() for p in patch.rglob('*') if p.is_file()} and 'siregg.map' not in files)
    check('all final resources match declared digest and second output',all(sha((patch/n).read_bytes())==h and (patch/n).read_bytes()==(args.second/'patch'/n).read_bytes() for n,h in files.items()))
    world_report=json.loads((world/'initial-world-stage.json').read_text())
    check('composition retains every world resource outside explicit partition marker updates',all((patch/n).read_bytes()==(world/n).read_bytes() for n in world_report['terrain_ifix']['output_sha256'] if n not in ['sirpart.dat','initgame.dat']))
    before=read_flex((world/'initgame.dat').read_bytes());after=read_flex((patch/'initgame.dat').read_bytes())
    marker_indices=[i for i,m in enumerate(before) if m[:13].split(b'\0')[0]==b'sirpart.dat']
    check('native initgame member order and every non-marker payload unchanged',len(marker_indices)==1 and len(before)==len(after) and all(x==y for i,(x,y) in enumerate(zip(before,after)) if i not in marker_indices))
    marker=json.loads((patch/'sirpart.dat').read_text())
    check('one identical ABI2 partition marker in patch and initgame',marker==manifest['partition'] and marker['usecode_abi']==2 and after[marker_indices[0]][13:]==(patch/'sirpart.dat').read_bytes())
    check('actor and original-duty map metadata bind the composed partition',all(json.loads((patch/n).read_text())['partition_sha256']==marker['partition_sha256'] for n in ['sirnpc.map','sirsch.map']))
    check('all generator and inventory input hashes match actual sources',all(sha((ROOT/'tools'/n).read_bytes())==h for n,h in manifest['generator_source_sha256'].items()) and all(sha((ROOT/n).read_bytes())==h for n,h in manifest['inventory_source_sha256'].items()))
    check('all engine code-generation input hashes match actual sources',all(sha((args.engine_source/n).read_bytes())==h for n,h in manifest['engine_codegen_input_sha256'].items()))
    check('installed usecode is exactly the sparse patch preserving accepted native overrides',(patch/'usecode').read_bytes()==(args.first/'gameplay-component/usecode-patch').read_bytes())
    check('candidate explicitly excludes campaign and release acceptance',manifest['campaign_fidelity']=='NOT_QUALIFIED' and not manifest['release_ready'] and not (args.first/'.incomplete').exists())
    result={'scope':'Integrated native resource composition and independent component readback; not campaign qualification',
        'pass':all(c['pass'] for c in checks),'composition_checks':checks,'component_reports':reports,
        'structural_checks':len(checks)+sum(len(r['checks']) for r in reports.values()),
        'candidate_manifest_sha256':sha((args.first/'candidate-manifest.json').read_bytes()),'patch_files':len(files)}
    print(json.dumps(result,indent=2));return int(not result['pass'])


if __name__=='__main__':raise SystemExit(main())
