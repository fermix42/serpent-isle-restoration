"""Read back the conventional spatial candidate; retain unchanged world evidence."""
import argparse,hashlib,json
from collections import Counter
from pathlib import Path
from native_usecode import read_functions,descriptors,instructions,intrinsic_table


def main():
 p=argparse.ArgumentParser(description=__doc__)
 for k in ('first','second','prior','engine-source','usecode'):p.add_argument('--'+k,type=Path,required=True)
 a=p.parse_args();checks=[];sha=lambda b:hashlib.sha256(b).hexdigest()
 def check(name,ok):checks.append({'check':name,'pass':bool(ok)})
 m=json.loads((a.first/'candidate-manifest.json').read_text());other=json.loads((a.second/'candidate-manifest.json').read_text())
 check('two independent native manifests match',m==other)
 files={f.relative_to(a.first/'patch').as_posix():sha(f.read_bytes())for f in(a.first/'patch').rglob('*')if f.is_file()}
 files2={f.relative_to(a.second/'patch').as_posix():sha(f.read_bytes())for f in(a.second/'patch').rglob('*')if f.is_file()}
 prior={f.relative_to(a.prior/'patch').as_posix():sha(f.read_bytes())for f in(a.prior/'patch').rglob('*')if f.is_file()}
 check('all293 actual payload hashes match both manifests',files==files2==m['output_sha256']and len(files)==293)
 check('accepted world and all292 non-Usecode resources remain byte-identical',files.keys()==prior.keys()and [f for f in files if files[f]!=prior[f]]==['usecode'])
 root=Path(__file__).resolve().parents[1]
 check('generator source files match exact recorded provenance',all(sha((root/'tools'/n).read_bytes())==v for n,v in m['generator_source_sha256'].items()))
 check('official opcode and intrinsic source hashes match',all(sha((a.engine_source/n).read_bytes())==v for n,v in m['official_codegen_sha256'].items()))
 check('no fork-only resource protocol emitted',not any(Path(f).name in('sirpart.dat','sirnpc.map','sirsch.map','sirsched.dat')for f in files))
 report=json.loads((a.first/'gameplay-component/movement-component.json').read_text());placement=report['spatial_placements']
 original={f.id:f for f in read_functions(a.usecode.read_bytes())};out={f.id:f for f in read_functions((a.first/'gameplay-component/usecode').read_bytes())};desc=descriptors(a.engine_source);table=intrinsic_table(a.engine_source)
 sites={f'{fid:03X}:{off:03X}':table[int.from_bytes(d[:2],'little')]for fid,f in original.items()for off,op,d in instructions(f.code,desc)if op in(0x38,0x39)and table[int.from_bytes(d[:2],'little')]in('create_new_object2','update_last_created')}
 rows={r['site']:r for r in placement['rows']}
 check('all485 syntactic creation and placement identities reconciled once',len(rows)==len(placement['rows'])==485 and set(rows)==set(sites)and all(rows[k]['intrinsic']==v for k,v in sites.items()))
 check('no unresolved creation or placement disposition',not any('REVIEW_REQUIRED'in r['disposition']for r in rows.values()))
 check('all263 original moves remain accounted and dormant bodies preserved',report['applied_sites']==261 and report['preserved_dormant_sites']==2 and not report['unresolved_sites']and all(out[f].encode()==original[f].encode()for f in(0x8f2,0x8f7)))
 check('original strings and external references remain unchanged',all(f.data==out[i].data and f.externs==out[i].externs for i,f in original.items()))
 check('only accepted classifier/shared-helper argument extensions remain',all(out[i].args==f.args+(1 if i in(0x993,0x9ac)else 0)for i,f in original.items()))
 valid=True;native=True
 for f in out.values():
  decoded=instructions(f.code,desc);bounds={o for o,p,d in decoded}|{len(f.code)}
  for off,op,data in decoded:
   kind=desc[op][2]
   if kind in ('op_relative_jump','op_unconditional_jump','op_argnum_reljump','op_immed_and_relative_jump','op_sloop','op_relative_jump32','op_uncond_jump32','op_argnum_reljump32','op_immedreljump32','op_sloop32'):
    width=4 if kind.endswith('32')else 2;valid &= off+1+len(data)+int.from_bytes(data[-width:],'little',signed=True)in bounds
   if op in(0x38,0x39):native &= int.from_bytes(data[:2],'little')in table and (table[int.from_bytes(data[:2],'little')]not in('set_new_schedules','find_nearby')or data[2]==4)
 check('every emitted branch targets a native instruction boundary',valid)
 check('only official native intrinsic IDs and schedule/query arities used',native)
 old={f.id:f for f in read_functions((a.prior/'patch/usecode').read_bytes())};final={f.id:f for f in read_functions((a.first/'patch/usecode').read_bytes())}
 check('accepted geography lookup camera composition and all17 mirror creations unchanged',all(old[i].encode()==final[i].encode()for i in(0xa101,0xa102,0xa103,0x3a6)))
 result={'scope':__doc__,'pass':all(x['pass']for x in checks),'checks':checks,'placement_dispositions':dict(Counter(r['disposition']for r in rows.values())),'payload_usecode_sha256':files['usecode'],'runtime_campaign_certification':False}
 print(json.dumps(result,indent=2));return int(not result['pass'])

if __name__=='__main__':raise SystemExit(main())
