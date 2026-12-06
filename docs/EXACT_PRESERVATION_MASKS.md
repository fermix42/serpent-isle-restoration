# Exact proposed terrain-preservation masks

These are analysis masks, not generated maps or approval to fill terrain. Each
contains9437184 row-major bytes, one0/1 byte per original XY cell. Raw masks remain
local; the public [root report](../inventory/root-ownership-reconciliation-proposal.json)
records recipes, source/rule hashes, staged counts and final digests.

| Map | Preserved cells | SHA256 |
| --- | ---: | --- |
| Map1 |1741758|`db8ba1d96bc0227a8636f24e3c1c42732ada12c40ce80b6d17a0a0572b711c38`|
| Map0 |9406720|`38a87a21a6a26bcd0a62a7d0968a97f4f2c08e0a578e4af1e8e1fdecc4f4170b`|

## Map1 recipe

Start with the fingerprinted proposed floor mask. Exclude exact full-column Map0
retention volumes. Union canonical Map1 whole-root raw footprints, required Map1
linked-context footprints, the five exact detached scenes, reviewed Monitor collars
and directed cut cells, and three authored void-cell preservation exceptions.
Fail on a Map1 footprint/scene/collar conflicting with a full-column Map0 retention.
Preserve complete original terrain cell words, including reflection bits.

The resulting mask covers all1126 reviewed Map1 point records. The three void
exceptions preserve original1430 cells for T-016/T-196/unused536; they do not repair
questionable destinations or activate an unused actor. All four formerly changing
landing cells now belong to complete retained Map0 contexts, not Map1 exceptions.

## Map0 recipe before WP7

Conservatively retain original terrain everywhere except the five exact detached
scene selectors already proposed for complete Map1 relocation. Do not infer a
Map0 ocean/fill polygon from every Map1 roof or raw footprint. This retains original
geographic terrain while separation moves canonical objects and uses explicit
linked context. It avoids premature coastline reconstruction.

The mask covers all1160 reviewed Map0 point records and162205 canonical/context
root footprint checks, with zero conflicts. Outside the five positive scene
selectors, later terrain changes require a separately reviewed explicit selector;
there is no blanket permission to replace land beneath actual mountains/buildings.

## Limits and candidate gates

Preserved terrain is not a playable-volume or collision certificate. Native
geometry, shared-context state, new seam behavior and every affected movement/lift
class remain subject to V04/V10. The conservative Map0 terrain must not become an
accessible duplicate underground world; inspect actual ingress/egress, interactions
and native obstruction in the candidate. A leak is failure requiring a corrected
explicit boundary/closure rule, not permission to guess water or add arbitrary
portals. No mask or candidate test silently approves an unreviewed cut.

`audit_root_ownership_plan.py --preserved-mask-output <local.bin>
--map0-preserved-mask-output <local.bin>` optionally materializes these analysis
masks outside the public repository. It refuses to overwrite different retained
mask bytes. The tool writes no game map, terrain template, original resource,
configuration or save. Both proposal fills remain unauthorized.
