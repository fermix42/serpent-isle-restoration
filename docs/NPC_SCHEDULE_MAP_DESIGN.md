# Proposed actor and schedule map design

**Current owner-directed supersession:** [M1 owner review](M1_OWNER_REVIEW.md) and
[implementation specification](OWNER_DIRECTED_IMPLEMENTATION_SPEC.md) control the
revised scope. Numerical counts and cut/projection examples below are historical
where superseded. No continuous-cut or shared mutable projection backend is
required by the revised proposal. No implementation or M1 acceptance is implied.

**O1 supersession:** The complete Monitor allocation and Harnna duty remain nativeMap0. Monitor cuts, callback/proximity adapters and six memorial projections are eliminated. Other numericalMap1 hypotheses require geographic evidence and remaining owner approval before they can create engine requirements. EarlierB-specific figures/examples below are historical; current matrices and M1_DECISION_PACKAGE.md govern.


The [map-only dependency inventory](../inventory/actor-schedule-map-bindings-proposal.json)
assigns proposed maps to original actor and schedule anchors using the same resolver
as the transition inventory. It publishes NPC IDs, original schedule row indices,
map evidence and conditional ownership flags. Complete original actor/schedule
coordinates, duties and resource distributions remain local.

| Population | Map0 | Map1 | Unresolved |
| --- | ---: | ---: | ---: |
|All356 initial records|218|138|0|
|267 active initial records|189|78|0|
|All581 schedule records|490|91|0|
|523 schedule records belonging to active actors|440|83|0|

These are point assignments, not actor-footprint certificates, final structural
cuts or proof any particular duty executes. Retain unused actor status. A dormant
record does not authorize reactivation. Aboveground conditional allocations retain
their explicit gates; being assigned a number here does not approve migration.

## Mixed authored domains

Seventeen actors have differing proposed initial/schedule maps or duties on both
maps. Nine are active afterO1: Iolo3, Hawk40, Gobl18/118, Baiyanda143, Bwundiai144,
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
Unused actors remain unused. Resolve final structural/eligibility gates on all
assignments before treating this as an executable manifest.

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

The [50 reviewed point anchors](../inventory/spatial-anchor-reviews.json) supply
context for actual-site laboratory/shore, gatehouse, tower approach, exposed coast
and snowfield duties. They are exact points, not new structural polygons. Initial
actor bindings now have no numeric gaps; this does not settle final 3D ownership.
Gwani143/144/146 now join the mixed-domain candidates because their proposed cave
initial locations differ from exposed snowfield duties. No duty execution is inferred.

Three original automaton duties are in open ocean in native atlas8C. Retain their
original coordinates on Map0; applicability, control flags and actual arrival are
not certified. Do not repair authored points as part of map assignment. Shamino2's Wait anchor retains original Map0 ocean metadata; unused Kessler237's
duty is proposed Map1 cavern void context beneath a stored mountain roof. Neither
is a certified walkable landing. Preserve Wait control and unused status; these
point assignments do not authorize travel, duty execution or actor reactivation.


## Mixed-actor entry dependency census

The [direct-entry dependency census](../inventory/mixed-actor-entry-dependencies.json)
reproduces112 relevant intrinsic call sites across the nine existing entry functions
identified by the original research inventory. It scans complete functions, including
Harnna beyond the previously abbreviated diagnostic display. It records direct helper
calls for follow-up without publishing instruction streams or dialogue. Native `Actor::read` forces `0x400 + NPC ID` for all these IDs below256.
`Actor::get_usecode` uses shape fallback only when its stored function is -1;
`Usecode_internal::call_function` returns false for a missing function. Source
digests are recorded in the census. This proves the entry bindings, not exhaustive
actor behavior through other callers or scheduled scripts.

| Candidates | Consequence for proposed M1 work |
| --- | --- |
| Iolo3 | Party addition/removal, runtime schedule replacement and run operations require preserving party ownership and replacement-map metadata. An authored Wait duty alone cannot dismiss these calls. |
| Hawk40 | Direct movement, multiple replacement/run operations and schedule-type changes require paired destination-map review across release/boarding/voyage states. Original schedule rows alone are insufficient. |
| Harnna67 | O1 removes this mixed-map candidate: crypt and town duties remain nativeMap0. Preserve original revert/run and tend_shop behavior; no Monitor intermap metadata/transport requirement. |
| Baiyanda143, Bwundiai144, Mwaerno145, Myauri146 | All four entry functions contain schedule-type and run operations; Bwundiai also replaces schedules. Proposed cave/snowfield partition must support their nonparty duty transport and active/inactive-map execution. |
| Ivor158 | Entry schedule-type changes make current state relevant to applicability of the mixed-map authored duties. Trace called helpers before deciding no runtime replacement exists. |
| Sabrina217 | Entry schedule-type mutation requires reviewing when the original Wait duty is active and how later controls supersede it. |
| Gobl18/118 | Native binding is476, absent from original usecode; the entry call fails without shape fallback. Retain ordinary schedules and review scripts invoked by other callers; do not invent a replacement entry body. |

