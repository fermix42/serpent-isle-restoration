"""Independent source/readback and repeatability checks for the WP4 component."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import struct

from read_world_records import WorldRecords


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--static',type=Path,required=True)
    p.add_argument('--private-selectors',type=Path,required=True)
    p.add_argument('--fixtures',type=Path,required=True)
    p.add_argument('--first',type=Path,required=True)
    p.add_argument('--second',type=Path,required=True)
    a=p.parse_args()
    load=lambda f:json.loads(f.read_text(encoding='utf-8'))
    first,second=load(a.first/'terrain-ifix-stage.json'),load(a.second/'terrain-ifix-stage.json')
    checks=[]
    def check(name,ok):checks.append({'check':name,'pass':bool(ok)})
    check('two fresh conversion output manifests are identical',first==second)
    check('all291 native resources are byte-identical across runs',len(first['output_sha256'])==291 and all((a.first/n).read_bytes()==(a.second/n).read_bytes() for n in first['output_sha256']))
    check('all emitted resources match their declared SHA256',all(hashlib.sha256((a.first/n).read_bytes()).hexdigest()==v for n,v in first['output_sha256'].items()))
    source_map=(a.static/'u7map').read_bytes();source_chunks=(a.static/'u7chunks').read_bytes()
    output_map=(a.first/'u7map').read_bytes();output_chunks=(a.first/'u7chunks').read_bytes()
    check('complete original Map01 terrain pointers retained', (a.first/'map01/u7map').read_bytes()==source_map)
    check('complete original terrain pool prefix retained',output_chunks[:len(source_chunks)]==source_chunks)
    check('native terrain template capacity respected',len(output_chunks)%512==0 and len(output_chunks)//512<=65536)
    mask=(a.private_selectors/'future-ocean-recovery-candidates.bin').read_bytes()
    water=first['terrain']['ocean_native_shape_frame_word']
    selected=unselected=bad_selected=bad_unselected=0
    for sc in range(144):
        for ci in range(256):
            i=sc*256+ci
            original_index=struct.unpack_from('<H',source_map,i*2)[0]
            generated_index=struct.unpack_from('<H',output_map,i*2)[0]
            original=struct.unpack_from('<256H',source_chunks,original_index*512)
            generated=struct.unpack_from('<256H',output_chunks,generated_index*512)
            x,y=sc%12*256+ci%16*16,sc//12*256+ci//16*16
            for t,(before,after) in enumerate(zip(original,generated)):
                if mask[(y+t//16)*3072+x+t%16]:
                    selected+=1;bad_selected+=after!=water
                else:
                    unselected+=1;bad_unselected+=before!=after
    check('all3000606 selected native cells read back as source ocean',selected==3000606 and bad_selected==0)
    check('all6436578 protected/unselected cells retain original values',unselected==6436578 and bad_unselected==0)
    original_records=load(a.fixtures/'m1-world-records-barge-aware.json')['records']
    owners={r['id']:r['map'] for r in load(a.private_selectors/'canonical-root-selectors.json')}
    def identity(r):return r['shape'],r['frame'],tuple(r['world_xyz'])
    for m in [0,1]:
        native=WorldRecords(a.static)
        native.static=a.first if m==0 else a.first/'map01'
        native.read_ifix()
        expected=[r for r in original_records if r['kind']=='IFIX' and owners[r['id']]==m]
        check(f'Map{m} native independent IFIX readback retains all shapes frames XYZ and multiplicities',Counter(map(identity,native.records))==Counter(map(identity,expected)))
        check(f'Map{m} IFIX original record count retained',len(native.records)==first['ifix_root_counts'][m])
    check('component stage is not mislabeled as integrated candidate',not first['installable_candidate'] and (a.first/'.incomplete').is_file())
    report={'pass':all(c['pass'] for c in checks),'scope':'Native-format structural readback and repeatability, no engine gameplay/campaign PASS','checks':checks,'terrain':first['terrain'],'ifix_counts':first['ifix_root_counts']}
    print(json.dumps(report,indent=2))
    return int(not report['pass'])


if __name__=='__main__':raise SystemExit(main())
