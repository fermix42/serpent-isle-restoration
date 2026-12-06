# Fawn off-envelope stair group — WP2/WP3

Eight directed teleport sources form four observed return relationships:
T-136/T-173, T-137/T-141, T-138/T-142 and T-139/T-144. The source/destination
records remain in the322-row inventory; no transitions were discarded or invented.
Provisional landing names use existing static contents, not asserted NPC ownership.

RunA observed five arrivals but retained overallFAIL because three approach paths
were not found. RunB approached those stairs from their paired landings and
verified all three remaining arrivals. Failed approaches and raw snapshots remain
local; the curated validation records both runs truthfully. No quest flags,
inventory, egg qualities or game resources were forced/modified.

Original source lifts include0,1 and4, while encoded destination landings use0.
Those lift differences are part of the mechanism; a relocation must retainXYZ
plus map, not flatten all floor heights. Current engine Teleport_egg supports
same-map coordinate eggs and intermap type11. This family can express a future
cross-map destination through data once ownership is approved; it does not itself
require a new engine transport rule. See objs/egg.h Egg_types and objs/egg.cc
Teleport_egg in the published DWD source.

This resolves mechanism/direction observations for eight of the34 off-envelope
records, not their migration ownership. The full34-record ownership register and
197 full-component decisions remain open. Exact cuts, surrounding schedules,
party variants, other quest states and future multi-map validation are separate.

All2148 protected entries and directory membership are unchanged. No game
implementation changes were made. See ../validation/fawn-off-envelope-20261205.json
and ../inventory/transition-groups.json for machine-readable summaries.


## Current native layer-context review

The earlier paragraph saying all34 scope decisions remain open is a historical
checkpoint; those records now have proposed treatments, with explicit design gates.
Accepted original arrivals remain valid mechanism evidence and are not restarted.

The [bounded layer-context review](../inventory/fawn-layer-context-review.json)
compares native roofed atlas4B/57 with original records. The north straw-cell context
XY976..1023,1552..1583 contains148 roots/14 descendants, including24 mountain-roof
pieces at storedZ15. T-136's source at1013,1578,4 is the only root anchored at lift4
in this context; T-173 returns to1013,1574,0 in the same context. The earlier proposal
put the former on Map0 and latter on Map1, without an explicit3D separating cut.
This is an ownership/layer inconsistency to reconcile, not evidence that the sole
raised egg belongs to actual surface geography. Surrounding room/root ownership
must be considered together before final migration approval.

The lower-storey review envelope XY928..991,1760..1823 contains792 roots with
substantial actual-town geometry at lifts5/6/11. It is deliberately not a migration
polygon. T-136/T-137's destinations at lift0 do not authorize moving that entireXY
rectangle or its upper buildings. Determine the lower-storey context and retain
actual-site surface structures; preserve all encoded source/destination lifts.
No canonical room ownership, new native route PASS or boundary acceptance is inferred.

## Whole north-pod proposed resolution

An exact48x32-tile scene selector now keeps all148 original roots and14 descendants
on proposedMap1, including the sole lift4 stair egg and original lift15 roofs. Raw
footprint audit finds no crossing roots. This overrides baseline floor-component
recommendations inside the explicit scene only; it does not move actual town upper
structures or claim an approved cut. T-136 source becomesMap1, agreeing with the
nearby T-173 return. Original source/arrival observations are unchanged.

The same point resolver now follows scene selectors for scripted destinations:
17D:12E literal movement,625:3D4 arrest target992,1568,0 and four9AC helper destination
records inside this pod now proposeMap1. This arrest association supports contextual
naming as a detached arrest/straw-cell allocation, without asserting a canonical title.
No initial actor/schedule anchor lies inside the pod. Town lower-room/basement versus
actual aboveground ownership remains a separate unresolved layer decision.
