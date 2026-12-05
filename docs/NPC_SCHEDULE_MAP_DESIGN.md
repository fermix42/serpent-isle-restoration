# Proposed actor and schedule map design

The [map-only dependency inventory](../inventory/actor-schedule-map-bindings-proposal.json)
assigns proposed maps to original actor and schedule anchors using the same resolver
as the transition inventory. It publishes NPC IDs, original schedule row indices,
map evidence and conditional ownership flags. Complete original actor/schedule
coordinates, duties and resource distributions remain local.

| Population | Map0 | Map1 | Unresolved |
| --- | ---: | ---: | ---: |
|All356 initial records|218|138|0|
|267 active initial records|189|78|0|
|All581 schedule records|488|91|2|
|523 schedule records belonging to active actors|439|83|1|

These are point assignments, not actor-footprint certificates, final structural
cuts or proof any particular duty executes. Retain unused actor status. A dormant
record does not authorize reactivation. Aboveground conditional allocations retain
their explicit gates; being assigned a number here does not approve migration.

## Mixed authored domains

Seventeen actors have differing proposed initial/schedule maps or duties on both
maps. Ten are active: Iolo3, Hawk40, Harnna67, Gobl18/118, Baiyanda143, Bwundiai144,
Mwaerno145, Myauri146, Ivor158 and Sabrina217. Seven are unused:237,239,243,247,248,254,255. Their complete
map-only domain records remain in the inventory; unused entries stay inactive.

Do not infer a real crossing from these counts. Source/script review must establish
the current schedule, party/control state and actual entry path for each active
candidate. Harnna's original crypt duty has separately verified native encoding;
its activity7 is tend_shop, not prayer. Iolo and Sabrina have authored Wait duties,
which require the following distinction rather than automatic dismissal.

## Source-confirmed scheduling semantics

`Game_window::schedule_npcs` skips an actor whose **current** schedule is Wait and
skips targeted combat. It does not inspect a future duty's Wait type to establish
that its location is irrelevant. `Npc_actor::update_schedule` selects a change or
previous duty and passes its type/location to `Actor::set_schedule_and_loc`.
Explicit script schedule updates/reversion therefore need their own review.

The existing same-duty early return compares type and XYZ. The busy schedule
shortcut uses type and distance. Both need a destination-map comparison in any
future map-aware implementation. A same-XYZ duty on a different map is a different
destination. Existing offscreen teleport and Walk_to_schedule construction receive
XYZ without an independent target map. Inactive-map actor event handling can clear
actions and mark the actor dormant; do not rely on an active-map path walker to
complete an off-map crossing automatically.

## Proposed implementation contract

Use one global NPC identity. An opt-in restoration initial-map manifest must be
applied before native placement and schedule restoration, as described in
[engine contracts](M1_ENGINE_CONTRACTS.md). Do not initialize a duplicate actor on
each map or use late usecode relocation as equivalent evidence.

For original schedule entries, propose a restoration-owned map sidecar keyed by
the validated schedule input digest, NPC ID and original row index. It contains
map assignments only; the original schedule resource remains the input. Reject
an incompatible digest/index table rather than applying guessed ownership.
Unused actors remain unused. Resolve the two outstanding row assignments and final structural/eligibility
gates on all initial assignments before treating this as an executable manifest.

Runtime schedule replacement must update its map metadata together with duties.
Original callers retain the existing current-map behavior unless the restoration
explicitly supplies destination maps. New restoration callers must carry maps
through set/modify/revert/run schedule operations according to their actual native
contracts; a one-time static sidecar cannot qualify later script-generated duties.

Persist the selected target map together with pending walk-to-duty state and the
old/restored duty destination used by equality checks. Preserve callback/action
completion and actor eligibility. Cross-map duty changes require an explicit
transport rule approved with the entrance behavior contract; an ordinary portal
egg only establishes eligible-party travel, not scheduled NPC traversal.

## Required validation and remaining closure

WP4/WP5 must preserve original records and the single actor registry. Relevant
checks include initial map before schedule restoration; exact duty selection;
same-XYZ/different-map transitions; busy and already-restored comparisons; inactive
map execution; script replacement/reversion; current Wait/targeted combat; party,
dead and story-controlled actors; and save/load during a pending cross-map duty.
Verify actual actor map/arrival and subsequent duty execution, not dispatch alone.

Resolve the ten active mixed-domain candidates and outstanding anchors with
static caller/state analysis and focused disposable native checks where needed.
The map-only census and source review do not certify those behaviors. No actor,
schedule, save format, original resource or engine implementation was changed.


## Exact surface-anchor follow-up

The [38 reviewed point anchors](../inventory/spatial-anchor-reviews.json) supply
context for actual-site laboratory/shore, gatehouse, tower approach, exposed coast
and snowfield duties. They are exact points, not new structural polygons. Initial
actor bindings now have no numeric gaps; this does not settle final 3D ownership.
Gwani143/144/146 now join the mixed-domain candidates because their proposed cave
initial locations differ from exposed snowfield duties. No duty execution is inferred.

Three original automaton duties are in open ocean in native atlas8C. Retain their
original coordinates on Map0; applicability, control flags and actual arrival are
not certified. Do not repair authored points as part of map assignment. Remaining
unresolved rows are Shamino2's Wait anchor and unused Kessler237's duty. Their
activity/unused status is preserved while spatial meaning remains unresolved.
