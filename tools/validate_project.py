"""Validate curated research contracts without requiring original game assets."""
import ast,hashlib,json,pathlib,re,sys

ROOT=pathlib.Path(__file__).resolve().parents[1]
def read(name):return json.loads((ROOT/name).read_text(encoding='utf-8'))
def main():
 checks=[]
 def check(name,value):
  checks.append({'check':name,'pass':bool(value)})
 approved_monitor=read('inventory/approved-monitor-retention.json');approved_ids=set(approved_monitor['component_ids'])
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
  check('ownership proposals retain approval and boundary gates',all((r['id'] in approved_ids and r['approval']=='OWNER_APPROVED_O1_OPTION_A' and r['proposed_map']==0) or (r['id'] not in approved_ids and r['approval']=='PENDING' and r['boundary_status'] in {'NOT_YET_SPECIFIED','LOW_LAYER_SECTOR_RECIPE_SPECIFIED; ROOF_TERRAIN_NATIVE_CLOSURE_PENDING'}) for r in rows))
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
 if (ROOT/'inventory/entrance-cut-proposals.json').exists():
  cuts=read('inventory/entrance-cut-proposals.json');sectors=read('inventory/monitor-sector-closure-proposal.json')
  rows=cuts['entrances'];reports=sectors['sectors']
  check('every proposed entrance has one low-layer closure audit',{r['id'] for r in rows}=={r['entrance'] for r in reports} and len(rows)==len(reports))
  semantic=hashlib.sha256(json.dumps(cuts,sort_keys=True,separators=(',',':')).encode()).hexdigest()
  check('closure audit matches current semantic cut definitions',semantic==sectors['cut_definitions_semantic_sha256'])
  check('cut entry and exit planes are separated and reciprocal',all(r['entry']['source_x']!=r['exit']['source_x'] and r['entry']['source_map']==r['exit']['destination_map'] and r['entry']['destination_map']==r['exit']['source_map'] and r['entry']['y_inclusive']==r['exit']['y_inclusive'] for r in rows))
  check('low-layer selection remains proposed and root hashes recorded',all(len(r['root_id_set_sha256'])==64 and r['low_root_candidates']>0 and r['closed_floor_cells']>=r['base_floor_cells'] and 'PENDING' in r['status'] for r in reports))
  evidence=read('validation/cut-collars-20261205.json')
  check('collar arrival counts and preservation reconcile',evidence['assertions']==sum(len(r['targets']) for r in evidence['observed_native_arrivals']) and evidence['failures']==0 and all(r['pass'] for r in evidence['observed_native_arrivals']) and evidence['protection']['unchanged'])
  barriers=read('inventory/barrier-adjacency.json');b=barriers['barriers'];bc=barriers['counts']
  check('typed barrier identities and counts reconcile',len(b)==len({r['root_id'] for r in b})==bc['candidates']==1065 and sum(bc['roles'].values())==len(b) and sum(r['raw_tfa_door_flag'] for r in b)==bc['flagged']==820)
  schedule=read('validation/schedule-encoding-20261205.json');sc=schedule['counts']
  check('all original schedule rows reconcile without reactivating unused actors',sc['rows_for_active_npcs']+sc['rows_for_unused_npcs']==sc['schedule_rows']==581 and sc['mismatching_npc_lists']==len(schedule['mismatching_npc_ids'])==0)
  fixes=read('inventory/native-map-fixups.json')
  check('native load and hatch fixup manifest preserves reviewed coverage',fixes['count']==len(fixes['fixups'])==13 and fixes['hatch_rule_count']==len(fixes['hatch_rules'])==8 and all(len(r['initial_egg_ids'])==1 for r in fixes['hatch_rules']))
  check('sector barrier and native fixup records share one input fixture',sectors['source_sha256']['records']==barriers['record_fixture_sha256']==fixes['original_fixture_sha256'])
 if (ROOT/'inventory/component-ownership-proposal.json').exists():
  import build_component_ownership as component_builder
  component=read('inventory/component-ownership-proposal.json');cr=component['components']
  check('explicit component recommendations cover all1391 original candidates',{r['id'] for r in cr}=={r['id'] for r in candidates} and len(cr)==1391 and all(r['approval']==('OWNER_APPROVED_O1_OPTION_A' if r['id'] in approved_ids else 'PENDING') for r in cr))
  check('component recommendations reproduce established scope policies',component==component_builder.build())
  part=read('inventory/partition-layer-audit.json');upper=read('inventory/upper-layer-audit.json');layer=read('inventory/root-layer-rules-proposal.json');barge=read('validation/barge-member-correction-20261205.json')
  check('global partition audit uses current component policy',part['ownership_semantic_sha256']==hashlib.sha256(json.dumps(component,sort_keys=True,separators=(',',':')).encode()).hexdigest())
  check('global assembly audit uses current root rules',part['root_rules_semantic_sha256']==hashlib.sha256(json.dumps(layer,sort_keys=True,separators=(',',':')).encode()).hexdigest())
  check('tiny component recommendations and fixed-anchor coverage reconcile',sum(part['tiny_component_counts'].values())+len(approved_ids-{r['id'] for r in cr})==7894 and part['fixed_anchor_checks']==1737 and not part['unseeded_tiny_fixed_anchors'])
  tags=['LOW_NO_CLASSIFIED_FLOOR_CONTACT','LOW_MAP1','LOW_MAP0','LOW_MIXED_MAPS','HIGH_MAP1','HIGH_NO_CLASSIFIED_FLOOR_CONTACT','HIGH_MAP0','HIGH_MIXED_MAPS']
  check('world-root census accounts separately for barge world members',sum(part['root_counts'][k] for k in tags)==barge['counts']['corrected_roots']==292817 and part['root_counts']['BARGE_ASSEMBLY_WORLD_ROOTS']==barge['counts']['barge_assemblies']+barge['counts']['listed_world_members']==32 and all(barge['checks'].values()))
  check('upper layer and common-root reports share input and counts',sum(upper['counts'].values())==part['root_counts']['HIGH_MAP1_NON_MOUNTAIN']==6192 and upper['input_sha256']['records']==part['input_sha256']['records']==barge['fixture_sha256']['corrected']==sectors['source_sha256']['records'])
  exception_ids=[rid for g in layer['upper_exception_groups'] for rid in g['root_ids']]
  check('all58 upper exception roots have nonduplicated proposed treatment',len(exception_ids)==len(set(exception_ids))==layer['upper_exception_count']==sum(upper['counts'].values())-upper['counts']['ANCHOR_BELOW_STORED_ROOF']+6)
  native=read('validation/native-roof-xy-comparison-20261205.json');comparison=native['comparison'];historical=read('validation/world-record-floor-reproduction-20261205.json')
  check('native coverage delta is bounded and fixed-anchor membership unchanged',native['floor_cells']==historical['floor_cells']-comparison['missing_cells']+comparison['extra_cells'] and sum(r['removed_cells'] for r in comparison['affected_historical_components'])==comparison['missing_cells']==1027 and comparison['extra_cells']==28 and comparison['fixed_anchors_checked']==1737 and not comparison['fixed_anchor_membership_changes'])
 if (ROOT/'inventory/transition-dispositions-proposal.json').exists():
  matrix=read('inventory/transition-dispositions-proposal.json');mr=matrix['transitions'];mi={r['id']:r for r in mr};original={r['id']:r for r in transitions}
  check('all322 proposed transitions preserve original identities and observations',len(mr)==len(mi)==322 and set(mi)==set(original) and all(r['source_xyz']==original[r['id']]['source_xyz'] and r['mode']==original[r['id']]['mode'] and r['runtime_status']==original[r['id']]['runtime_status'] and r['approval']=='PENDING' for r in mr))
  coords=[r for r in mr if r['mode']=='coordinate'];markers=[r for r in mr if r['mode']=='marker']
  check('all312 coordinate destinations preserve original XYZ',len(coords)==312 and all(r['destination_xyz']==[int(v,16) for v in original[r['id']]['destination'].split(',')]+[original[r['id']]['destination_z']] for r in coords))
  check('all322 activation criteria distance selector and direction remain explicit',all(all(r['preserve'][k]==original[r['id']][k] for k in ('criteria','activation_distance','directionality')) and r['preserve']['original_coordinate_or_marker_selector']==original[r['id']]['quality'] for r in mr))
  check('coordinate map treatments reconcile without pending numeric endpoints',all(r['source_binding']['map'] in (0,1) and r['destination_binding']['map'] in (0,1) and ((r['treatment']=='CONVERT_TO_NATIVE_INTERMAP_TYPE11')==(r['source_binding']['map']!=r['destination_binding']['map'])) for r in coords) and sum(r['treatment']=='CONVERT_TO_NATIVE_INTERMAP_TYPE11' for r in coords)==83 and sum(r['treatment']=='KEEP_NATIVE_TYPE7_ON_MAP1' for r in coords)==223 and sum(r['treatment']=='KEEP_NATIVE_TYPE7_ON_MAP0' for r in coords)==6)
  check('marker proposals preserve eight same-map links and two original no-ops',len(markers)==10 and sum(r['treatment']=='KEEP_NATIVE_SAME_MAP_MARKER' for r in markers)==8 and all((len(r['destination_binding'].get('initial_matches',[]))==1 and r['source_binding']['map']==r['destination_binding']['map']) if r['treatment']=='KEEP_NATIVE_SAME_MAP_MARKER' else (r['treatment']=='PRESERVE_ORIGINAL_UNMATCHED_MARKER_NOOP' and r['destination_binding']['map'] is None) for r in markers))
  check('all34 off-envelope proposals and review flags remain represented',all(mi[r['id']]['source_binding']['map']==r['proposed_source_map'] and mi[r['id']]['destination_binding']['map']==r['proposed_destination_map'] and mi[r['id']]['inherited_review_flags']==r['flags'] for r in off))
  reviews=read('inventory/transition-endpoint-reviews.json')['areas']
  check('all26 contextual endpoint reviews applied',sum(len(r['bindings']) for r in reviews)==26 and all(mi[b['transition']][b['endpoint']+'_binding']['map']==r['proposed_map'] for r in reviews for b in r['bindings']))
  check('seven Silver Seed native stair dependencies stay type7 Map1',all(mi[k]['treatment']=='KEEP_NATIVE_TYPE7_ON_MAP1' and mi[k]['native_hatch_dependency'] for k in ('T-312','T-313','T-314','T-315','T-316','T-321','T-322')))
  policies={'endpoint':'transition-endpoint-reviews','component':'component-ownership-proposal','off_envelope':'off-envelope-dispositions-proposal','crosswalk':'native-coverage-crosswalk-proposal','anchor':'spatial-anchor-reviews'}
  check('transition policy provenance matches current semantic inputs',all(matrix[k+'_policy_semantic_sha256']==hashlib.sha256(json.dumps(read('inventory/'+v+'.json'),sort_keys=True,separators=(',',':')).encode()).hexdigest() for k,v in policies.items()))
  cross=read('inventory/native-coverage-crosswalk-proposal.json');cc=cross['counts']
  check('native crosswalk preserves authored allocations and reconciles roof delta',cc['historical_components']==9285 and cc['native_nonwrapping_components']==9295 and sum(r['cells_without_native_roof'] for r in cross['removed_roof_coverage_dispositions'])==cc['unroofed_historical_cells_preserved']==1027 and sum(len(r['cells_xy']) for r in cross['new_roof_coverage_dispositions'])==cc['new_native_cells']==28 and sum(len(r['cells_xy']) for r in cross['new_roof_coverage_dispositions'] if r['proposed_map']==1)==5 and not cross['mixed_native_components'])
  check('two native XY edge groups retain same-map context',len(cross['world_edge_groups'])==2 and all(r['proposed_maps']==[[1],[1]] for r in cross['world_edge_groups']))
 if (ROOT/'inventory/quality-consumer-provenance.json').exists():
  quality=read('inventory/quality-consumer-provenance.json');qr=quality['sites'];qc=quality['counts'];counts=intrinsic['all_intrinsic_call_counts']
  check('quality index covers every original syntactic get/set quality call',len(qr)==len({r['id'] for r in qr})==qc['quality_sites']==counts['get_item_quality']+counts['set_item_quality']==625 and all(sum(r['intrinsic']==k for r in qr)==counts[k]==qc['intrinsics'][k] for k in ('get_item_quality','set_item_quality')))
  check('quality index shares original source and query references resolve',quality['source_sha256']==intrinsic['source_sha256'] and all(k in quality['queries'] for r in qr for k in r['receiver_query_sites']) and len({r['id'].split(':')[0] for r in qr})==qc['functions']==263)
  check('quality diagnostics remain explicitly unresolved',len(quality['function_diagnostics'])==qc['functions_with_diagnostics']==21 and all(r['analysis_diagnostics']==quality['function_diagnostics'].get(r['id'].split(':')[0],[]) and r['status']=='CONSERVATIVE_CANDIDATE; NOT_CONSUMER_CLOSURE' for r in qr))
 if (ROOT/'inventory/quality-consumer-provenance.json').exists():
  review=read('inventory/teleport-quality-consumer-reviews.json');direct={k for k,v in quality['queries'].items() if len(v['arguments'])>1 and v['arguments'][1]==['LITERAL:275']}
  reviewed={r['function']+':'+r['query_offset'].lstrip('0').zfill(3) for r in review['reviews']}
  check('all14 direct egg receiver queries have bounded source reviews',len(direct)==review['direct_shape275_query_review']['queries']==14 and direct<=reviewed and review['direct_shape275_query_review']['dynamic_receiver_quality_comparison_open']==['6B6:159'])
 if (ROOT/'inventory/quality-6b6-initial-domain.json').exists():
  domain=read('inventory/quality-6b6-initial-domain.json');dr=domain['initial_type5_callers'];converted=[r for r in mr if r['treatment']=='CONVERT_TO_NATIVE_INTERMAP_TYPE11']
  check('6B6 initial caller separation reproduces from reviewed coordinates',len(dr)==10 and domain['converted_source_count']==len(converted)==83 and domain['transition_policy_semantic_sha256']==hashlib.sha256(json.dumps(matrix,sort_keys=True,separators=(',',':')).encode()).hexdigest() and all(r['initial_quality']==1 and r['wrapped_xy_chebyshev_distance']==min(max(min(abs(r['xyz'][i]-t['source_xyz'][i]),3072-abs(r['xyz'][i]-t['source_xyz'][i])) for i in (0,1)) for t in converted) and r['wrapped_xy_chebyshev_distance']>domain['query_radius']==30 and not r['within_query_radius30'] for r in dr))
 if (ROOT/'inventory/literal-movement-bindings-proposal.json').exists():
  literal=read('inventory/literal-movement-bindings-proposal.json');lr=literal['sites'];original_moves={r['id']:r for r in movement['sites'] if r['destination_xyz'] is not None}
  check('all158 literal movement bindings preserve source destinations and identities',len(lr)==len(original_moves)==158 and {r['id'] for r in lr}==set(original_moves) and all(r['destination_xyz']==original_moves[r['id']]['destination_xyz'] and r['target']==original_moves[r['id']]['target'] and r['effective_destination_xyz']==(r['destination_xyz'] if len(r['destination_xyz'])==3 else r['destination_xyz']+[0]) and r['approval']=='PENDING' for r in lr))
  check('literal movement bindings reconcile with exact current transition evidence',literal['transition_matrix_semantic_sha256']==hashlib.sha256(json.dumps(matrix,sort_keys=True,separators=(',',':')).encode()).hexdigest() and all(e['binding']==mi[e['transition']][e['endpoint']+'_binding'] and r['effective_destination_xyz']==mi[e['transition']][e['endpoint']+'_xyz'] and e['flags']==mi[e['transition']]['inherited_review_flags'] for r in lr for e in r['exact_endpoint_evidence']))
  check('literal bindings have complete proposed point maps with approval pending',sum(r['proposed_binding']['map']==0 for r in lr)==95 and sum(r['proposed_binding']['map']==1 for r in lr)==63 and all(r['approval']=='PENDING' for r in lr))
 if (ROOT/'inventory/computed-authored-bindings-proposal.json').exists():
  cp=read('inventory/computed-authored-destination-domains.json');cb=read('inventory/computed-authored-bindings-proposal.json');domains={r['site']:r for r in cp['domains']};bound=cb['domains'];flat=[p for r in bound for p in r['destinations']]
  check('computed authored binding inputs match reviewed domain and transition policies',cp['source_sha256']==intrinsic['source_sha256'] and cb['domain_policy_semantic_sha256']==hashlib.sha256(json.dumps(cp,sort_keys=True,separators=(',',':')).encode()).hexdigest() and cb['transition_matrix_semantic_sha256']==hashlib.sha256(json.dumps(matrix,sort_keys=True,separators=(',',':')).encode()).hexdigest())
  check('all468 computed authored points preserve reviewed source facts',len(bound)==len(domains)==41 and len(flat)==468 and all([{k:v for k,v in p.items() if k not in ('proposed_binding','conditional_aboveground_components','exact_endpoint_reviews')} for p in r['destinations']]==domains[r['site']]['destinations'] and r['coverage']==domains[r['site']]['coverage'] and r['approval']=='PENDING' for r in bound) and sum(p['proposed_binding']['map']==0 for p in flat)==179 and sum(p['proposed_binding']['map']==1 for p in flat)==289)
  table=read('validation/authored-7e0-table-20261205.json')
  check('7E0 table assignments independently match original source',table['pass'] and table['expected_assignments']==table['observed_assignments']==19 and table['source_sha256']==cp['source_sha256'] and table['domain_policy_semantic_sha256']==cb['domain_policy_semantic_sha256'])
 if (ROOT/'inventory/npc-placement-table.json').exists():
  nt=read('inventory/npc-placement-table.json');nb=read('inventory/npc-placement-bindings-proposal.json');nc=read('inventory/npc-placement-consumer-domains.json');nr=nt['destinations'];br=nb['destinations']
  check('NPC placement table preserves81 distinct authored branches and four consumers',len(nr)==len({r['label'] for r in nr})==81 and {r['npc_number'] for r in nr}==set(range(207,216)) and all(sum(r['npc_number']==n for r in nr)==9 for n in range(207,216)) and set(nt['consumers'])==set(nb['consumers'])=={r['site'] for r in nc['consumer_domains']}=={'400:7FE','4CF:449','7AB:07F','7DE:0D0'} and nt['unsupported_npc_return']==nb['unsupported_npc_return']==0)
  check('NPC placement bindings preserve table facts and policy provenance',nt['source_sha256']==nc['source_sha256']==intrinsic['source_sha256'] and nb['table_semantic_sha256']==hashlib.sha256(json.dumps(nt,sort_keys=True,separators=(',',':')).encode()).hexdigest() and nb['consumer_domains_semantic_sha256']==hashlib.sha256(json.dumps(nc,sort_keys=True,separators=(',',':')).encode()).hexdigest() and nb['transition_matrix_semantic_sha256']==hashlib.sha256(json.dumps(matrix,sort_keys=True,separators=(',',':')).encode()).hexdigest() and [{k:v for k,v in r.items() if k not in ('proposed_binding','conditional_aboveground_components','approval')} for r in br]==nr and nb['consumer_domains']==nc['consumer_domains'])
  check('NPC210 scene4 remains explicit sole proposed intermap table placement',sum(r['proposed_binding']['map']==0 for r in br)==80 and [(r['npc_number'],r['scene_values'],r['xyz']) for r in br if r['proposed_binding']['map']==1]==[(210,[4],[2622,1202,0])] and all(r['approval']=='PENDING' for r in br) and next(r['scene_values'] for r in nc['consumer_domains'] if r['site']=='7DE:0D0')==list(range(1,9)))
 if (ROOT/'inventory/actor-schedule-map-bindings-proposal.json').exists():
  actor_binding=read('inventory/actor-schedule-map-bindings-proposal.json');ar=actor_binding['actors'];sr=actor_binding['schedules'];ac=actor_binding['counts'];ad={r['npc']:r for r in ar}
  check('actor schedule map census preserves full original record coverage and unused status',len(ar)==len(ad)==ac['actors']==356 and sum(not r['unused'] for r in ar)==ac['active_actors']==267 and len(sr)==ac['schedule_rows']==581 and [r['original_row_index'] for r in sr]==list(range(581)) and sum(not r['unused_actor'] for r in sr)==ac['active_schedule_rows']==523 and all(r['unused_actor']==ad[r['npc']]['unused'] for r in sr))
  check('actor schedule map census shares validated inputs and current policy',actor_binding['inventory_sha256']==read('validation/schedule-encoding-20261205.json')['inventory_sha256'] and actor_binding['transition_matrix_semantic_sha256']==hashlib.sha256(json.dumps(matrix,sort_keys=True,separators=(',',':')).encode()).hexdigest() and actor_binding['approval']=='PENDING')
  check('mixed actor domains retain active and unused distinction',len(actor_binding['mixed_map_domain_candidates'])==16 and {r['npc'] for r in actor_binding['mixed_map_domain_candidates'] if not r['unused_actor']}=={3,40,118,143,144,145,146,158,217} and sum(r['proposed_binding']['map'] is None for r in ar)==0 and sum(r['proposed_binding']['map'] is None for r in sr)==0)
 if (ROOT/'inventory/detached-scene-selectors-proposal.json').exists():
  scene_policy=read('inventory/detached-scene-selectors-proposal.json');scene_report=read('validation/detached-scene-closure-20261205.json');scene=scene_report['scenes'][0]
  check('lava shrine exact proposed selector retains whole-root perimeter closure',scene_policy['approval']=='PENDING' and scene_policy['scenes'][0]['anchor_xy_inclusive']==[2560,0,2639,79] and scene_report['records_sha256']==part['input_sha256']['records'] and scene_report['policy_semantic_sha256']==hashlib.sha256(json.dumps(scene_policy,sort_keys=True,separators=(',',':')).encode()).hexdigest() and scene['root_count']==sum(scene['source_kind_counts'].values())==sum(scene['stored_lift_counts'].values())==465 and scene['contained_descendant_count']==2 and not scene['incoming_footprint_roots'] and not scene['outgoing_footprint_roots'] and sorted(r['native_type'] for r in scene['egg_dependencies'])==[1,1,5])
  star=scene_report['scenes'][1]
  check('starfield dais exact selector preserves raised scene and egg dependencies',len(scene_policy['scenes'])==len(scene_report['scenes'])==5 and scene_policy['scenes'][1]['anchor_xy_inclusive']==[2304,0,2431,127] and star['root_count']==sum(star['source_kind_counts'].values())==sum(star['stored_lift_counts'].values())==226 and star['contained_descendant_count']==0 and not star['incoming_footprint_roots'] and not star['outgoing_footprint_roots'] and star['initial_type5_function_counts']=={'72B':1,'726':1,'7B2':16,'72C':2} and len(star['egg_dependencies'])==21)
 if (ROOT/'inventory/detached-scene-script-contracts.json').exists():
  scene_scripts=read('inventory/detached-scene-script-contracts.json');sg=scene_scripts['groups'];indexed={r['id']:r for r in intrinsic['sites']};ss=[r for g in sg for r in g['sites']]
  check('detached scene script contracts retain original site identities and bounded coverage',scene_scripts['source_sha256']==intrinsic['source_sha256'] and len(sg)==6 and len(ss)==len({r['id'] for r in ss})==30 and all(indexed[r['id']]['intrinsic']==r['intrinsic'] for r in ss) and {r['id'] for r in sg[0]['sites']}=={'726:09D','726:0B0','726:0C3','726:0D6','726:0E9','726:0FC'} and all(r['intrinsic']=='find_object' for r in sg[0]['sites']) and all(next(r for r in lr if r['id']==site)['proposed_binding']['map']==0 for site in ('6D7:152','726:040','72B:3BC','72C:08B')))
 if (ROOT/'inventory/mountain-side-query-candidates.json').exists():
  contextq=read('inventory/mountain-side-query-candidates.json');cq=contextq['counts'];qrows=contextq['review_candidates'];qx={r['id']:r for r in intrinsic['sites'] if r['intrinsic'] in {'find_nearby','find_nearest','find_object'}}
  check('mountain-side query discovery reconciles calls and preserves uncertainty',contextq['source_sha256']==intrinsic['source_sha256'] and contextq['shapes']==[931,959] and sum(cq.values())==len(qx)==795 and cq=={'OTHER_POSITIVE_LITERAL_SHAPE':640,'POSITIVE_LITERAL_WITH_FUNCTION_DIAGNOSTICS':47,'DYNAMIC_WILDCARD_OR_UNRESOLVED':108} and len(qrows)==len({r['id'] for r in qrows})==155 and len(contextq['functions_with_diagnostics'])==42 and all(qx[r['id']]['intrinsic']==r['intrinsic'] and r['function_diagnostics']==contextq['functions_with_diagnostics'].get(r['id'].split(':')[0],[]) for r in qrows))
 if (ROOT/'inventory/root-ownership-reconciliation-proposal.json').exists():
  rootplan=read('inventory/root-ownership-reconciliation-proposal.json')
  check('whole-root proposal reconciles original identities without hiding unresolved roots',rootplan['root_count']==sum(rootplan['root_maps'].values())==sum(rootplan['rule_counts'].values())==292817 and rootplan['root_maps']=={'0':137856,'1':154961} and sum(rootplan['descendant_maps'].values())==3331 and rootplan['rule_counts']['BARGE_ASSEMBLY']==32 and rootplan['rule_counts']['UNSELECTED_ORIGINAL_MAP0_RETENTION']==122055 and rootplan['exact_scene_root_counts']=={'NORTHERN_STARFIELD_DAIS':226,'NORTHERN_LAVA_SHRINE':465,'FURNACE_NORTHERN_EXCHANGE':115,'POTHOS_DETACHED_CORRIDOR':32,'FAWN_NORTH_STRAW_CELL_POD':148} and not rootplan['unresolved_root_ids'] and not rootplan['scene_exception_conflicts'] and rootplan['input_sha256']['records']==part['input_sha256']['records'] and rootplan['rule_policy_semantic_sha256']==hashlib.sha256(json.dumps(layer,sort_keys=True,separators=(',',':')).encode()).hexdigest() and rootplan['scene_policy_semantic_sha256']==scene_report['policy_semantic_sha256'])
  shared_roof=read('inventory/shared-snow-roof-boundary-proposal.json')
  check('shared snow roof original retention remains conditional and identity-exact',shared_roof['approval']=='PENDING' and shared_roof['proposed_original_map']==0 and shared_roof['expected_shape']==436 and shared_roof['expected_stored_lift']==15 and len(shared_roof['root_ids'])==len(set(shared_roof['root_ids']))==rootplan['rule_counts']['EXACT_SHARED_SNOW_ROOF_ORIGINAL']==rootplan['gate_counts']['SHARED_SNOW_ROOF_CONTEXT_PENDING']==10 and shared_roof['source_records_sha256']==rootplan['input_sha256']['records'] and rootplan['shared_roof_policy_semantic_sha256']==hashlib.sha256(json.dumps(shared_roof,sort_keys=True,separators=(',',':')).encode()).hexdigest())
  check('whole-root and transition matrices agree on all original teleporter and matched marker identities',rootplan['transition_policy_semantic_sha256']==hashlib.sha256(json.dumps(matrix,sort_keys=True,separators=(',',':')).encode()).hexdigest() and rootplan['transition_root_checks']==330 and not rootplan['transition_root_mismatches'] and rootplan['rule_counts']['NO_FLOOR_STORED_ROOF_CONTEXT']==25076 and rootplan['rule_counts']['EXACT_ACTUAL_SITE_RETENTION_VOLUME']==1085 and rootplan['rule_counts']['EXACT_SHARED_SNOW_TERRAIN_ORIGINAL']==10)
  native_bindings=rootplan['native_fixup_bindings'];native_specs=read('inventory/native-map-fixups.json')
  check('native fixup map bindings retain candidate identities and absence',len(native_bindings)==len(native_specs['fixups'])==13 and sum(len(r['candidate_root_maps']) for r in native_bindings)==17 and rootplan['native_fixup_policy_semantic_sha256']==hashlib.sha256(json.dumps(native_specs,sort_keys=True,separators=(',',':')).encode()).hexdigest() and all([v['root_id'] for v in row['candidate_root_maps']]==spec['initial_candidate_ids'] and all(v['map']==(1 if row['id'].startswith('NF-skullcrusher-') or row['id']=='NF-silver-seed-lever' else 0) for v in row['candidate_root_maps']) for row,spec in zip(native_bindings,native_specs['fixups'])) and len(shared_roof['terrain_context_roots'])==len({r['root_id'] for r in shared_roof['terrain_context_roots']})==rootplan['rule_counts']['EXACT_SHARED_SNOW_TERRAIN_ORIGINAL']==10 and rootplan['gate_counts']['CONTEXT_COPY_POLICY_PENDING']==18)
 if (ROOT/'inventory/geographic-classifier-callers.json').exists():
  classifier_calls=read('inventory/geographic-classifier-callers.json');classifier_rules=read('inventory/geographic-classifier-dispositions-proposal.json');cr=classifier_rules['calls'];ci={r['id']:r for r in classifier_calls['calls']}
  check('geographic classifier call dispositions preserve all94 sites and diagnostics',classifier_calls['counts']=={'direct_calls':94,'caller_functions':56,'callees':{'994':90,'993':4},'functions_with_diagnostics':30,'literal_reference_candidates':8} and len(cr)==len({r['id'] for r in cr})==len(ci)==94 and classifier_rules['source_sha256']==classifier_calls['source_sha256']==intrinsic['source_sha256'] and classifier_rules['caller_index_semantic_sha256']==hashlib.sha256(json.dumps(classifier_calls,sort_keys=True,separators=(',',':')).encode()).hexdigest() and all(r['callee']==ci[r['id']]['callee'] and r['analysis_diagnostics']==ci[r['id']]['analysis_diagnostics'] for r in cr) and {r['id'] for r in cr if r['map_domain']=='SAVED_8F7_POSITION_MAP'}=={'8F9:009','8FA:0BC'} and sum(r['map_domain']=='LIVE_AVATAR_WRAPPER_MAP' for r in cr)==91 and classifier_rules['approval']=='PENDING')
 if (ROOT/'inventory/camera-target-origins.json').exists():
  camera_origins=read('inventory/camera-target-origins.json');camera_rules=read('inventory/camera-dispositions-proposal.json');co={r['id']:r for r in camera_origins['review_candidates']};cam=camera_rules['calls']
  check('all15 camera target-map domains retain source identities and diagnostics',camera_origins['counts']=={'CAMERA_TARGET':15} and len(cam)==len(co)==len({r['id'] for r in cam})==15 and {r['id'] for r in cam}=={r['id'] for r in intrinsic['sites'] if r['intrinsic']=='set_camera'} and camera_rules['source_sha256']==camera_origins['source_sha256']==intrinsic['source_sha256'] and camera_rules['origin_index_semantic_sha256']==hashlib.sha256(json.dumps(camera_origins,sort_keys=True,separators=(',',':')).encode()).hexdigest() and sum(r['target_map_domain']=='AVATAR_VIEW' for r in cam)==11 and {r['id'] for r in cam if r['target_map_domain']!='AVATAR_VIEW'}=={'3A6:2AC','410:3AC','7FD:075','9B6:0ED'} and all(r['function_diagnostics']==co[r['id']]['function_diagnostics'] for r in cam) and len(camera_origins['functions_with_diagnostics'])==2 and camera_rules['approval']=='PENDING')
 if (ROOT/'inventory/spatial-dependency-dispositions-proposal.json').exists():
  dep=read('inventory/spatial-dependency-dispositions-proposal.json');dep_policy=read('inventory/spatial-dependency-rules-proposal.json');dep_rules={r['id']:r for r in dep_policy['rules']};dep_sites=dep['sites'];original_intrinsics={r['id']:r['intrinsic'] for r in intrinsic['sites']}
  check('all8782 indexed intrinsic sites link to explicit treatment and validation contracts',len(dep_rules)==17 and len(dep_sites)==len({r['id'] for r in dep_sites})==sum(dep['counts'].values())==8782 and {r['id']:r['intrinsic'] for r in dep_sites}==original_intrinsics and dep['source_sha256']==intrinsic['source_sha256'] and dep['source_index_semantic_sha256']==hashlib.sha256(json.dumps(intrinsic,sort_keys=True,separators=(',',':')).encode()).hexdigest() and dep['rule_policy_semantic_sha256']==hashlib.sha256(json.dumps(dep_policy,sort_keys=True,separators=(',',':')).encode()).hexdigest() and all(r['intrinsic'] in dep_rules[r['rule']]['intrinsics'] and r['coverage']=='DESIGN_TREATMENT_ASSIGNED; NOT_RUNTIME_OR_BRANCH_CERTIFICATION' for r in dep_sites) and all(all(r.get(k) for k in ('change_kind','implementation','treatment','validation')) for r in dep_rules.values()) and dep['approval']==dep_policy['approval']=='PENDING')
  furnace=scene_report['scenes'][2];preserved=rootplan['preserved_cell_mask_audit']
  check('Furnace exchange complete root selector has no raw footprint crossing',scene_policy['scenes'][2]['anchor_xy_inclusive']==[2560,80,2623,127] and furnace['id']=='FURNACE_NORTHERN_EXCHANGE' and furnace['root_count']==sum(furnace['source_kind_counts'].values())==115 and furnace['contained_descendant_count']==0 and not furnace['incoming_footprint_roots'] and not furnace['outgoing_footprint_roots'] and sorted(r['native_type'] for r in furnace['egg_dependencies'])==[7,7])
  check('preserved-cell proposal covers every reviewed Map1 anchor without fill authorization',preserved['fill_authorized'] is False and preserved['floor_mask_sha256']==cross['ownership_mask_sha256'] and preserved['stages']=={'original_proposed_floor':1007612,'after_approved_monitor_retention':996704,'after_actual_site_retention_exclusions':996704,'with_map1_root_footprints':1695421,'with_map1_linked_context_footprints':1695757,'with_exact_detached_scenes':1717634,'with_proposed_collar_planes':1717634,'with_authored_void_flat_preservation':1717637} and sum(preserved['point_counts'].values())==1120 and not preserved['outside_preserved_mask'] and preserved['inventory_sha256']==actor_binding['inventory_sha256'] and all(value==hashlib.sha256(json.dumps(read('inventory/'+name),sort_keys=True,separators=(',',':')).encode()).hexdigest() for name,value in preserved['binding_policy_semantic_sha256'].items()))
  pothos=scene_report['scenes'][3]
  check('Pothos corridor selector preserves whole inventory and script context',scene_policy['scenes'][3]['anchor_xy_inclusive']==[320,2080,351,2175] and pothos['id']=='POTHOS_DETACHED_CORRIDOR' and pothos['root_count']==32 and pothos['contained_descendant_count']==7 and not pothos['incoming_footprint_roots'] and not pothos['outgoing_footprint_roots'] and pothos['initial_type5_function_counts']=={'797':3} and rootplan['descendant_maps']=={'0':1536,'1':1795})
 if (ROOT/'inventory/fawn-layer-context-review.json').exists():
  fawn_review=read('inventory/fawn-layer-context-review.json');fr=fawn_review['areas']
  check('Fawn layer review preserves source identities and unapproved envelope scope',fawn_review['records_sha256']==rootplan['input_sha256']['records'] and fawn_review['transition_matrix_semantic_sha256']==hashlib.sha256(json.dumps(matrix,sort_keys=True,separators=(',',':')).encode()).hexdigest() and [r['root_count'] for r in fr]==[148,792] and all(sum(r['stored_lift_counts'].values())==sum(r['kind_counts'].values())==r['root_count'] for r in fr) and fr[0]['stored_lift_counts']['4']==1 and {r['id'] for r in fawn_review['reviewed_transitions']}=={'T-136','T-137','T-141','T-173'} and all(r['source_xyz']==mi[r['id']]['source_xyz'] and r['destination_xyz']==mi[r['id']]['destination_xyz'] and r['source_map']==mi[r['id']]['source_binding']['map'] and r['destination_map']==mi[r['id']]['destination_binding']['map'] for r in fawn_review['reviewed_transitions']))
  fawn_pod=scene_report['scenes'][4]
  check('Fawn detached pod stair and return share proposed whole-room ownership',fawn_pod['id']=='FAWN_NORTH_STRAW_CELL_POD' and fawn_pod['root_count']==148 and fawn_pod['contained_descendant_count']==14 and not fawn_pod['incoming_footprint_roots'] and not fawn_pod['outgoing_footprint_roots'] and fawn_pod['root_ids_semantic_sha256']==fawn_review['areas'][0]['root_ids_semantic_sha256'] and mi['T-136']['source_binding']['map']==mi['T-173']['destination_binding']['map']==1 and mi['T-136']['treatment']=='CONVERT_TO_NATIVE_INTERMAP_TYPE11' and matrix['scene_policy_semantic_sha256']==rootplan['scene_policy_semantic_sha256'] and next(r for r in lr if r['id']=='17D:12E')['proposed_binding']['map']==1)
  flats=read('inventory/mandatory-terrain-preservation-points.json')
  check('authored void flats have explicit preservation without safety or repair inference',preserved['outside_mask_base_flat_counts']=={} and {r['id'] for r in flats['points']}=={'T-016','T-196','536'} and all(r['expected_original_word_hex']=='1430' for r in flats['points']) and preserved['mandatory_terrain_points_policy_semantic_sha256']==hashlib.sha256(json.dumps(flats,sort_keys=True,separators=(',',':')).encode()).hexdigest() and preserved['candidate_fill_policy_semantic_sha256']==hashlib.sha256(json.dumps(read('inventory/candidate-exterior-terrain-proposal.json'),sort_keys=True,separators=(',',':')).encode()).hexdigest() and preserved['fill_authorized'] is False)
 conditional_ids={r['id'] for r in read('inventory/component-ownership-proposal.json')['components'] if 'migration_eligibility' in r}
 def conditional_binding_refs(binding):
  found=set(binding.get('component_ids',[])) & conditional_ids
  for match in binding.get('initial_matches',[]):found |= conditional_binding_refs(match['binding'])
  return found
 check('transition eligibility includes nested marker destinations',all(set(r['conditional_aboveground_components'])==conditional_binding_refs(r['source_binding'])|conditional_binding_refs(r['destination_binding']) for r in mr) and {r['id'] for r in mr if r['conditional_aboveground_components']}=={'T-011','T-012','T-013','T-014','T-015','T-016','T-175'})
 if (ROOT/'inventory/runtime-schedule-replacement-bindings-proposal.json').exists():
  entries=read('inventory/mixed-actor-entry-dependencies.json');repl=read('inventory/runtime-schedule-replacement-bindings-proposal.json');calls=entries['selected_schedule_replacements'];rb=repl['replacements']
  check('mixed actor entry census covers all nine active candidates and original bindings',{r['npc'] for r in entries['actors']}=={r['npc'] for r in actor_binding['mixed_map_domain_candidates'] if not r['unused_actor']} and [r['npc'] for r in entries['actors'] if not r['entry_present']]==[118] and all(int(r['entry_function'],16)==0x400+r['npc'] for r in entries['actors']) and sum(len(r['control_calls']) for r in entries['actors'])==91 and entries['source_sha256']==intrinsic['source_sha256'])
  check('selected runtime replacements preserve operand pairings and policy provenance',len(calls)==len(rb)==4 and sum(len(r['duties']) for r in rb)==6 and repl['approval']=='PENDING' and repl['entry_census_semantic_sha256']==hashlib.sha256(json.dumps(entries,sort_keys=True,separators=(',',':')).encode()).hexdigest() and repl['transition_matrix_semantic_sha256']==hashlib.sha256(json.dumps(matrix,sort_keys=True,separators=(',',':')).encode()).hexdigest() and [{**r,'duties':[{k:v for k,v in d.items() if k!='proposed_binding'} for d in r['duties']]} for r in rb]==calls and [(r['receiver_npc'],[d['proposed_binding']['map'] for d in r['duties']]) for r in rb]==[(3,[0]),(40,[0]),(40,[0]),(144,[1,1,1])])
 if (ROOT/'inventory/spatial-anchor-reviews.json').exists():
  anchors=read('inventory/spatial-anchor-reviews.json')['areas'];point_maps={tuple(p):r['proposed_map'] for r in anchors for p in r['points_xyz']}
  check('exact reviewed anchors remain unique pending point assignments',len(point_maps)==sum(len(r['points_xyz']) for r in anchors)==50 and sum(m==0 for m in point_maps.values())==47 and sum(m==1 for m in point_maps.values())==3 and all(r['approval']=='PENDING' for r in anchors))
  roof=read('validation/remaining-anchor-context-20261205.json');rp=roof['points'];rr=roof['associated_roots']
  check('remaining anchor roof context retains provenance and bounded scope',roof['records_sha256']==part['input_sha256']['records'] and roof['review_policy_semantic_sha256']==hashlib.sha256(json.dumps(read('inventory/spatial-anchor-reviews.json'),sort_keys=True,separators=(',',':')).encode()).hexdigest() and len(rp)==12 and all(point_maps[tuple(r['xyz'])]==r['proposed_map'] for r in rp) and [(r['area'],r['overhead_stored_mountain_roofs']) for r in rp if r['overhead_stored_mountain_roofs']]==[('UNUSED_KESSLER_CAVERN_VOID_ANCHOR',[{'root_id':'u7ifix3f:000C9C','stored_z':5}])])
  check('five exposed gates retain original gate and marker identities',len(rr)==10 and sum(r['shape']==160 for r in rr)==5 and sum(r['shape']==275 and r['frame']==6 and r['native_egg_type']==9 for r in rr)==5 and len({r['root_id'] for r in rr})==10 and all(not r['overhead_stored_mountain_roofs'] for r in rp if r['area']=='EXPOSED_SERPENT_GATE_ARRIVALS'))
 if (ROOT/'inventory/computed-authored-bindings-proposal.json').exists():
  additional=table['additional_immediate_domains']
  check('additional immediate computed domains match original assignments',len(additional)==28 and sum(r['assignments'] for r in additional)==100 and all(r['pass'] for r in additional) and {r['site'] for r in additional}>={'732:015','8CD:01D','8CE:01F','9B5:057','9B5:08A','9B5:127','9B5:14A','7DC:10A'})
 if (ROOT/'inventory/computed-authored-bindings-proposal.json').exists():
  expected_new={'109:14F','207:159','60A:09D','60C:20B','6D7:0FF','6D9:153','6DC:309','6DB:1A9','887:11B','92A:171'}
  check('ten more computed assignment domains preserve source coverage',expected_new<={r['site'] for r in additional} and sum(r['assignments'] for r in additional if r['site'] in expected_new)==36 and next(r for r in cb['domains'] if r['site']=='6D7:0FF')['destinations'][0]['proposed_binding']['map']==1)
 if (ROOT/'inventory/computed-authored-bindings-proposal.json').exists():
  newer={'437:18A','6B3:309','7B3:19D','7DF:02E','8CC:16B','400:729','4CF:3BE','60C:1A0'}
  check('eight further authored domains preserve source table and slot coverage',newer<={r['site'] for r in additional} and sum(r['assignments'] for r in additional if r['site'] in newer)==36)
  derivation=table['trial_counter_derivation']
  check('Fawn trial counter spacing derives from original source',derivation['site']=='437:155' and derivation['source_pattern_pass'] and derivation['counter_step']*derivation['y_counter_multiplier']==derivation['y_step_per_iteration']==4 and '1777+4*k' in overrides['437:155']['basis'])
 if (ROOT/'inventory/computed-authored-bindings-proposal.json').exists():
  dispatch={r['site']:r for r in cp['domains'] if r['site'] in ('7DF:4A6','7DF:50A')}
  check('dispatcher domains retain specific assignment exclusions',len(dispatch['7DF:4A6']['destinations'])==1 and dispatch['7DF:4A6']['destinations'][0]['source_assignment_offset']=='2E9' and {r['source_assignment_offset'] for r in dispatch['7DF:50A']['destinations']}=={'21B','236','26D','298','2B3','2CE','2E9','304','32C','347','362','477'})
  jitter=table['random_formula_derivation']
  check('bounded random authored square derives from original source operands',jitter['site']=='6B3:240' and jitter['source_pattern_pass'] and jitter['points']==25 and jitter['offset_range_inclusive']==[-2,2])
 if (ROOT/'inventory/computed-authored-bindings-proposal.json').exists():
  linear=table['linear_formula_derivations']
  check('remaining linear formula domains preserve source operands and conservative bounds',len(linear)==4 and {r['site'] for r in linear}=={'1C7:BF9','437:155','7F0:057','759:0DC'} and sum(r['points'] for r in linear)==26 and all(r['source_pattern_pass'] and r['enumeration_pass'] for r in linear) and not table['759_late_jump_targets_into_move_stage'])
 if (ROOT/'inventory/spatial-helper-callers.json').exists():
  hc=read('inventory/spatial-helper-callers.json');hd=read('inventory/spatial-helper-caller-dispositions.json');he=read('inventory/spatial-helper-entry-reviews.json');hrows=hc['calls']
  check('spatial helper caller index preserves original source and direct coverage',hc['source_sha256']==he['source_sha256']==intrinsic['source_sha256'] and len(hrows)==len({r['id'] for r in hrows})==117 and sum(r['callee']=='9AC' for r in hrows)==113 and sum(r['callee']=='85D' for r in hrows)==sum(r['callee']=='9B6' for r in hrows)==2 and not any(r['callee']=='8F2' for r in hrows))
  from classify_spatial_helper_callers import build as build_helper_dispositions
  check('spatial helper classifications reproduce without clearing diagnostics',hd==build_helper_dispositions() and len(hd['calls'])==113 and sum(bool(r['function_analysis_diagnostics_retained']) for r in hd['calls'])==25 and sum(r['destination_xyz'] is not None for r in hd['calls'])==80)
  dormant=he['8F2']
  check('dormant formation entry review remains bounded and explicit',dormant['direct_calls']==dormant['literal_function_reference_candidates']==0 and not dormant['initial_type5_egg_ids'] and not dormant['initial_npc_function_ids'] and dormant['dynamic_entry_status']=='NOT_PROVEN_EXHAUSTIVE' and set(dormant['movement_sites'])=={'8F2:075','8F2:09F'})
  original_computed={r['id'] for r in movement['sites'] if r['destination_xyz'] is None and r['map_strategy']=='AUTHORED_REGION_OR_CALLER_MAP_BINDING_REQUIRED'}
  check('all47 computed authored caller sites have expanded or bounded entry-domain records',len(original_computed)==47 and set(domains)|set(nt['consumers'])|set(dormant['movement_sites'])==original_computed)
  helper_domains={r['site']:r for r in cp['domains']};exact_callers=[r for r in hd['calls'] if r['destination_xyz'] is not None]
  check('reviewed finite helper caller points preserve provenance and source assignments',[(r['caller'],r['xyz']) for r in helper_domains['9AC:0A3']['destinations'] if r['caller']!='62F:069']==[(r['caller'],r['destination_xyz']) for r in exact_callers] and len(helper_domains['85D:057']['destinations'])==2 and len(helper_domains['9B6:0B6']['destinations'])==6 and all(r['source_assignment_pass'] for r in table['spatial_helper_caller_source_checks']))
 if (ROOT/'inventory/spatial-helper-call-block-reviews.json').exists():
  blocks=read('inventory/spatial-helper-call-block-reviews.json');block_rows=blocks['calls']
  check('local helper push-block proofs preserve scope and function diagnostics',len(block_rows)==113 and blocks['source_sha256']==hc['source_sha256'] and blocks['relative_jump_opcodes_checked']>0 and sum(r['status']=='VERIFIED_LOCAL_ARGUMENT_PREFIX' for r in block_rows)==103 and all(not r['interior_jump_targets'] and len(r['schedule_y_x'])==3 for r in block_rows if r['status']=='VERIFIED_LOCAL_ARGUMENT_PREFIX') and sum(bool(r['function_analysis_diagnostics_retained']) for r in block_rows)==25)
  vr=read('inventory/spatial-helper-value-reviews.json');captures=[r for r in vr['reviews'] if r['kind']=='CAPTURED_BASE_XY_WITH_NATIVE_BRANCHES'];capture_ids={r['id'] for r in sites if r['intrinsic']=='get_object_position'}
  check('remaining helper value domains retain original capture identities and source',len(vr['reviews'])==10 and len(captures)==9 and all(r['capture_site'] in capture_ids for r in captures) and vr['source_sha256']==hc['source_sha256'] and not any(r['classification'] in ('DIAGNOSTIC_REVIEW_REQUIRED','CALLER_VALUE_DOMAIN_REVIEW_REQUIRED') for r in hd['calls']))
  rc=table['random_caller_derivation']
  check('random caller formula preserves asymmetric authored offset domain',rc['caller']=='62F:069' and rc['source_pattern_pass'] and rc['points']==200 and len([r for r in helper_domains['9AC:0A3']['destinations'] if r['caller']=='62F:069'])==200)
 if (ROOT/'inventory/fawn-actual-site-retention-proposal.json').exists():
  fp=read('inventory/fawn-actual-site-retention-proposal.json');fs=fp['scenes'][0]
  fc=read('validation/fawn-actual-site-retention-closure.json');fa=fc['scenes'][0]
  fv=next(r for r in reviews if r['id']==fs['id']);x0,y0,x1,y1=fs['anchor_xy_inclusive']
  check('Fawn actual-site retention selector matches common resolver and complete root closure',fv['retention_volume_xyz_inclusive']==[x0,y0,0,x1,y1,255] and fv['proposed_map']==fs['proposed_map']==0 and fv['map1_floor_mask_exclusion'] is True and fc['records_sha256']==rootplan['input_sha256']['records'] and fc['policy_semantic_sha256']==hashlib.sha256(json.dumps(fp,sort_keys=True,separators=(',',':')).encode()).hexdigest() and fa['root_count']==792 and fa['contained_descendant_count']==33 and not fa['incoming_footprint_roots'] and not fa['outgoing_footprint_roots'] and fa['root_ids_semantic_sha256']==fr[1]['root_ids_semantic_sha256'])
  check('Fawn town retention changes both stair directions without changing source geometry',set((r['transition'],r['endpoint']) for r in fv['bindings'])=={('T-136','destination'),('T-137','destination'),('T-141','source'),('T-173','source')} and all(mi[r['transition']][r['endpoint']+'_binding']['map']==0 for r in fv['bindings']) and mi['T-136']['source_binding']['map']==mi['T-173']['destination_binding']['map']==1 and all(mi[k]['treatment']=='CONVERT_TO_NATIVE_INTERMAP_TYPE11' for k in ('T-136','T-173')) and all(mi[k]['treatment']=='KEEP_NATIVE_TYPE7_ON_MAP0' for k in ('T-137','T-141')))
 if (ROOT/'inventory/remaining-landing-context-proposals.json').exists():
  landing_policy=read('inventory/remaining-landing-context-proposals.json');landing_closure=read('validation/remaining-landing-context-closure.json')
  check('four changing-flat landing proposals retain whole original Map0 contexts',all(mi[k]['destination_binding']['map']==0 for k in ('T-136','T-137','T-192','T-218')) and all(r['proposed_map']==0 and next(v for v in reviews if v['id']==r['id'])['retention_volume_xyz_inclusive']==[*r['anchor_xy_inclusive'][:2],0,*r['anchor_xy_inclusive'][2:],255] for r in landing_policy['scenes']) and landing_closure['policy_semantic_sha256']==hashlib.sha256(json.dumps(landing_policy,sort_keys=True,separators=(',',':')).encode()).hexdigest() and [r['root_count'] for r in landing_closure['scenes']]==[177,49] and all(not r['incoming_footprint_roots'] and not r['outgoing_footprint_roots'] for r in landing_closure['scenes']))
  check('T192 reciprocal and T218 travel treatments follow retained contexts',mi['T-147']['source_binding']['map']==mi['T-192']['destination_binding']['map']==0 and mi['T-147']['destination_binding']['map']==mi['T-192']['source_binding']['map']==1 and all(mi[k]['treatment']=='CONVERT_TO_NATIVE_INTERMAP_TYPE11' for k in ('T-147','T-192')) and mi['T-218']['treatment']=='KEEP_NATIVE_TYPE7_ON_MAP0')
 if (ROOT/'inventory/shared-context-state-contract.json').exists():
  context_contract=read('inventory/shared-context-state-contract.json');context_plan=rootplan['linked_context_proposal']
  check('linked context proposal preserves canonical counts and exact state-policy provenance',context_plan['canonical_roots']==context_plan['projection_count']==26352 and context_plan['canonical_map_counts']=={'0':28,'1':26324} and context_plan['projection_map_counts']=={'0':26324,'1':28} and context_plan['policy_semantic_sha256']==preserved['linked_context_policy_semantic_sha256']==hashlib.sha256(json.dumps(context_contract,sort_keys=True,separators=(',',':')).encode()).hexdigest() and rootplan['gate_counts'].get('SHARED_SUPERSTRUCTURE_CONTEXT_PENDING',0)==0)
  map0_mask=preserved['map0_terrain_proposal']
  check('conservative Map0 terrain mask covers original points and canonical/context footprints',map0_mask['preserved_cells']==9406720 and map0_mask['reviewed_points']==1166 and map0_mask['root_and_context_footprint_checks']==164180 and not map0_mask['outside_preserved_mask'] and not map0_mask['footprint_conflicts'] and map0_mask['fill_authorized'] is False)
 if (ROOT/'inventory/m1-validation-order-manifest.json').exists():
  from validate_m1_manifest import validate as validate_m1_manifest
  checks.extend(validate_m1_manifest(ROOT))
 alt=read('inventory/monitor-boundary-alternatives.json')
 check('approved Monitor allocation preserves exact source provenance and applied design status',alt['input_sha256']['records']==rootplan['input_sha256']['records'] and alt['input_sha256']['contacts']==rootplan['input_sha256']['contacts'] and alt['status']=='OWNER_APPROVED_A; APPLIED_TO_DESIGN_ONLY' and len(set(alt['initial_component_ids']))==27 and len(set(alt['retained_component_ids']))==33 and set(alt['initial_component_ids'])<set(alt['retained_component_ids']) and alt['floor_cells']==10908 and alt['closure_passes']==2)
 route=read('inventory/teleport-selector-routing-contract.json')
 review11=read('inventory/native-intermap-compatibility-review.json');selected11={r['id']:r for r in mr if r['treatment']=='CONVERT_TO_NATIVE_INTERMAP_TYPE11'}
 check('native11 recommendation binds all83 coordinate rows without parallel routing',set(route['routing_rows'])==set(selected11)=={r['id'] for r in review11['rows']} and len(route['routing_rows'])==83 and route['backend']=='NATIVE_TYPE11' and route['runtime_metadata_authorized'] is False and not route['selected_incompatibilities_demonstrated'] and not route['teleport_engine_enhancements_required'] and all(r['mode']=='coordinate' and r['preserve']['original_coordinate_or_marker_selector']==255 for r in selected11.values()))
 check('native11 bounded review preserves original frame0 and5 and policy provenance',review11['counts']['frames']=={'5':62,'0':21} and review11['counts']['directions']=={'1->0':42,'0->1':41} and all(r['original_frame']==selected11[r['id']]['preserve']['frame'] and r['selected_converted_runtime_status']=='NOT_TESTED' for r in review11['rows']) and all(review11['source_policy_digests'][name]==hashlib.sha256(json.dumps(read('inventory/'+name),sort_keys=True,separators=(',',':')).encode()).hexdigest() for name in review11['source_policy_digests']))
 successful11=[r for r in review11['native_representatives'] if r['result']=='PASS'];failed11=[r for r in review11['native_representatives'] if r['result']=='FAIL']
 check('native11 representative evidence retains22 passing assertions and original fixture failures',len(successful11)==2 and sum(len(r['checks']) for r in successful11)==22 and all(all(c['pass'] for c in r['checks']) and r['exit_code']==0 and r['cleanup_complete'] for r in successful11) and any('frame0' in c['name'] for r in successful11 for c in r['checks']) and len(failed11)==1 and sum(not c['pass'] for c in failed11[0]['checks'])==2 and all(c['name'].endswith('_path') for c in failed11[0]['checks'] if not c['pass']))

 track=data['tracking/project.json']
 current_owner=read('inventory/owner-directed-design-manifest.json') if (ROOT/'inventory/owner-directed-design-manifest.json').exists() else None
 check('owner M1 acceptance and implementation authorization match explicit approved decision',
       (track['m1_deliverable_audit']['owner_review_ready'] is True and current_owner['owner_review_ready'] is True
        and current_owner['M1_accepted'] and current_owner['implementation_authorized']
        and not track['m1_decision_package']['independent_technical_work_remaining']
        and track['m1_deliverable_audit']['owner_acceptance']=='M1_ACCEPTED_GAMEPLAY_NOT_ACCEPTED'
        and track['m1_deliverable_audit']['approved_decisions']==current_owner['approved_M1_decisions']==['O1','R1','R2','R3','R4']
        and track['m1_deliverable_audit']['remaining_owner_decisions']==current_owner['owner_decisions_pending']==[]) if current_owner else
       (track['m1_deliverable_audit']['owner_review_ready'] is False and track['m1_deliverable_audit']['owner_acceptance']=='PENDING_EXCEPT_O1'))
 geo=read('inventory/geographic-migration-eligibility.json')
 from audit_geographic_eligibility import build as build_geo
 check('permanent geographic gate covers all existing candidates without blanket approval',geo==build_geo() and len(geo['rows'])==1391 and len(geo['approved_fragment_component_ids'])==27 and sum(r['geographic_status'].startswith('GEOGRAPHIC_') for r in geo['rows'])==798 and not any(r['conversion_authorized'] for r in geo['rows']))
 monitor=rootplan['approved_retention_summary'];md=read('inventory/monitor-retention-dependency-reconciliation.json')
 check('approved33-component Monitor allocation retains complete associated native context',approved_monitor['approval']=='OWNER_APPROVED_OPTION_A' and monitor['component_count']==33 and monitor['floor_cells']==10908 and monitor['associated_roots']==2357 and monitor['native_roof_roots']==376 and monitor['context_xy_cells']==24117 and monitor['all_associated_roots_map0'] and preserved['approved_monitor_map1_overlap']==0 and rootplan['approved_retention_policy_semantic_sha256']==hashlib.sha256(json.dumps(approved_monitor,sort_keys=True,separators=(',',':')).encode()).hexdigest())
 check('Monitor artificial cuts projections and Harnna intermap requirement are eliminated',cuts['active_entrances']==[] and cuts['current_monitor_transport_egg_count']==0 and all(r['current_status']=='ELIMINATED_BY_OWNER_APPROVED_OPTION_A' for r in cuts['entrances']) and monitor['new_monitor_seams']==0 and all(r['proposed_binding']['map']==0 for r in sr if r['npc']==67) and md['changed_original_schedule_maps']==[{'row':224,'npc':67,'from':1,'to':0}] and len(md['changed_computed_point_maps'])==5 and md['remaining_context_candidates']==26352 and md['root_plan_semantic_sha256']==hashlib.sha256(json.dumps(rootplan,sort_keys=True,separators=(',',':')).encode()).hexdigest() and md['actor_bindings_semantic_sha256']==hashlib.sha256(json.dumps(actor_binding,sort_keys=True,separators=(',',':')).encode()).hexdigest())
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
