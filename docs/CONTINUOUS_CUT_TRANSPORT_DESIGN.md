# Proposed continuous-cut transport design

**Current scope after owner approval:** O1 eliminates every Monitor-specific seam requirement. The mechanism below is a conditional historical design reference only for a future geographically justified, separately approved relocation. Do not implement it for retained Monitor geography.


This is an unimplemented engineering proposal for O1 in the consolidated review.
It applies to new cuts in formerly continuous geography. Existing authored stairs
retain original eligibility and behavior. No cut or engine change is approved.

## Demonstrated gap and affected domains

At engine revision `dcf7e4f9f1ffd7a6b02cfbf27235de155ddb3b62`,
`Teleport_egg::hatch_now` requires a party trigger. `teleport_party` clears Avatar
and transferred companion actions and chooses nearby companion placements.
`If_else_path_actor_action` owns and deletes success/failure actions. Destroying
an in-flight action for party teleport cannot preserve its callback continuation.
`Actor::approach_another` already relocates remote actors before pathing; this is
not physical seam crossing. `approach_avatar` has a mapless distance shortcut.

| Domain | Concrete exposure | Required behavior |
| --- | --- | --- |
| Cache | CUT-U03-CACHE-EAST: x799/800,y2680..2683,z0 | Preserve one quality98 door on Map1; crossing never unlocks it. |
| Memorial | CUT-U04-MEMORIAL-EAST: x801/802,y2630..2633,z0 | Preserve one curtain and handler2A6 on Map1. |
| Schedule | Harnna's647,2563,0 duty versus Monitor duties | Resolve map through schedule metadata; do not infer that this mouth is her route. |
| Scripted scene | 6F5:00A/011/018 proximity;6F5:02D Thoxa211 approach | Map-qualify presence and preserve deliberate offscreen approach semantics. |
| Opportunistic movement | Any capable actor reaching either aperture, including generated actors and hostile pursuit | Route by capability, not a list of initial NPC IDs. Static initial positions cannot prove absence. |
| In-flight path | Any actual player/schedule/combat/script route through the aperture | Preserve final map/XYZ and callback/failure ownership. Straight endpoint lines do not prove route. |
| Interaction/attack | Original reach, perception or projectile spanning the opening | Preserve range, obstruction and target identity; Avatar arrival alone is insufficient. |

The32 accepted collar walks establish original local clearance only. Separated
transport, callbacks, interaction, combat and projectiles remain NOT TESTED.

## Opt-in seam manifest and routes

Propose restoration-only `sirlink.map`, versioned and bound to the partition/input
digest. A directed edge records cut/direction ID, source/destination map, trigger
cells, destination mapping, movement/lift aperture, reciprocal edge, landing collar
and supporting ownership selectors. Preserve original XYZ from the
[cut proposals](../inventory/entrance-cut-proposals.json). Reject duplicate IDs,
invalid maps, ambiguous apertures, unowned landings and incoherent reciprocity.
No nearest-room inference or generic remote-map teleport is permitted.

Routes consist of map-qualified local path legs and approved seam edges, using
native actor footprint, movement class, doors, obstruction and original distance
costs. A seam adds no fictitious walking distance. Preserve ordinary XYZ path
arrays; restoration adapters supply destination map separately when required.
An ordinary actor step crossing an aperture uses the same edge even without a
precomputed remote route. Check full target footprint and lift before transfer.
Ground apertures must not intercept unrelated upper floors at the same XY.
Exact lift/capability selectors remain a geometry obligation; z0 Avatar clearance
does not establish them for walking/swimming/flying/ethereal/raised actors.

## Transfer transaction and continuation

1. Resolve live actor identity, action owner, route continuation and source map/XYZ.
   Load/check destination without changing the active view or advancing time.
2. If blocked/unavailable, leave placement and continuation intact and use native
   blocked-path/retry/failure rules. Do not report arrival or success.
3. Commit one actor's map/placement and spatial memberships atomically. Retain its
   identity, inventory, scripts, targets, schedule and logical action. Rebuild only
   map-bound local path state; do not destroy the outer callback-owning action.
4. Continue remaining legs. Success occurs exactly once at the final destination;
   failure uses the original terminal contract. A seam hop is neither outcome.
5. Update view/map/palette only for Avatar transit. Nonparty crossing never moves
   Avatar/camera. Companions cross independently according to physical ability;
   do not sweep waiting/dead/disabled actors across or apply party-teleport
   exclusions to an actor capable of ordinary physical crossing.

A per-actor directed-edge guard prevents synthetic reciprocal activation until
the actor leaves the landing aperture. Actual walking back remains legal. Process
native destination eggs/hazards exactly once under their original criteria; do
not suppress all eggs or activate two copies of one logical source.

## Interaction, perception and view

Transport alone is insufficient for O1. Treat the adjacent collar as a second
bounded spatial domain for perception, reach, click selection and attacks through
the aperture. Clip adjacency to the approved opening, original range/coordinates
and native door/curtain obstruction. Equal XY elsewhere on another map is not
proximity. Select each target's unique owning identity once, including where
context overlaps. Projectiles must obey the same opening and obstruction rules.

Cross-seam rendering needs a scoped neighboring-map view of that opening without
moving Avatar or activating unrelated scenes. If this cannot preserve original
visible/reachable geography, revise or reject the cut in the consolidated review.
Do not silently accept a blank wall, stopped pursuit, lost interaction or an
invulnerable combat boundary. This is a substantive engine dependency beyond
ordinary type11 egg encoding.

## Persistence and candidate checks

Use the separate schedule contract for map-qualified pending duties. First record
native transient action/save behavior; preserve it rather than promise callback
resurrection the original did not provide. Never save half-transferred actors or
duplicate spatial membership. Validate partition/link versions before loading.

Compare against the original continuous world: both directions/all rows/diagonals;
multi-tile actors and relevant movement classes/lifts; blocked destination and
door states; individual party/nonparty/schedule/pursuit transit; success/failure
callbacks and interruptions; cross-opening range, click, sight and projectiles;
reciprocal re-entry; destination eggs once; save/load before/after/pending transit.
Assert final maps/positions and callback counts. Dispatch/clean exit is not PASS.

The16 proposed native eggs are a geometric demonstrator, not accepted final
transport under O1. Final generation must have one authoritative seam mechanism,
not independently active eggs plus actor transfers that can double-trigger.
Geometry, consolidated owner review, engine implementation and candidate tests
remain pending; existing original stairs stay outside this mechanism.

[Common context/view interfaces](SPATIAL_CONTEXT_INTERFACES.md) now specify receiving-
map references, view preparation/composition/picking and atomic seam operations.
SI activate_cached remains a no-op; view-only map changes must not invoke travel
script/weather purges. All six retained memorial upper roots supply linkedMap1
context to preserve lower-passage overhead collision. Low-layer anchors do not
clip actor bodies; full footprints, flying/raised poses and mutable-overhead cases
remain mandatory candidate checks.

The [bounded alternative assessment](BOUNDARY_ALTERNATIVES.md) recommends retaining
the complete33-component Monitor allocation onMap0 where its footprint is acceptable.
That avoids these two new seams; it does not prove every other separation can avoid
them. Retain this mechanism wherever required relocation genuinely cuts continuity.
Pure distance/viewport predicates retain native semantics across the declared
continuous spaces; do not add obstruction tests native did not perform.
