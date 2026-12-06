"""Extend the WP4 terrain/IFIX stage with native IREG and opt-in metadata.

Output remains an incomplete private development stage until engine prerequisites
and WP5 usecode migration are integrated. Never launch or install it as a candidate.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from native_resources import read_flex, write_flex, partition_ireg
from read_world_records import WorldRecords

ROOT=Path(__file__).resolve().parents[1]


def canonical(value):
    return (json.dumps(value,sort_keys=True,separators=(',',':'))+'\n').encode()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ['static','private-selectors','fixtures','output']:
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--native-data-only',action='store_true')
    a=p.parse_args()
    # Reuse the validated fresh-output/input guard and native terrain/IFIX stage.
    command=[sys.executable,str(ROOT/'tools/convert_terrain_ifix.py')]
    for name in ['static','private-selectors','fixtures','output']:
        command+=['--'+name,str(getattr(a,name.replace('-','_')))]
    subprocess.run(command,check=True)
    load=lambda f:json.loads(f.read_text(encoding='utf-8'))
    stage=load(a.output/'terrain-ifix-stage.json')
    summary=load(ROOT/'inventory/owner-directed-partition-design.json')
    fixture=load(a.fixtures/'m1-world-records-barge-aware.json')
    owners={r['id']:r['map'] for r in load(a.private_selectors/'canonical-root-selectors.json')}
    transitions=load(ROOT/'inventory/owner-directed-transitions.json')['rows']
    links={r['source_record_id']:r for r in transitions}
    records=defaultdict(list)
    for record in fixture['records']:
        if record['kind']=='IREG':records[record['source']].append(record)
    original=(a.static/'initgame.dat').read_bytes()
    if sha(original)!=stage['input_sha256']['initgame.dat']:
        raise ValueError('Original initgame changed during conversion')
    members=read_flex(original)
    map0=[];map1=[];provenance=[];converted=0;opaque={};seen=set()
    for member in members:
        if not member:
            map0.append(member)
            continue
        if len(member)<13:
            raise ValueError('Truncated original initgame member')
        name=member[:13].split(b'\0')[0].decode('ascii')
        if name in seen:
            raise ValueError('Duplicate original initgame member')
        seen.add(name)
        if name.startswith('u7ireg'):
            sc=int(name[6:],16)
            outputs,bindings,count=partition_ireg(member[13:],records[name],owners,links)
            converted+=count
            for m,data in enumerate(outputs):
                (map0 if m==0 else map1).append(member[:13]+data)
                # Independent original-format parsing verifies every subtree and
                # its container/barge parent relationships after serialization.
                readback=WorldRecords(a.static)
                readback.ireg_list(data,0,sc,name,None,None)
                parsed={r['record_offset']:r for r in readback.records}
                selected=[b for b in bindings if b['map']==m]
                if len(parsed)!=len(selected) or set(parsed)!={b['offset'] for b in selected}:
                    raise ValueError('Native IREG readback count/offset mismatch')
                source_by_output={b['offset']:b['source_id'] for b in selected}
                expected={r['id']:r for r in records[name]}
                for binding in selected:
                    source=expected[binding['source_id']];actual=parsed[binding['offset']]
                    for key in ['shape','frame','world_xyz','shape_class','encoded_length','contained_gump_xy','special_metadata']:
                        if actual.get(key)!=source.get(key):
                            raise ValueError('Native IREG readback changed '+key)
                    for key in ['parent_id','root_id','barge_attachment_id']:
                        value=actual.get(key)
                        normalized=source_by_output[int(value.split(':')[-1],16)] if value else None
                        if normalized!=source.get(key):
                            raise ValueError('Native IREG container/barge identity changed')
                    relative=source['record_offset']
                    before=bytearray(member[13+relative:13+relative+1+source['encoded_length']])
                    link=links.get(source['id'])
                    if link and link['treatment']=='NATIVE_TYPE11':
                        before[5]=(before[5]&0xf0)|11;before[8]=link['destination_map']
                    after=data[binding['offset']:binding['offset']+1+actual['encoded_length']]
                    if bytes(before)!=after:
                        raise ValueError('Native IREG record bytes changed outside approved egg fields')
            provenance.extend(bindings)
        else:
            map0.append(member)
            opaque[name]=sha(member[13:])
    if len(map1)!=144 or converted!=88 or len(provenance)!=36400:
        raise ValueError('Original IREG/transition accounting mismatch')
    for expected in summary['opaque_native_actor_resources']:
        if opaque.get(expected['member'])!=expected['payload_sha256']:
            raise ValueError('Global NPC/schedule payload changed')
    identity={'canonical_root_sha256':stage['canonical_selector_sha256'],
              'contained_sha256':summary['contained_selection_sha256'],
              'ocean_sha256':stage['ocean_selector_sha256'],'transitions_sha256':sha(canonical(transitions))}
    partition_sha=sha(canonical(identity))
    rule_hashes={name:sha((ROOT/'tools'/name).read_bytes()) for name in ['native_resources.py','convert_terrain_ifix.py','convert_initial_world.py']}
    manifest={'format_version':1,'project':'serpent-isle-restoration','partition_sha256':partition_sha,
              'inputs_sha256':sha(canonical(stage['input_sha256'])),
              'generator_rules_sha256':sha(canonical(rule_hashes)),'usecode_abi':1}
    actors=load(ROOT/'inventory/owner-directed-actors.json')['rows']
    schedules=load(ROOT/'inventory/owner-directed-schedules.json')['rows']
    npc={'format_version':1,'partition_sha256':partition_sha,'source_initgame_sha256':sha(original),
         'npc_record_count':len(actors),'npc_maps':{str(r['npc']):r['map'] for r in actors}}
    duties={'format_version':1,'partition_sha256':partition_sha,'source_schedule_sha256':opaque['schedule.dat'],
            'schedule_row_count':len(schedules),'rows':[{'row':r['row'],'npc':r['npc'],'map':r['map']} for r in schedules]}
    if len(npc['npc_maps'])!=356 or len(duties['rows'])!=581:
        raise ValueError('Original actor/duty coverage mismatch')
    map0.append(b'map01'+bytes(8)+write_flex(map1,original[:128]))
    actor_conversion=None;fixup_conversion=None
    if a.native_data_only:
        from stock_initial_actors import convert
        owners={r['npc']:r['map'] for r in actors}
        for i,member in enumerate(map0):
            if member[:13].split(b'\0')[0]==b'npc.dat':
                data,rows=convert(member[13:],a.static,owners)
                map0[i]=member[:13]+data
                actor_conversion={'actors':len(rows),'inventories_preserved_bytes':sum(r['inventory_bytes'] for r in rows)}
        if actor_conversion is None:raise ValueError('Original NPC resource missing')
    else:
        map0.append(b'sirpart.dat'+bytes(2)+canonical(manifest))
    output=write_flex(map0,original[:128])
    if a.native_data_only:
        from stock_static_fixups import apply
        output,fixup_conversion=apply(output,a.static)
    outputs=[('initgame.dat',output)]
    if not a.native_data_only:outputs += [('sirpart.dat',canonical(manifest)),('sirnpc.map',canonical(npc)),('sirsch.map',canonical(duties))]
    for name,data in outputs:
        (a.output/name).write_bytes(data)
        stage['output_sha256'][name]=sha((a.output/name).read_bytes())
    for name,digest in stage['input_sha256'].items():
        if sha((a.static/name).read_bytes())!=digest:
            raise ValueError('Original source changed during conversion')
    (a.output/'ireg-provenance-private.json').write_bytes(canonical(provenance))
    report={'schema_version':1,'stage':'NATIVE_WORLD_COMPONENT_ONLY','installable_candidate':False,
            'native_data_only':a.native_data_only,'native_actor_conversion':actor_conversion,'native_static_fixups':fixup_conversion,
            'terrain_ifix':stage,'partition_sha256':partition_sha,'generator_source_sha256':rule_hashes,
            'ireg_records':len(provenance),'ireg_map_counts':dict(Counter(str(r['map']) for r in provenance)),
            'native_type11_conversions':converted,'native_type7_and_marker_records_unchanged':234,
            'opaque_global_resources_unchanged':{k:v for k,v in opaque.items() if not a.native_data_only or k!='npc.dat'},'npc_assignments':len(actors),'schedule_assignments':len(schedules),
            'native_record_bytes_and_subtree_readback':True,'original_source_files_unchanged':True,
            'not_implemented_by_this_component':['Engine save/NPC/schedule/camera prerequisite integration','WP5 usecode migration','Natural opening and gameplay qualification','Installed candidate handoff']}
    (a.output/'initial-world-stage.json').write_bytes(canonical(report))
    print(json.dumps({k:report[k] for k in ['stage','ireg_records','ireg_map_counts','native_type11_conversions','native_record_bytes_and_subtree_readback']}))
    return 0


if __name__=='__main__':raise SystemExit(main())