This census establishes where review must occur, not receiver identity, branch
reachability, transitive closure or native execution. No quest flags were forced and
no automatic NPC transport policy is accepted by this table.


## Direct runtime replacement operands

Original push/array operands and native `UC_ARRC` pop order identify four direct
replacement sites in the mixed-actor entries. `set_new_schedules` consumes the
receiver, time(s), activity/activities and paired XY array; four-argument original
calls imply Z0. Times below retain native three-hour slot units. These are
technical replacement dependencies, not a redistributed original schedule table.

| Site | Receiver and replacement | Required map handling |
| --- | --- | --- |
|403:341|Iolo3; slot0, activity26, XY2428,1124|Carry the replacement destination map separately from party membership. The immediately preceding add_to_party does not make the stored replacement coordinates current-party coordinates. Preserve branch guards.|
|428:179|Hawk40; slot0, activity26, XY1283,2247|Pair the replacement map with the preceding428:163 move to the same XY/Z0 and subsequent428:180 run. Preserve the original prior quality15 branch and item removal.|
|428:297|Hawk40; slot0, activity26, XY1283,2247|Use the same destination-map binding as the other replacement; preserve the distinct branch and subsequent428:29E run. Do not collapse the branches or infer voyage completion.|
|490:160|Bwundiai144; slots1,3,6 with activities11,16,14 and paired XY932,872 /1073,840 /1063,845|Map metadata must contain three entries in exactly this pairing/order. Do not derive a single map from the actor's current location or assume these are unchanged schedule.dat rows.|

These assignments establish concrete WP5 replacement call requirements. They do
not certify whole-function reachability, transport eligibility, final destination
volumes or the transitive helper closure. Revert/run and temporary schedule types
remain separate controls. Native implementation must retain the legacy four-argument
contract for other callers and explicitly opt restoration replacements into map data.


The [replacement map proposal](../inventory/runtime-schedule-replacement-bindings-proposal.json)
now binds all six selected replacement duties with the same point resolver used by
transitions: Iolo and both Hawk calls propose Map0; Bwundiai's three replacements
propose Map1 through exact authored-floor evidence. This differs from Bwundiai's
original schedule-data duty on Map0. Preserve replacement-specific metadata and
reversion to original-row metadata; neither one fixed NPC map nor a static initial
schedule sidecar can represent both states. All proposals remain pending final cuts.
The entry audit reproduces each literal push/array block and receiver pairing;
control-flow/branch eligibility is expressly outside that operand proof.


## Proposed load and runtime interfaces

The [opt-in interface proposal](../inventory/actor-schedule-map-interface-proposal.json)
specifies restoration-owned `sirnpc.map` and `sirsch.map` patch manifests. The first
binds validated original NPC IDs to initial maps before Actor::read chooses npcmap,
reads inventory or places actors; it is not reapplied to saved actor locations.
The second binds validated original schedule row indices/NPC associations to maps,
including original reversion. Both carry partition/source identity and preserve
unused status; created actors remain creation events rather than duplicated records.

For runtime replacement, propose an optional sixth destination-map argument after
the existing fifth3D-position flag. Update duty vectors and maps atomically and reject
bad cardinality/type/map without partial mutation. Existing four/five-argument calls
and intrinsic IDs remain native outside restoration opt-in. Compiler source emits
the actual argument count as one byte, so this is representable without a new opcode.
For modify_schedule, propose an opt-in explicit fourth location element `[x,y,z,map]`;
native XYZ meaning and original time selection remain unchanged. This does not alter
the unsupported four-element path_run_usecode contract.

Run consumes the selected duty's metadata; revert restores source duties and maps
together. Type-only schedule changes do not fabricate maps. Pending/old/restored
destination comparisons include map as well as native fields. Propose versioned
`sirsched.dat` state in existing save archives for live duty maps and pending/restored
map metadata; the partition stamp alone cannot preserve these. New-game initialization
and saved-world restoration are separate lifecycle paths and must be tested as such.

A target map field does not supply transport. Cross-map nonparty travel remains
subject to the approved continuous-cut contract, including callbacks, eligibility,
inactive-map execution and visible behavior. These are interface requirements only;
no manifest consumer, schedule engine change or new save member is implemented.
