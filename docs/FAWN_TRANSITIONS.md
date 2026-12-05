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
