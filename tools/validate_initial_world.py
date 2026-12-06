"""Read back nested native initgame and exact IREG canonical provenance."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

from native_resources import read_flex
from read_world_records import WorldRecords


def members(data):
    result={}
    for member in read_flex(data):
        if not member:continue
        name=member[:13].split(b'\0')[0].decode('ascii')
        if name in result:raise ValueError('Duplicate native initgame member')
        result[name]=member[13:]
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ['static','private-selectors','fixtures','first','second']:
        p.add_argument('--'+n,type=Path,required=True)
    a=p.parse_args();load=lambda p:json.loads(p.read_text(encoding='utf-8'))
    report=load(a.first/'initial-world-stage.json');other=load(a.second/'initial-world-stage.json')
    original=members((a.static/'initgame.dat').read_bytes())
    generated=members((a.first/'initgame.dat').read_bytes())
    secondary=members(generated['map01'])
    fixture=load(a.fixtures/'m1-world-records-barge-aware.json')['records']
    expected={r['id']:r for r in fixture if r['kind']=='IREG'}
    provenance=load(a.first/'ireg-provenance-private.json')
    owners={r['id']:r['map'] for r in load(a.private_selectors/'canonical-root-selectors.json')}
    checks=[]
    def check(name,ok):checks.append({'check':name,'pass':bool(ok)})
    check('two fresh initial-world stage manifests identical',report==other)
    check('all295 native/metadata outputs byte-identical',len(report['terrain_ifix']['output_sha256'])==295 and all((a.first/n).read_bytes()==(a.second/n).read_bytes() for n in report['terrain_ifix']['output_sha256']))
    check('private provenance is deterministic',provenance==load(a.second/'ireg-provenance-private.json'))
    check('all36400 IREG source identities represented exactly once',len(provenance)==len({r['source_id'] for r in provenance})==len(expected)==36400 and {r['source_id'] for r in provenance}==set(expected))
    check('every IREG descendant and world root follows canonical ownership',all(r['map']==owners[expected[r['source_id']]['root_id']] for r in provenance))
    for m,archive in [(0,generated),(1,secondary)]:
        decoded=[]
        for sc in range(144):
            name=f'u7ireg{sc:02x}'
            world=WorldRecords(a.static);world.ireg_list(archive[name],0,sc,name,None,None)
            bindings={r['offset']:r['source_id'] for r in provenance if r['map']==m and expected[r['source_id']]['source']==name}
            if set(bindings)!={r['record_offset'] for r in world.records}:raise ValueError('Readback offsets differ')
            decoded.extend((expected[bindings[r['record_offset']]],r) for r in world.records)
        check(f'Map{m} native IREG counts match original ownership',len(decoded)==sum(owners[r['root_id']]==m for r in expected.values()))
        check(f'Map{m} native shape/frame/XYZ and contained coordinates preserved',all(all(source.get(k)==actual.get(k) for k in ['shape','frame','world_xyz','contained_gump_xy']) for source,actual in decoded))
        check(f'Map{m} root/contained/barge record cardinalities preserved',Counter((r['parent_id'] is None,bool(r.get('barge_attachment_id'))) for r,_ in decoded)==Counter((r['parent_id'] is None,bool(r.get('barge_attachment_id'))) for r in expected.values() if owners[r['root_id']]==m))
    check('one original global NPC resource unchanged',generated['npc.dat']==original['npc.dat'] and 'npc.dat' not in secondary)
    check('one original global schedule resource unchanged',generated['schedule.dat']==original['schedule.dat'] and 'schedule.dat' not in secondary)
    check('all opaque original initgame resources byte-preserved',all(generated[n]==data for n,data in original.items() if not n.startswith('u7ireg')))
    marker=json.loads(generated['sirpart.dat']);npc=load(a.first/'sirnpc.map');schedule=load(a.first/'sirsch.map')
    check('archive and patch partition marker identical',generated['sirpart.dat']==(a.first/'sirpart.dat').read_bytes())
    check('initial actor and schedule metadata bind same partition',npc['partition_sha256']==schedule['partition_sha256']==marker['partition_sha256']==report['partition_sha256'])
    check('all356 actors and581 duties represented once',len(npc['npc_maps'])==npc['npc_record_count']==356 and len(schedule['rows'])==len({r['row'] for r in schedule['rows']})==schedule['schedule_row_count']==581)
    check('native88 egg conversions accounted with234 unchanged links',report['native_type11_conversions']==88 and report['native_type7_and_marker_records_unchanged']==234 and report['native_record_bytes_and_subtree_readback'])
    check('stage remains explicitly incomplete and not installed',not report['installable_candidate'] and (a.first/'.incomplete').is_file())
    result={'pass':all(c['pass'] for c in checks),'scope':'Native-format initial world readback/identity/repeatability; no engine gameplay or campaign certification','checks':checks,
            'ireg_records':len(expected),'ireg_maps':report['ireg_map_counts'],'canonical_world_ireg_roots':sum(r['parent_id'] is None for r in expected.values()),
            'contained_records':sum(r['parent_id'] is not None for r in expected.values()),'barge_world_attachments':sum(bool(r.get('barge_attachment_id')) for r in expected.values()),
            'output_fingerprints':{n:hashlib.sha256((a.first/n).read_bytes()).hexdigest() for n in ['initgame.dat','sirpart.dat','sirnpc.map','sirsch.map']}}
    print(json.dumps(result,indent=2));return int(not result['pass'])


if __name__=='__main__':raise SystemExit(main())
