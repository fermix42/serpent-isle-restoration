"""Validate curated research contracts without requiring original game assets."""
import ast,json,pathlib,re,sys

ROOT=pathlib.Path(__file__).resolve().parents[1]
def read(name):return json.loads((ROOT/name).read_text(encoding='utf-8'))
def main():
 checks=[]
 def check(name,value):
  checks.append({'check':name,'pass':bool(value)})
 data={p:read(p) for p in ['inventory/regions.json','inventory/transitions.json','inventory/movement-sites.json','inventory/architectural-candidates.json','inventory/computed-player-travel.json','inventory/script-sources.json','tracking/project.json']}
 regions=data['inventory/regions.json']['regions'];transitions=data['inventory/transitions.json']['teleport_eggs'];moves=data['inventory/movement-sites.json']['sites'];candidates=data['inventory/architectural-candidates.json']['candidates'];computed=data['inventory/computed-player-travel.json']['sites'];functions=data['inventory/script-sources.json']['moving_functions']
 for label,rows,count in [('regions',regions,45),('transitions',transitions,322),('movements',moves,263),('candidates',candidates,1391),('computed player sites',computed,21)]:
  check(label+' count',len(rows)==count);check(label+' IDs unique',len({r['id'] for r in rows})==count)
 check('moving function count',len(functions)==136)
 check('coordinate/marker partition',sum(t['mode']=='coordinate' for t in transitions)==312 and sum(t['mode']=='marker' for t in transitions)==10)
 check('candidate references exist',all(c in {r['id'] for r in candidates} for u in regions for c in u['architectural_candidate_ids']))
 check('movement function references exist',{m['function'] for m in moves}=={f['function'] for f in functions})
 check('function sites reconcile',{s for f in functions for s in f['move_site_ids']}=={m['id'] for m in moves})
 check('computed sites reconcile',{s['id'] for s in computed}<={m['id'] for m in moves})
 check('region transition references exist',all(u in {r['id'] for r in regions} for t in transitions for u in t['review_units']))
 check('source XYZ ranges',all(len(t['source_xyz'])==3 and all(0<=n<3072 for n in t['source_xyz'][:2]) and 0<=t['source_xyz'][2]<=255 for t in transitions))
 check('all directed transitions have treatment',all(t['directionality'] and t['treatment'] for t in transitions))
 check('all movement sites have treatment',all(s['directionality'] and s['review_treatment'] for s in moves))
 check('specific computed semantics',all(s['static_resolution']['destination_semantics'] for s in computed))
 groups_path=ROOT/'inventory/transition-groups.json'
 if groups_path.exists():
  groups=read('inventory/transition-groups.json')['groups'];by_id={t['id']:t for t in transitions}
  directed=[id for g in groups for id in g['directed_sources']]
  check('transition group IDs unique',len({g['id'] for g in groups})==len(groups))
  check('paired sources are distinct and nonduplicated',all(len(g['directed_sources'])==2 for g in groups) and len(directed)==len(set(directed)))
  check('paired sources exist and were observed',all(id in by_id and by_id[id]['runtime_status']=='OBSERVED_NATIVE_ARRIVAL' for id in directed))
  def reciprocal(g):
   a,b=(by_id[id] for id in g['directed_sources'])
   def near(a,b):
    if a['mode']!='coordinate' or not a['destination']:return False
    destination=[int(v,16) for v in a['destination'].split(',')]
    return max(abs(destination[n]-b['source_xyz'][n]) for n in [0,1])<=4
   return near(a,b) and near(b,a)
  check('reciprocal landing relationship matches authored coordinates',all(reciprocal(g) for g in groups))
 arrival_path=ROOT/'inventory/arrival-egg-audit.json'
 if arrival_path.exists():
  from audit_arrival_eggs import audit
  arrival=read('inventory/arrival-egg-audit.json')
  check('arrival audit reproducible from all transition records',arrival==audit(transitions))
  check('arrival audit IDs reconcile',sorted(r['id'] for r in arrival['records'])==sorted(t['id'] for t in transitions))
 residual_path=ROOT/'inventory/residual-features.json'
 if residual_path.exists():
  residual=read('inventory/residual-features.json')['components']
  candidate_ids={c['id'] for c in candidates}
  check('residual features cover197 unique candidates',len(residual)==197 and len({r['id'] for r in residual})==197 and all(r['id'] in candidate_ids for r in residual))
  check('residual terrain counts reconcile',all(sum(r['terrain_shape_counts'].values())==r['floor_tiles'] for r in residual))
 proposal_path=ROOT/'inventory/residual-ownership-proposal.json'
 if proposal_path.exists():
  proposal=read('inventory/residual-ownership-proposal.json');rows=proposal['components']
  groups={g['id'] for g in proposal['groups']}
  check('all197 residual ownership recommendations reconcile',len(rows)==197 and {r['id'] for r in rows}=={r['id'] for r in residual} and all(r['proposed_map'] in (0,1) and r['group'] in groups for r in rows))
  check('ownership proposals retain approval and boundary gates',all(r['approval']=='PENDING' and r['boundary_status']=='NOT_YET_SPECIFIED' for r in rows))
  features={r['id']:r for r in residual}
  inert=[features[r['id']] for r in rows if r['group']=='INERT_GEOMETRY_RETAIN']
  check('retained inert geometry has no indexed authored travel or actors',len(inert)==34 and all(not r['portal_sources'] and not r['portal_arrivals'] and not r['trigger_functions'] and not r['initial_actor_count'] and not r['schedule_record_count'] and not r['script_destination_count'] for r in inert))
  check('ownership proposal context components exist',all(p in candidate_ids for r in rows for p in r['context_component_ids']))
 off_path=ROOT/'inventory/off-envelope-dispositions-proposal.json'
 if off_path.exists():
  off=read('inventory/off-envelope-dispositions-proposal.json')['transitions'];byid={t['id']:t for t in transitions}
  check('all34 off-envelope transition proposals reconcile',len(off)==34 and len({t['id'] for t in off})==34 and {t['id'] for t in off}=={t['id'] for t in transitions if not t['review_units']})
  check('off-envelope proposals preserve original directed coordinates',all(t['source_xyz']==byid[t['id']]['source_xyz'] and t['destination_hex_xy']==byid[t['id']]['destination'] and t['destination_z']==byid[t['id']]['destination_z'] for t in off))
  check('intermap proposals correspond to different endpoint maps',all((t['treatment']=='CONVERT_TO_NATIVE_INTERMAP_TYPE11')==(t['proposed_source_map']!=t['proposed_destination_map']) for t in off if t['proposed_destination_map'] is not None))
 intrinsic_path=ROOT/'inventory/spatial-intrinsic-sites.json'
 if intrinsic_path.exists():
  intrinsic=read('inventory/spatial-intrinsic-sites.json')
  sites=intrinsic['sites']
  check('intrinsic discovery reconciles original function and movement counts',intrinsic['counts']['functions']==1237 and {s['id'] for s in sites if s['intrinsic']=='move_object'}=={s['id'] for s in moves})
  check('intrinsic site IDs unique and counts consistent',len(sites)==len({s['id'] for s in sites})==intrinsic['counts']['indexed_sites'])
 movement_path=ROOT/'inventory/movement-dispositions.json'
 if movement_path.exists():
  from build_movement_dispositions import build
  movement=read('inventory/movement-dispositions.json');rows=movement['sites'];old={r['id']:r for r in moves}
  origins=read('inventory/computed-origin-analysis.json');overrides=read('inventory/computed-origin-overrides.json')['overrides'];rules={r['id'] for r in read('inventory/movement-correction-rules.json')['rules']}
  check('all263 movement dispositions preserve identities and literal destinations',len(rows)==263 and len({r['id'] for r in rows})==263 and {r['id'] for r in rows}==set(old) and all(r['target']==old[r['id']]['target'] and r['destination_xyz']==old[r['id']]['direct_literal_destination'] for r in rows))
  check('all105 computed origins reconcile with original site coverage',{r['id'] for r in origins['sites']}=={r['id'] for r in moves if r['direct_literal_destination'] is None} and len(origins['sites'])==105)
  check('computed diagnostics have explicit original-source review',all(not r['analysis_diagnostics'] or r['id'] in overrides for r in origins['sites']))
  position_ids={r['id'] for r in sites if r['intrinsic']=='get_object_position'}
  check('movement rules and captured-position references exist',all(r['rule'] in rules and all(p in position_ids for p in r.get('capture_sites',[])) for r in rows))
  check('computed provenance matches audited original source hash',origins['source_sha256']==intrinsic['source_sha256'])
  check('movement dispositions reproduce from curated analysis and reviews',movement==build())
 check('eight linked work packages',len(data['tracking/project.json']['issues'])==8)
 prohibited={'.dat','.flx','.vga','.sav','.cfg','.exe','.dll','.zip','.log','.pdb'}
 files=[p for p in ROOT.rglob('*') if p.is_file() and not any(x in {'.git','local','__pycache__'} for x in p.relative_to(ROOT).parts)]
 check('no original/binary/private payload suffixes',all(p.suffix.lower() not in prohibited for p in files))
 raw_keys={'floor_spans','original_source_excerpt','position_expression_tail','prior_local_definitions','instruction_context','initial_npcs','game_time_events','equipment','gumps'}
 def contains_raw(v):
  if isinstance(v,dict):return bool(set(v)&raw_keys) or any(contains_raw(x) for x in v.values())
  if isinstance(v,list):return any(contains_raw(x) for x in v)
  return False
 check('no prohibited raw snapshot/disassembly fields',all(not contains_raw(json.loads(p.read_text(encoding='utf-8'))) for p in files if p.suffix=='.json'))
 broken=[]
 for p in files:
  if p.suffix=='.py':ast.parse(p.read_text(encoding='utf-8'),filename=str(p))
  if p.suffix!='.md':continue
  for target in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
   if '://' in target or target.startswith(('#','mailto:')):continue
   path=target.split('#')[0]
   if path and not (p.parent/path).exists():broken.append(str(p.relative_to(ROOT))+':'+target)
 check('local Markdown links resolve',not broken)
 report={'pass':all(c['pass'] for c in checks),'checks':checks,'broken_links':broken,'files_checked':len(files)}
 print(json.dumps(report,indent=2));return 0 if report['pass'] else 1
if __name__=='__main__':sys.exit(main())
