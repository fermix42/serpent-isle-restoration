> Current M1: [simplified native two-map owner review](docs/M1_OWNER_REVIEW.md).
> Full original Map01 terrain, unique gameplay ownership, initial Map00 ocean in
> WP4. No conversion or engine/usecode implementation authorized. Older cropped
> terrain metrics below are historical where inconsistent with that review.

# Serpent Isle Restoration

**Current status: revised M1 ready for owner review; not accepted.**

Read the [consolidated owner review](docs/M1_OWNER_REVIEW.md),
[implementation specification](docs/OWNER_DIRECTED_IMPLEMENTATION_SPEC.md) and
[current machine-readable manifest](inventory/owner-directed-design-manifest.json).
Fawn city, authentic mainland and Monitor stayMap0. Only selected displaced
allocations are proposed for Map1. Copyrighted visual review files remain local.
No game conversion, usecode migration, production engine integration, ocean
restoration or sailing implementation has begun.

Preserve the original Serpent Isle campaign while restoring its physical geography:
separate underground/displaced regions from Map0, restore ocean/coastlines and,
after fidelity acceptance, enable meaningful maritime travel.

This continues the December4–5,2026 investigation. **No game map conversion,
usecode/NPC migration, ocean restoration or sailing implementation exists yet.**
The existing engine-only CLI enhancement is recorded separately.

- [Master tracker](https://github.com/fermix42/serpent-isle-restoration/issues/1) — current activities, dependencies and readiness.
- Development branch: `codex/restoration-baseline` in this public community repository.
- [Engineering plan](docs/ENGINEERING_PLAN.md), [baseline](docs/BASELINE.md),
  [decisions](docs/DECISIONS.md), [research ledger](docs/RESEARCH_LEDGER.md),
  [validation plan](docs/VALIDATION.md), [progress snapshot](tracking/project.json).
- [Engine dependency tracker](https://github.com/fermix42/serpent-isle-restoration/issues/10) records the audited DWD engine enhancement and its public issue/branch.

## Current research

45 review areas;322 teleport eggs;263 movement sites across136 functions;
581 original schedule records;1391 larger floor-model candidates, **not1391
certified rooms**.197 full-component ownership decisions and34 off-envelope
teleport records remain explicit. Verified observations include keyed cells/cache,
Kosric memorial access, selected stairs, Hawk voyage, forest travel and nine initial
maze sources. Two marker eggs are observed no-ops in the baseline, not invented exits.

## Working architecture

Map0 stays the overworld. Copy the original world into a secondary map, partition
appropriate regions while preservingXYZ, correct map-aware transitions/behavior,
then restore ocean. Special interiors, trials, dreams, detached surface areas and
Silver Seed need individual scope decisions. This is a working strategy, not an
approved set of polygons or final map IDs.

## Start here

```sh
python tools/validate_project.py
```

No game files are needed for structural validation. Native investigation requires
owner-supplied original assets, the existing DWD unified CLI and fresh disposable
checkpoints; see [procedures](docs/PROCEDURES.md). Raw evidence is retained locally,
indexed by hashes in [the manifest](research/evidence-manifest.json), and is not
uploaded. [Publication boundaries](docs/PROVENANCE.md) separate public engineering from restricted local evidence.

## Work packages

- [WP1 — Research consolidation and project baseline](https://github.com/fermix42/serpent-isle-restoration/issues/2): baseline complete; remote references verified
- [WP2 — World geography and transition inventory](https://github.com/fermix42/serpent-isle-restoration/issues/3): research partial
- [WP3 — Spatial dependency audit](https://github.com/fermix42/serpent-isle-restoration/issues/4): research partial
- [WP4 — Reproducible map separation tooling](https://github.com/fermix42/serpent-isle-restoration/issues/5): implementation not started
- [WP5 — Usecode, NPC and engine integration](https://github.com/fermix42/serpent-isle-restoration/issues/6): implementation not started
- [WP6 — Original campaign fidelity and regression validation](https://github.com/fermix42/serpent-isle-restoration/issues/7): implementation not started
- [WP7 — Ocean and coastline restoration](https://github.com/fermix42/serpent-isle-restoration/issues/8): implementation not started
- [WP8 — Sailing and maritime exploration](https://github.com/fermix42/serpent-isle-restoration/issues/9): implementation not started

No full campaign fidelity or release readiness is claimed. The owner performs
final gameplay acceptance. This independent fan project is not an official Exult
Team or Ultima release; see [NOTICE](NOTICE.md).

Latest WP2 progress: both remaining forest sources passed native arrival checks; all initial forest outbound/return placements are now individually observed. See [curated validation](validation/forest-additional-20261205.json).

Public engine dependency: [DWD issue](https://github.com/fermix42/dwd-exult/issues/1) and [published development branch](https://github.com/fermix42/dwd-exult/tree/codex/si-restoration-cli). Publication tracker[#10](https://github.com/fermix42/serpent-isle-restoration/issues/10) is complete; no release or campaign acceptance is implied.

Current owner corrections: upper-left void/island and amber structure migrateMap1; extreme upper-left, upper-right and lower-right shore fragments become ocean during WP7 without Map1 copies. Fawn and Monitor stayMap0. No conversion is authorized. See the consolidated M1 owner review for exact selectors.

Map1 preservation now includes original visible surroundings, separately from migration ownership. See `inventory/owner-directed-visible-surroundings.json` and the M1 review for context masks, ocean around the opening shores, independent surf/wave scenery and explicit retained-context visibility/collision gates. No converted rendering or M1 acceptance is claimed.
