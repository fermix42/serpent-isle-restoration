"""Bound original72B query context through its static native entry/callback contracts."""
import argparse
import hashlib
import json
from pathlib import Path
from native_usecode import descriptors, instructions, intrinsic_ids, read_functions


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('usecode','engine-source','records','selectors','output'):
        p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();raw=a.usecode.read_bytes();desc=descriptors(a.engine_source)
    ids=intrinsic_ids(a.engine_source);fs={f.id:f for f in read_functions(raw)}
    ops={f.id:instructions(f.code,desc) for f in fs.values()}
    local={off:(op,data) for off,op,data in ops[0x72b]}
    queries=[off for off,op,data in ops[0x72b]
             if op==0x38 and int.from_bytes(data[:2],'little')==ids['find_nearby']]
    checks=[]
    def check(name,passed):checks.append({'check':name,'pass':bool(passed)})
    check('All ten72B ordinary queries receive current itemref directly',len(queries)==10
          and all(local[o-1]==(0x3e,b'') and local[o][1][2]==4 for o in queries))
    refs=[(f,off) for f,rows in ops.items() for off,op,data in rows if op==0x1f and data==b'\x2b\x07']
    check('All literal72B references are its four reviewed self callbacks',
          refs==[(0x72b,o) for o in (0x128,0x3de,0x490,0x699)])
    callbacks=(0x135,0x3eb,0x49d,0x6a6)
    check('All four delayed self callbacks target Avatar itemref',all(
        local[o-3]==(0x1f,b'\x9c\xfe') and local[o][0]==0x38
        and local[o][1]==ids['delayed_execute_usecode_array'].to_bytes(2,'little')+b'\x03'
        for o in callbacks))
    direct=[(fid,off) for fid,rows in ops.items() for off,op,data in rows
            if op==0x24 and fs[fid].externs[2*int.from_bytes(data,'little'):2*int.from_bytes(data,'little')+2]==b'\x2b\x07']
    check('No original direct extern caller invokes72B remotely',not direct)
    owners={r['id']:r['map'] for r in json.loads(a.selectors.read_text())}
    records=json.loads(a.records.read_text())['records']
    eggs=[r for r in records if r.get('egg_type')==5 and r.get('data2')==0x72b]
    check('One original Type5 entry belongs to relocated Map01',len(eggs)==1 and owners[eggs[0]['root_id']]==1)
    check('Entry uses native object-placement criterion, not actor stepping',
          len(eggs)==1 and ((eggs[0]['egg_itype']>>4)&7)==6)
    report={'scope':__doc__,'source_sha256':hashlib.sha256(raw).hexdigest(),
            'input_sha256':{k:hashlib.sha256(v.read_bytes()).hexdigest()
                            for k,v in [('records',a.records),('selectors',a.selectors)]},
            'query_sites':[f'72B:{o:03X}' for o in queries],
            'Avatar_callback_sites':[f'72B:{o:03X}' for o in callbacks],
            'entry_egg_ids':[r['id'] for r in eggs], 'checks':checks,
            'interpretation':'Initial local object-placement egg queries use its active scene; delayed queries use Avatar current itemref, including after outbound transfer. Do not bind all callbacks to the initial egg map.',
            'limitations':['Static entry/callback contract, not completed trial or quest branch validation.',
                           'Does not establish arbitrary computed function dispatch or every camera/cached-entry context.'],
            'pass':all(c['pass'] for c in checks)}
    a.output.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'checks':len(checks),'pass':report['pass']}))
    return int(not report['pass'])


if __name__=='__main__':raise SystemExit(main())
