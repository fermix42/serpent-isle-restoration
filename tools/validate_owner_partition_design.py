"""Validate review inventories against private source selectors, not gameplay."""
import argparse
from collections import Counter
import hashlib
import json
import struct
from pathlib import Path
from build_owner_partition_design import digest
from geographic_retention import Retention
from array import array
from reproduce_floor_model import MOUNTAINS

ROOT=Path(__file__).resolve().parents[1]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('private','fixtures','static','selection','images'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();load=lambda f:json.loads(f.read_text(encoding='utf-8-sig'))
    read=lambda n:load(ROOT/'inventory'/n)
    d=read('owner-directed-partition-design.json');checks=[]
    def check(name,ok):checks.append({'check':name,'pass':bool(ok)})
    roots=load(a.private/'canonical-root-selectors.json');contents=load(a.private/'contained-selectors.json')
    original=load(a.fixtures/'inventory-v2.json');fixture=load(a.fixtures/'m1-world-records-barge-aware.json');records=fixture['records']
    rmap={r['id']:r['map'] for r in roots};source={r['id']:r for r in records if r['parent_id'] is None}
    check('all292817 canonical world roots exactly once',len(rmap)==len(roots)==len(source)==292817 and set(rmap)==set(source))
    check('all3331 world-contained identities exactly once',len(contents)==len({r['id'] for r in contents})==3331 and {r['id'] for r in contents}=={r['id'] for r in records if r['parent_id'] is not None})
    check('all contained descendants follow canonical root',all(r['map']==rmap[r['root_id']] for r in contents))
    check('only valid map IDs',set(rmap.values())=={0,1})
    check('canonical selector fingerprint',digest(roots)==d['canonical_root_selection_sha256'])
    check('contained selector fingerprint',digest(contents)==d['contained_selection_sha256'])
    check('root map totals reproduced',dict(Counter(str(r['map']) for r in roots))==d['canonical_root_maps'])
    check('content map totals reproduced',dict(Counter(str(r['map']) for r in contents))==d['contained_maps'])
    check('exact owner export fingerprint',hashlib.sha256(a.selection.read_bytes()).hexdigest()==d['selection_file_sha256'])
    for n,sha in d['inputs'].items():check('retained input '+n,hashlib.sha256((a.fixtures/n).read_bytes()).hexdigest()==sha)
    retention=Retention(ROOT,original,records,(a.static/'tfa.dat').read_bytes())
    check('complete2357-root Monitor context stays0',len(retention.roots)==2357 and all(rmap[rid]==0 for rid in retention.roots))
    mask=(a.private/'map1-preservation-mask.bin').read_bytes();core=(a.private/'map1-core-preservation-mask.bin').read_bytes();surface=(a.private/'authentic-surface-retention-guard.bin').read_bytes()
    check('preservation mask exact length and binary',len(mask)==3072**2 and not set(mask)-{0,1})
    check('preservation mask fingerprint',hashlib.sha256(mask).hexdigest()==d['map1_preservation_mask_sha256'])
    check('preservation mask count',sum(mask)==d['map1_preserved_tiles'])
    check('effective native surface guard fingerprint',hashlib.sha256(surface).hexdigest()==d['authentic_surface_protection']['effective_retention_guard_sha256'])
    check('Monitor terrain not selected for Map1',not any(core[y*3072+x] for x,y in retention.xy))
    check('no canonical Map1 core footprint on protected authentic surface',not any(x and y for x,y in zip(core,surface)))
    c=read('owner-directed-components.json')['rows'];cm={r['id']:r['map'] for r in c}
    check('all9285 modeled components covered exactly once',len(cm)==len(c)==len(original['chambers'])==9285)
    check('complete selected floor components preserved',all(not cm[r['id']] or all(mask[y*3072+x] for y,lo,hi in r['floor_spans'] for x in range(lo,hi+1)) for r in original['chambers']))
    labels=array('H',[0])*(3072**2);cs=original['chambers']
    for i,c in enumerate(cs,1):
        for y,lo,hi in c['floor_spans']:labels[y*3072+lo:y*3072+hi+1]=array('H',[i])*(hi-lo+1)
    roof_crossings=[];tfa=(a.static/'tfa.dat').read_bytes()
    for rid,r in source.items():
        if r['shape_class']!=14 or r['shape'] not in MOUNTAINS:continue
        x,y,z=r['world_xyz'];w,h=r['dimensions_xy']
        if r['shape'] not in {436,437,444,448,466,477} and r['frame']==0 and tfa[r['shape']*3+2]&128:x,y,w,h=x//16*16+15,y//16*16+15,16,16
        touched={labels[((y-dy)%3072)*3072+(x-dx)%3072] for dy in range(h) for dx in range(w)}-{0}
        if any(cm[cs[i-1]['id']]!=rmap[rid] for i in touched):roof_crossings.append(rid)
    check('independent native expanded roof footprints never cover opposite-owner floor',not roof_crossings)
    check('selected authored points preserved with explicit owner corner terrain exclusions',all(mask[xyz[1]*3072+xyz[0]] or any(e['site']==key and e['xyz']==xyz for e in d['corner_authored_point_terrain_exemptions']) for key,xyz in load(a.private/'mandatory-map1-authored-points.json')))
    check('Fawn city whole roots retained',all(rmap[rid]==0 for rid,r in source.items() if 800<=r['world_xyz'][0]<=1215 and 1632<=r['world_xyz'][1]<=1951))
    check('upper-left complete allocation migrates',all(rmap[rid]==1 for rid,r in source.items() if 48<=r['world_xyz'][0]<=255 and 0<=r['world_xyz'][1]<=95))
    cleanup=(a.private/'corner-ocean-cleanup-mask.bin').read_bytes()
    from owner_geographic_corrections import derive
    upper,expected_cleanup,correction=derive(a.static,records)
    check('correction selectors reproduce original instance data',cleanup==expected_cleanup and correction==d['owner_geographic_corrections'])
    check('whole upper-left original nonwater context preserved',all(not a or b for a,b in zip(upper,mask)))
    check('corner cleanup never copied to Map1',not any(a and b for a,b in zip(cleanup,mask)) and all(rmap[rid]==0 for rid in d['owner_geographic_corrections']['corner_surf_root_ids']))
    check('both complete opening stages migrate',all(rmap[rid]==1 for rid,r in source.items() if any(b[0]<=r['world_xyz'][0]<=b[2] and b[1]<=r['world_xyz'][1]<=b[3] for b in d['opening_stage_context_boxes'])))
    check('amber ocean structure migrates by owner direction',all(rmap[rid]==1 for rid,r in source.items() if 1984<=r['world_xyz'][0]<=2175 and 2432<=r['world_xyz'][1]<=2559))
    check('all5 barge assemblies retain original members together',len(d['barge_assemblies'])==5 and all(rmap[r['id']]==rmap[r.get('barge_attachment_id',r['id'])] for r in source.values() if r.get('barge_attachment_id')))
    check('no mixed root contacts or object projections',d['mixed_root_contacts_after_whole_allocation_extension']==d['new_derived_object_projections']==0)
    check('NPC global resource preserved once',len([r for r in d['opaque_native_actor_resources'] if r['member'].lower()=='npc.dat'])==1)
    terrain=d['terrain_template_dry_run']
    check('native chunk template capacity fits',terrain['fits_original_unsigned16_template_indices'] and terrain['original_template_count']+terrain['additional_unique_templates']==terrain['proposed_template_pool_upper_bound']<=65536)
    check('terrain RLE identity count not duplicated',sum(v for k,v in d['terrain_template_dry_run']['counts'].items() if k in ('RLE_map0','RLE_map1'))==sum(r['kind']=='TERRAIN_RLE' for r in source.values()))
    trans=read('owner-directed-transitions.json')['rows'];old={r['id']:r for r in read('transition-dispositions-proposal.json')['transitions']}
    check('all322 original transition identities',len(trans)==322 and {r['id'] for r in trans}==set(old))
    check('all original activation fields preserved',all(r['preserve']==old[r['id']]['preserve'] for r in trans))
    check('transition source owners equal canonical owners',all(r['source_map']==rmap[r['source_record_id']] for r in trans))
    check('intermap count recalculated',sum(r['treatment']=='NATIVE_TYPE11' for r in trans)==d['transitions']['NATIVE_TYPE11'])
    check('native11 only different-map coordinate eggs frame0or5',all(r['mode']=='coordinate' and r['source_map']!=r['destination_map'] and r['preserve']['frame'] in (0,5) and r['preserve']['original_coordinate_or_marker_selector']==255 for r in trans if r['treatment']=='NATIVE_TYPE11'))
    check('all8 matched marker queries remain same-map',sum(r['treatment']=='PRESERVE_NATIVE_MARKER_QUERY' for r in trans)==8 and all(all(m['map']==r['source_map'] for m in r['initial_matches']) for r in trans if 'initial_matches' in r))
    check('both original unmatched marker no-ops preserved',sum(r['treatment']=='PRESERVE_ORIGINAL_UNMATCHED_NOOP' for r in trans)==2)
    check('native11 no new hatch mechanism',all(not r['native_hatch_dependency'] for r in trans if r['treatment']=='NATIVE_TYPE11'))
    check('6B6 original caller separation still holds for new88',all(r['nearest_native11_chebyshev']>30 and r['quality']==1 for r in d['native11_bounded_review']['6b6_initial_caller_distances']))
    for n,count in [('actors',356),('schedules',581),('literal-movement',158),('movement-contracts',263),('placement-table',81),('spatial-dependencies',8782),('classifier-probes',9)]:
        rows=read('owner-directed-'+n+'.json')['rows'];check('complete '+n+' census',len(rows)==count)
    check('all468 computed destinations rebound',sum(len(r['destinations']) for r in read('owner-directed-computed-destinations.json')['rows'])==468)
    check('all89 unused actor flags unchanged',sum(r['unused'] for r in read('owner-directed-actors.json')['rows'])==89)
    check('all actor identities and original unused states preserved',{r['npc']:r['unused'] for r in read('owner-directed-actors.json')['rows']}=={r['id']:r['unused'] for r in original['npcs']})
    check('all schedule row and NPC associations preserved',{r['row']:r['npc'] for r in read('owner-directed-schedules.json')['rows']}=={i:r['id'] for i,r in enumerate(original['schedules'])})
    check('all8782 source site mechanisms remain identical',[(r['id'],r['intrinsic'],r['rule']) for r in read('owner-directed-spatial-dependencies.json')['rows']]==[(r['id'],r['intrinsic'],r['rule']) for r in read('spatial-dependency-dispositions-proposal.json')['sites']])
    check('new derived context is not an engine implementation claim',d['new_derived_object_projections']==0 and not d['conversion_authorized'] and not d['M1_accepted'])
    recovery=(a.private/'future-ocean-recovery-candidates.bin').read_bytes()
    check('future recovery proposal fingerprint',hashlib.sha256(recovery).hexdigest()==d['future_ocean_recovery_candidate_sha256'])
    check('future recovery excludes authentic surface and O1',not any(x and y and not z for x,y,z in zip(recovery,surface,(a.private/'corner-ocean-cleanup-mask.bin').read_bytes())) and not any(recovery[y*3072+x] for x,y in retention.xy))
    check('no future ocean fill authorized',not d['future_ocean_fill_authorized'] and not d['terrain_template_dry_run']['fill_authorized'])
    v=read('owner-directed-visible-surroundings.json')
    halo=(a.private/'map1-visible-background-mask.bin').read_bytes()
    needed=(a.private/'map1-visible-required-mask.bin').read_bytes()
    conflict=(a.private/'map1-visible-conflict-mask.bin').read_bytes()
    copies=load(a.private/'map1-background-scenery-copies.json')
    check('all visible-context masks have full binary world dimensions',all(len(m)==3072**2 and not set(m)-{0,1} for m in (core,halo,needed,conflict)))
    check('original content core fingerprint retained',hashlib.sha256(core).hexdigest()==v['core_mask_sha256'])
    check('visible background fingerprint',hashlib.sha256(halo).hexdigest()==v['added_background_mask_sha256'])
    check('required visible envelope fingerprint',hashlib.sha256(needed).hexdigest()==v['required_envelope_sha256'])
    check('retained-context overlap fingerprint',hashlib.sha256(conflict).hexdigest()==v['conflict_mask_sha256'])
    check('every required context cell preserved except explicit corner cleanup',all((not n) or m or c for n,m,c in zip(needed,mask,cleanup)))
    check('preservation is exactly content core plus original visible background',all(m==bool(c or h) for m,c,h in zip(mask,core,halo)))
    check('all connected Map1 selections receive context rule',sum(r['core_tiles'] for r in v['allocations'])==sum(core) and all(core[r['seed_world_xy'][1]*3072+r['seed_world_xy'][0]] for r in v['allocations']))
    check('canonical roots unchanged from owner-correction checkpoint',d['canonical_root_selection_sha256']=='af0a5800461951e89466889c9a8d57daea3112859cb8a5d8bcba9a90c828f9fc')
    check('independent scenery copies are only whole original native surf/waves',len(copies)==v['independent_decorative_terrain_copies'] and all(source[c['source_root_id']]['kind']=='TERRAIN_RLE' and source[c['source_root_id']]['name'] in ('surf','waves') and rmap[c['source_root_id']]==0 for c in copies))
    check('terrain dry run accounts for independent scenery copies',d['terrain_template_dry_run']['counts'].get('independent_Map1_background_scenery_instances',0)==len(copies))
    # Independent samples test dilation across wrap and each side of source runs.
    from owner_visible_surroundings import RADIUS
    def nearby(x,y):
        for yy in range(y-RADIUS,y+RADIUS+1):
            row=core[(yy%3072)*3072:(yy%3072+1)*3072]
            for xx in range(x-RADIUS,x+RADIUS+1):
                if row[xx%3072]:return True
        return False
    probes=[(0,0),(3071,3071),(320,2500),(400,2368),(544,2720),(2086,2454),(64,128),(1536,1536)]
    check('independent native-coordinate context and wrap samples',all(bool(needed[y*3072+x])==nearby(x,y) for x,y in probes))
    check('both opening shores have original ocean surroundings in Map1 mask',all(mask[y*3072+x] for x,y in [(352,2500),(400,2400),(480,2680),(544,2500)]))
    check('context work does not claim converted runtime fidelity',v['runtime_fidelity']=='NOT_TESTED' and not v['conversion_authorized'])
    manifest=read('owner-directed-design-manifest.json')
    check('all current matrix fingerprints match manifest',all(hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest()==r['sha256'] for r in manifest['matrix_files'].values()))
    current=[load(ROOT/r['path']) for r in manifest['matrix_files'].values()]
    check('generated matrices bind the exact proposed partition',all(r.get('partition_sha256',digest(d))==digest(d) for r in current))
    check('review readiness is distinct from M1 acceptance',manifest['owner_review_ready'] and not manifest['M1_accepted'] and not manifest['implementation_authorized'])
    fixups=read('owner-directed-native-fixups.json')['rows']
    check('all13 native patch registrations follow explicit source owners',len(fixups)==13 and all(all(c['map']==r['registration_map'] for c in r['candidate_root_maps']) for r in fixups))
    visual=load(ROOT/'validation/owner-directed-review-visuals.json')
    selectors=load(a.private/'visual-selectors.json');normalized={k:sorted(v) if k in ('migration','extensions','monitor') else v for k,v in selectors.items()}
    check('current exact visual selector geometry matches reviewed PNG input',digest(normalized)==visual['selector_geometry_semantic_sha256'])
    check('renderer source fingerprint matches image receipt',hashlib.sha256((ROOT/visual['renderer']).read_bytes()).hexdigest()==visual['renderer_sha256'])
    image_ok=True
    for item in visual['images']:
        path=a.images/item['name']
        if not path.exists():image_ok=False;continue
        raw=path.read_bytes();image_ok&=hashlib.sha256(raw).hexdigest()==item['sha256'] and struct.unpack_from('>II',raw,16)==(item['width'],item['height'])
    check('all12 local copyrighted PNGs match dimensions and fingerprints',len(visual['images'])==12 and image_ok)
    check('full-world images sampled from native tiles at6144 world pixels',all(r['width']==6144 and r['height']==6254 for r in visual['images'] if r['name'].startswith('World-')) and visual['full_world_render_pixels_per_tile']==2)
    check('local gallery exists without publishing imagery',(a.images/'index.html').exists() and not visual['future_coastline_or_ocean_fill_depicted'])
    print(json.dumps({'pass':all(r['pass'] for r in checks),'scope':'Structural/provenance design checks only; no candidate runtime or owner acceptance','checks':checks},indent=2))
    return int(not all(r['pass'] for r in checks))


if __name__=='__main__':raise SystemExit(main())
