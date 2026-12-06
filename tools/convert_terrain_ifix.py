"""Generate the terrain/IFIX stage of WP4 in a fresh private output directory.

This is a converter component, not yet an installable integrated candidate.
IREG/NPC/usecode integration and native qualification remain separate requirements.
"""
import argparse
import hashlib
import json
from pathlib import Path

from native_resources import ocean_terrain, partition_ifix, read_flex

ROOT = Path(__file__).resolve().parents[1]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--static',type=Path,required=True)
    p.add_argument('--private-selectors',type=Path,required=True)
    p.add_argument('--fixtures',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    a = p.parse_args()
    load = lambda f: json.loads(f.read_text(encoding='utf-8'))
    architecture = load(ROOT/'inventory/native-two-map-architecture.json')
    if not architecture['implementation_authorized']:
        raise ValueError('WP4 implementation has not been authorized')
    target = a.output.resolve()
    if target.exists() or not target.is_relative_to(ROOT.parents[1]/'test-output'):
        raise ValueError('Use a fresh private directory under workspace test-output')
    if target.is_relative_to(a.static.resolve()) or a.static.resolve().is_relative_to(target):
        raise ValueError('Output overlaps original resources')
    expected = load(ROOT/'inventory/owner-directed-partition-design.json')
    fixture = load(a.fixtures/'m1-world-records-barge-aware.json')
    if sha((a.fixtures/'m1-world-records-barge-aware.json').read_bytes()) != expected['inputs']['m1-world-records-barge-aware.json']:
        raise ValueError('Original source fixture fingerprint mismatch')
    source_hashes = {}
    for name, value in fixture['source_sha256'].items():
        if Path(name).name != name:
            raise ValueError('Unbounded source fixture name')
        source_hashes[name] = sha((a.static/name).read_bytes())
        if source_hashes[name] != value:
            raise ValueError('Original source mismatch: '+name)
    selectors = load(a.private_selectors/'canonical-root-selectors.json')
    selector_sha = sha(json.dumps(selectors,sort_keys=True,separators=(',',':')).encode())
    if selector_sha != architecture['canonical_ownership']['root_sha256']:
        raise ValueError('Unapproved canonical ownership selectors')
    owners = {r['id']:r['map'] for r in selectors}
    if len(owners) != len(selectors):
        raise ValueError('Duplicate original canonical identity')
    ocean = (a.private_selectors/'future-ocean-recovery-candidates.bin').read_bytes()
    if sha(ocean) != architecture['map00']['ocean_selector']['sha256']:
        raise ValueError('Unapproved ocean stencil')
    terrain_roots = [r for r in fixture['records'] if r['kind']=='TERRAIN_RLE']
    if any(r['shape_class'] != 0 or r['door_flag'] or r['parent_id'] is not None for r in terrain_roots):
        raise ValueError('Terrain contains gameplay class/container/door requiring explicit treatment')
    if any(owners[r['id']]==1 and not ocean[r['record_offset']] for r in terrain_roots):
        raise ValueError('Relocated original terrain instance outside approved ocean stencil')
    removals={r['id'] for r in terrain_roots if owners[r['id']]==0 and ocean[r['record_offset']]}
    if removals != set(expected['owner_geographic_corrections']['corner_surf_root_ids']):
        raise ValueError('Ocean removes retained terrain beyond approved corner surf exceptions')
    resources, terrain = ocean_terrain((a.static/'u7map').read_bytes(),(a.static/'u7chunks').read_bytes(),ocean)
    target.mkdir(parents=True)
    (target/'.incomplete').write_text('Terrain/IFIX component stage; NOT AN INSTALLABLE CANDIDATE\n',encoding='utf-8')
    output_hashes = {}
    def write(name,data):
        path=target/name
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(data)
        output_hashes[name]=sha(path.read_bytes())
        if output_hashes[name] != sha(data):
            raise ValueError('Output readback mismatch: '+name)
    for name,data in resources.items():
        write(name,data)
    counts=[0,0]
    for sc in range(144):
        name=f'u7ifix{sc:02x}'
        native=(a.static/name).read_bytes()
        outputs, row=partition_ifix(native,name,owners)
        if sum(row) != sum(len(x)//4 for x in read_flex(native)):
            raise ValueError('IFIX identity accounting mismatch')
        for m,data in enumerate(outputs):
            write(name if m==0 else 'map01/'+name,data)
            counts[m]+=row[m]
    for name,value in source_hashes.items():
        if sha((a.static/name).read_bytes()) != value:
            raise ValueError('Original source changed during conversion: '+name)
    report={'schema_version':1,'stage':'TERRAIN_IFIX_COMPONENT_ONLY','installable_candidate':False,
            'input_sha256':source_hashes,'canonical_selector_sha256':selector_sha,
            'ocean_selector_sha256':sha(ocean),'terrain':terrain,'ifix_root_counts':counts,
            'terrain_context_policy':'Map01 preserves original native terrain including independent class0 terrain scenery. IFIX/IREG canonical gameplay is not duplicated. Derived terrain context identities are separate from canonical source ownership.',
            'map01_independent_terrain_context_instances':sum(owners[r['id']]==0 for r in terrain_roots),
            'intentional_map00_corner_surf_removals':len(removals),
            'output_sha256':output_hashes,'original_source_files_unchanged':True,
            'not_implemented_by_this_component':['IREG/contents/barge partition','NPC/schedule metadata','Save guard manifest and initgame','Usecode integration','Native runtime validation']}
    (target/'terrain-ifix-stage.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'stage':report['stage'],'outputs':len(output_hashes),'terrain':terrain,'ifix_root_counts':counts}))
    return 0


if __name__=='__main__':
    raise SystemExit(main())
