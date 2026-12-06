"""Check simplified design and retained exact selectors; never generate game data."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--private', type=Path, required=True)
    a = p.parse_args()
    read = lambda name: json.loads((ROOT / name).read_text(encoding='utf-8'))
    d = read('inventory/native-two-map-architecture.json')
    old = read('inventory/owner-directed-partition-design.json')
    manifest = read('inventory/owner-directed-design-manifest.json')
    track = read('tracking/project.json')
    checks = []
    def check(name, result):
        checks.append({'check': name, 'pass': bool(result)})
    check('authorized implementation does not claim candidate runtime',
          d['implementation_authorized'] and d['candidate_runtime'] == 'NOT_TESTED'
          and manifest['M1_accepted'] and manifest['implementation_authorized'])
    check('full original Map01 terrain has no crop',
          d['map01']['terrain_extent'] == [3072, 3072] and d['map01']['terrain_tiles'] == 9437184)
    check('initial ocean is WP4 and detailed coast follows campaign acceptance',
          d['map00']['initial_ocean_stage'] == 'WP4_INITIAL_CANDIDATE'
          and d['sequence'].index('WP4_INITIAL_MAP00_OCEAN') < d['sequence'].index('WP6_SI_AND_SILVER_SEED_CAMPAIGNS')
          < d['sequence'].index('OWNER_GAMEPLAY_ACCEPTANCE') < d['sequence'].index('WP7_COAST_REFINEMENT'))
    check('demonstrated prerequisites precede conversion',
          d['sequence'].index('DEMONSTRATED_ENGINE_PREREQUISITES') < d['sequence'].index('WP4_TWO_COMPLETE_TERRAINS'))
    check('Map01 player sailing prohibited', d['map01']['player_sailing'] == 'PROHIBITED')
    check('five narrow source-supported dependencies retained', set(d['engine_dependencies']) == {'2','3','4','5','6'})
    check('speculative rendering transport and overlap requirements retired',
          len(d['retired_requirements']) == 10 and '174537_TILE_ORANGE_WORKLIST' in d['retired_requirements']
          and 'CUSTOM_RENDERER' in d['retired_requirements'])
    for name, key in [('canonical-root-selectors.json', 'root_sha256'), ('contained-selectors.json', 'contained_sha256')]:
        rows = json.loads((a.private / name).read_text(encoding='utf-8'))
        check('unchanged exact ' + name, digest(rows) == d['canonical_ownership'][key])
        check('unique valid identities ' + name,
              len(rows) == len({r['id'] for r in rows}) and set(r['map'] for r in rows) == {0,1})
        check('retained totals ' + name,
              dict(Counter(str(r['map']) for r in rows)) == d['canonical_ownership']['root_maps' if key == 'root_sha256' else 'contained_maps'])
    roots = json.loads((a.private / 'canonical-root-selectors.json').read_text(encoding='utf-8'))
    owners = {r['id']: r['map'] for r in roots}
    descendants = json.loads((a.private / 'contained-selectors.json').read_text(encoding='utf-8'))
    check('all descendants inherit their canonical root', all(r['map'] == owners[r['root_id']] for r in descendants))
    ocean = d['map00']['ocean_selector']
    mask = (a.private / ocean['private_member']).read_bytes()
    check('exact ocean selector length and binary encoding', len(mask) == 3072**2 and set(mask) <= {0,1})
    check('exact ocean stencil fingerprint', hashlib.sha256(mask).hexdigest() == ocean['sha256'] == old['future_ocean_recovery_candidate_sha256'])
    check('exact ocean stencil count', sum(mask) == ocean['tiles'] == 3000606)
    corner = (a.private / 'corner-ocean-cleanup-mask.bin').read_bytes()
    check('all1920 directed corner cells in initial ocean', sum(corner) == 1920 and all(not c or m for c,m in zip(corner,mask)))
    guard = (a.private / 'authentic-surface-retention-guard.bin').read_bytes()
    check('authentic surface guard retains prior fingerprint', hashlib.sha256(guard).hexdigest() == old['authentic_surface_protection']['effective_retention_guard_sha256'])
    check('ocean respects surface protection except explicit corner override',
          all(not (m and g) or c for m,g,c in zip(mask,guard,corner)))
    rows = read('inventory/owner-directed-transitions.json')['rows']
    counts = Counter(r['treatment'] for r in rows)
    check('all322 transition identities retained', len(rows) == len({r['id'] for r in rows}) == 322)
    check('native88 Type11 and224 Type7 retained',
          counts['NATIVE_TYPE11'] == 88 and counts['NATIVE_TYPE7_MAP0'] == 62
          and counts['NATIVE_TYPE7_MAP1'] == 162 and not d['teleports']['parallel_routing'])
    approval = read(d['R3_approval'])
    check('R3 approves complete Option A without implementation or M1 acceptance',
          approval['decision'] == 'R3' and approval['option'] == 'A'
          and approval['status'] == 'OWNER_APPROVED' and not approval['implementation_authorized']
          and not approval['M1_accepted'] and not approval['canonical_selector_changes']
          and not approval['ocean_selector_changes'])
    check('approved turret links stay native same-map on Map01',
          all(r['source_map'] == r['destination_map'] == 1 and r['treatment'] == approval['turret_links'][r['id']]
              for r in rows if r['id'] in approval['turret_links'])
          and set(approval['turret_links']) == {'T-061','T-067'})
    check('approved R3 decision fingerprint and approval lists agree',
          manifest['R3_approval']['path'] == d['R3_approval']
          and manifest['R3_approval']['sha256'] == hashlib.sha256((ROOT / d['R3_approval']).read_bytes()).hexdigest()
          and d['approved_owner_decisions'] == manifest['approved_M1_decisions']
          == track['m1_deliverable_audit']['approved_decisions'] == ['O1','R1','R2','R3','R4'])
    check('manifest architecture fingerprint', manifest['architecture_contract']['sha256'] == hashlib.sha256((ROOT / manifest['architecture_contract']['path']).read_bytes()).hexdigest())
    check('all retained matrix fingerprints match', all(hashlib.sha256((ROOT / r['path']).read_bytes()).hexdigest() == r['sha256'] for r in manifest['matrix_files'].values()))
    check('project and owner gates synchronized', track['native_two_map_architecture']['path'] == manifest['architecture_contract']['path']
          and d['remaining_owner_decisions'] == manifest['owner_decisions_pending'] == track['m1_deliverable_audit']['remaining_owner_decisions'])
    check('later campaign coast and sailing packages remain not started', all(track['work_packages'][k]['status'] == 'NOT_STARTED' for k in ['WP6','WP7','WP8']))
    auth = read(d['implementation_approval'])
    check('M1 acceptance has explicit owner authorization and checkpoint', auth['M1_accepted'] and auth['implementation_authorized']
          and auth['reviewed_checkpoint'] == 'ca7cf1f478dab31592237a0890731fd0e167317c'
          and auth['approved_decisions'] == d['approved_owner_decisions'])
    result = {'pass': all(c['pass'] for c in checks), 'scope': 'Design/selector/provenance only; no converted resources or native gameplay validation', 'checks': checks,
              'not_tested': ['Candidate terrain/collision/rendering and scenery completeness', 'Natural separated opening', 'Map01 access/sequence breaking', 'Save/load and schedule runtime', 'Full SI and Silver Seed campaigns', 'Sailing', 'Owner acceptance']}
    print(json.dumps(result, indent=2))
    return int(not result['pass'])

if __name__ == '__main__':
    raise SystemExit(main())
