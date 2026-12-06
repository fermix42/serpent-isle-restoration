# Scripted movement correction matrix

The [263-site matrix](../inventory/movement-dispositions.json) now assigns a
specific correction rule to every original movement site, including all105
computed destinations. This completes provenance/correction-domain classification;
it does **not** approve geographic cuts, complete every caller/map binding, or
certify converted-world behavior.

|Computed destination domain|Sites|Map treatment|
|---|---:|---|
|Live captured position|55|Carry the destination source's actual world map with XYZ.|
|Authored coordinates/formulas|37|Qualify each authored region/branch; do not use moving actor's current map.|
|Authored NPC/scene placement table|4|Qualify84E's selected authored entry separately from its legacy XYZ return.|
|Destination base plus live offsets|2|Use the destination base's map, not the offset source's map.|
|Caller-supplied spatial arguments|5|Pass explicit destination map through helper/callers and downstream behavior.|
|Packed saved return or authored fallback|1|Use persisted captured map in the saved arm; authored map in fallback arms.|
|Original barge route|1|Retain actual sea-route Map0 and defaultZ0; preserve selection and formation.|

The158 immediate-literal sites retain exact original XYZ and receive the authored
location rule. Rule definitions specify implementation location and future
validation in [machine-readable form](../inventory/movement-correction-rules.json).
Fifty-six sites now have a runtime destination-map rule requiring no geographic
lookup; two have proposed Map0 bindings for actual sea travel/Sunrise staging.
The remaining205 sites need their final authored-region or caller-map bindings.
Map0/Map1 choices remain subject to the aboveground criterion and final cuts.

## Evidence and conservative analysis

The [read-only origin analyzer](../tools/audit_computed_origins.py) traces stack and
local provenance through both control-flow arms. It conservatively retains array
mutation history and treats helper returns as opaque. Sixteen sites across ten
functions exceed its stack abstraction; these are analysis limitations, not game
defects. All have explicit manual source-review overrides. The
[31 overrides](../inventory/computed-origin-overrides.json) also resolve helper
semantics, destination anchors and infeasible/stale provenance. The remainder
combines direct position copies, reviewed relative arithmetic and authored
constant/formula domains. No original instruction streams/dialogue are published.

Important source distinctions:

- **8BF:4B5:** an earlier Avatar capture is fully overwritten with1023,1194,0 or
  1023,1186,0. Its map is authored, not captured.
- **9AC:0A3:** negative-X input captures an actor position but skips this move.
  The movement arm instead uses caller X/Y and Z0. Schedule handling needs the
  same branch distinction; do not carry the unused capture's map into that move.
- **6D9:18D:** quality4 uses the original item position. The quality3 fixed
  assignment cannot feed this arm in one invocation, despite a conservative join.
- **124:277:** formation offsets are restored around Avatar position captured
  at124:238 **after** the route movement. Pre-voyage actor captures are offsets,
  not the destination-map authority.
- **7DF:45A:** quality212 uses authored3000,714 plus actor/item offsets, retaining
  actor Z. Its map follows the authored gate target.
- **7DF:50A:** the quality212 actor loop ends with abort at461 and cannot reach
  this general party move. The earlier21-site review incorrectly implied a party
  move after that loop; its current entry is corrected transparently. Do not
  introduce an extra transfer during implementation.

## Capture maps without adding an engine intrinsic

`get_object_position` returns the outermost owner's original XYZ (including its
animation-coordinate behavior). `get_map_num` directly reads an object's chunk;
a contained child can return-1. Therefore the restoration capture helper should:

1. Preserve XYZ from the existing position getter.
2. Follow existing `get_container` references to the outermost owner.
3. Read that owner's map through existing `get_map_num`.
4. Keep XYZ/map together through arithmetic, callbacks and saved values.

Do not change legacy position getters/array shapes globally. Construct a fourth
map element only at a compatible movement call; queries and path calls have other
array contracts. For invalid/unplaced sources preserve original invalid-reference
behavior and the existing-1 map sentinel rather than inventing Map0 ownership.
Initialize a parallel captured-map value to-1 until the corresponding capture
actually runs, including original zero-array/default branches.

## Packed return state and caller helpers

8F6 captures AvatarXYZ at03F and packs X/Y bytes and Z into existing object-quality
slots resolved by9A0. 8F7 reconstructs that XYZ. 8FA selects either that saved
position or one of four authored fallback XY locations, then moves selected party
actors. This is distinct from the engine's already map-aware native saved-position
mechanism.

WP5 should persist a restoration-owned map/validity value alongside8F6's capture,
without repurposing original quality slots. Preserve8F7's legacy XYZ contract.
Carry the saved map only through8FA's saved-return arm; qualify its fallback
locations by authored ownership. Existing usecode persistent state is sufficient;
no new engine saved-position feature is justified by this finding. Candidate
save/load tests must cover capture/return on both maps and invalid saved state.

84E is an authored NPC/scene placement table, not a live-position query.85D,8F2,
9AC and9B6 accept spatial arguments: add a separate map parameter and update their
callers according to provenance. Preserve downstream schedules, creation,
camera/scene behavior and branch guards; changing only the indexed movement would
leave those helpers incomplete. Full caller/domain and schedule bindings remain
part of WP3 closure.

## Implementation boundary

These files and [the deterministic ledger builder](../tools/build_movement_dispositions.py)
produce research/design data only. No bytecode patch, game map, engine change,
NPC relocation, save migration, ocean restoration or sailing is implemented.
All branch/map ownership and runtime assertions in the rule library are future
WP5/WP6 requirements, not PASS claims from this source audit.


## Literal destination map bindings

The supplemental [literal binding matrix](../inventory/literal-movement-bindings-proposal.json)
covers all158 original literal sites using the same point resolver and current
policy inputs as the322-transition matrix.95 have proposed Map0 bindings and61
Map1 bindings; two remain unresolved. Preserve all original arrays: eight supply
only XY, for which native move_object uses effective Z0. The matrix records this
normalization separately rather than modifying the original destination fact.

Exact reviewed transition endpoint consensus supplies evidence for four8B8 moves.
It retains endpoint flags and conditional ownership metadata. Review envelopes are
never positive migration masks; a point inside an envelope with no stronger
allocation evidence stays unresolved. Proposed numeric assignments do not settle
branch feasibility, caller identity, final structural selectors or runtime arrival.

| Site | Original destination | Remaining review |
| --- | --- | --- |
|68C:048|2176,1664,0|Flag4-guarded temporary Avatar relocation preceding nearby-object work. Establish staging semantics/map rather than treating the U20 envelope as ownership.|
|725:1DB|2364,70,1|Northern detached allocation. Native atlas09 places the point in the stored stone dais/throne scene; determine its exact scene/layer ownership and relation to retained aboveground policy.|

The established205 authored/caller-binding count describes the earlier rule matrix,
not205 wholly unexamined destinations: this supplement provides156 provisional
literal assignments. Two literal and47 computed authored/caller domains still
lack a numeric binding in that layer. All proposed assignments remain subject to
final ownership and the full correction-domain requirements.


## Reviewed computed authored subdomains

The [reviewed domains](../inventory/computed-authored-destination-domains.json)
and [proposed bindings](../inventory/computed-authored-bindings-proposal.json)
cover29 points across five sites. Twelve currently bindMap0, twelveMap1 and five
remain unresolved. This is per-domain evidence, not five fully closed helpers.

| Site | Reviewed domain | Proposed result / limits |
| --- | --- | --- |
|7E0:2EA|19 marker-selector table assignments|Four Map0, ten Map1, five unresolved. Selector0 bypasses the move; other nonzero selectors use the authored fallback. Preserve marker selection/order and query map domain.|
|625:3D4|Three classifier-selected arrest destinations|Two proposedMap0 and north-pod target992,1568,0 proposedMap1 after whole-scene reconciliation. Preserve classifier conditions and prison/party handling; no map assignment from arresting actor.|
|8BF:4B5|Two fully overwritten authored arms|Both proposedMap1; the earlier Avatar capture supplies the branch test rather than the destination map.|
|8FA:164|Four fallback XY bases, effectiveZ0|All proposedMap0. The separate saved-return arm still uses a parallel persisted capture map.|
|7DF:45A|Formation base3000,714,1|Base proposedMap0; actor/item offset and retained-Z footprints still require closure. Preserve quality212 early abort.|

7E0 unresolved selector destinations are1431,959,1;227,840,1;2037,1384,1;
2344,311,1;1575,501,1. Do not substitute review-box ownership. The source
[verification report](../validation/authored-7e0-table-20261205.json) reproduces all
19 immediate XYZ assignments to local5, with source hash and exact assignment
offsets. It does not automatically verify other manually reviewed domains or
prove runtime branch feasibility. Remaining computed sites keep their existing
provenance/caller rules until their own full domains are bound.


## Authored NPC placement helper84E

The [81-entry placement table](../inventory/npc-placement-table.json) explicitly
records all immediate XYZ return branches for NPCs207–215, including each NPC's
other-scene fallback. Scene3 and10 share a branch. NPC215 has an explicit scene9
branch, so its scene8 uses the fallback rather than another NPC's scene8 rule.
Unsupported NPCs retain the original scalar0 return. The source extractor emits
technical table facts only, not original bytecode or dialogue.

The [placement bindings](../inventory/npc-placement-bindings-proposal.json) propose
80 Map0 returns and one Map1 return: NPC210 scene4 at2622,1202,0 inside detached
Monk Isle componentC-A34-4A4. Native atlas3A supplies corroborating stored-interior
context. Preserve this original coordinate; no gameplay-error/typo claim is made.

[Caller review](../inventory/npc-placement-consumer-domains.json) establishes:
400:7FE uses scene3;4CF:449 uses10;7AB:07F uses5. All their table destinations bind
Map0 under current proposals.7DE:0D0 draws get_random(8), whose native contract is
1..8, so scene4/NPC210 is in its original selection domain. Preserve one random
choice and use the same selected scene for position, map and subsequent work.

WP5 should preserve84E's legacy XYZ/scalar0 return contract and supply a parallel
restoration-owned map lookup keyed by the same normalized NPC identity/scene.
It must reproduce fallback and shared-scene selection exactly. Do not infer map
from the NPC's prior position, append a fourth value to every legacy helper return,
redraw the random scene, or turn unsupported-NPC0 into a valid placement. Apply the
selected map through downstream schedules, path/callbacks and scene work as their
specific contracts require. This table binds destination domains; it does not close
all actor initialization/schedule behavior or approve final structural ownership.


Exact native-atlas surface-anchor review now binds77E:130 at2067,1338,0 to proposed
Map0 beside Erstam's laboratory. This point review does not define a shore/building
polygon. The literal inventory now has156 provisional numeric bindings and two
remaining unresolved sites; historical checkpoint counts in the ledger are retained.


## Additional immediate authored computed domains

The reviewed computed inventory now contains13 domains and44 authored points:
20 proposedMap0,19Map1 and five unresolved. Eight newly reviewed sites add15
points, verified against the original immediate assignments by the expanded
[source verifier](../tools/verify_authored_travel_domains.py). The report retains
its original7E0 filename while explicitly identifying the additional coverage.

| Sites | Source domain | Proposed maps / remaining behavior |
| --- | --- | --- |
|732:015|Fixed local0:293,951,0|Map1; preserve party travel and effects.|
|8CD:01D|Event3 local0:2298,1375,1|Map1; later event2 live-position work is a different branch and cannot supply this earlier destination.|
|8CE:01F|Fixed local0:2584,1359,1|Map1; preserve NPC217 schedule/scene sequencing.|
|9B5:057/08A|Fixed locals2/3:2353,400,0 and2347,382,0|BothMap1; the same arrays install Wait schedules before NPC128/127 moves. Map metadata must cover both operations.|
|9B5:127/14A|Fixed locals6/7:2476,110,0 and2463,115,0|BothMap1; retain original guards, NPC262/263 identities and surrounding scene creation.|
|7DC:10A|Eight parallel authored X/Y staging slots, Z0|AllMap0. Preserve per-party index order, removal, per-slot script direction and delayed scene work.|

7DC's eight slots are enumerated, not replaced with their bounding rectangle or
one shared point. The source index starts1 and increments for each party actor.
Behavior beyond the authored eight-element domain is not certified or repaired;
retain native array/index semantics and establish the supported party-size
contract before calling the whole scene closed.

The13 explicit domains plus four84E consumers provide domain records for17 of the
47 computed authored/caller sites originally needing bindings. Thirty still lack
such expanded records; several covered domains intentionally retain offset,
saved-return, unresolved-point or downstream caller/schedule requirements. These
coverage counts are not17 fully closed travel paths.


## Further fixed-local and selector assignments

Ten more sites have expanded domains:109:14F,207:159,60A:09D,60C:20B,6D7:0FF,
6D9:153,6DC:309,6DB:1A9,887:11B and92A:171. The source verifier reproduces all36
additional immediate XYZ assignments. Repeated coordinates retain distinct source
assignment offsets; they are not deduplicated into a supposed shared branch.

109/207 move to proposedMap0.60A/60C/6D9/6DC move to proposedMap1.6D7's northern
point2598,26,0 remains unresolved.6DB's ten assignments and887's five all currently
bindMap1;92A has sevenMap1 and sevenMap0 assignments. Source assignment discovery
does not establish branch feasibility or repair unmatched selector/default state.

6D9:153 specifically uses the quality3 authored97,1604,0 arm; quality4's live-position
move is a separate site.6DC:309 has an immediate local0 overwrite directly before
movement, despite other live-position work elsewhere in that function.60C:20B
assigns a fixed point in its object loop; the query result's map/identity and other
mutations remain separate dependencies. Keep these distinctions in WP5 rather than
qualifying every move from the most recent position capture in the function.

Current totals:23 explicit computed domains,80 assignment/base records
(29Map0/45Map1/6unresolved). Together with four84E consumers,27 of the original47
computed authored/caller sites have expanded records. Twenty still need expansion.
This is coverage accounting, not27 closed travel paths; all earlier offset,
caller, selector, saved-return and final structural gates remain applicable.


## Remaining formation tables and corrected trial counter

Eight more computed sites have expanded domains:437:18A,6B3:309,7B3:19D,
7DF:02E,8CC:16B and the nine paired-offset slots at400:729,4CF:3BE,60C:1A0.
All36 added assignment/slot records reproduce from original immediate arrays.
6B3:309 has five classifier-selected assignments, including repeated/fallback
values, rather than a single destination.7DF:02E uses only the early shape259
branch assignment; the verifier explicitly excludes later dispatcher assignments.

Current computed totals are31 domains/116 records:49Map0,61Map1,6unresolved.
With four84E consumers,35 of47 authored/caller computed sites have expanded
records. Twelve still need expansion; covered domains retain all earlier gates.

The Fawn trial counter description is corrected transparently: local11 starts0,
increments2 each iteration, and is multiplied by2 in the Y expression. Thus
437:155 uses937,1777+4*k,6 for zero-based loop ordinal k. The earlier shorthand
1777+2*i did not distinguish the counter from the ordinal and must not be used
as a two-tile spacing recipe. Original scripts are unchanged; the source verifier
checks the initialization, multiplier and increment pattern.437:18A separately
uses the fixed932,1783,6 destination.

`party.h` allows8 follower slots; `Usecode_internal::get_party` prepends Avatar,
and both get_party_list/get_party_list2 use that helper. Thus a native returned
list can contain9 actors. The eight-entry7DC staging table is not automatically
safe for every supported party size.60C additionally appends Avatar to its returned
party array before indexing nine slots: duplicate entries and a possible tenth
index need explicit scene-domain review. Do not redraw, clamp, drop an actor or
invent an extra landing under the guise of map qualification.400/4CF helper-built
lists also need their own size/identity review. These source-confirmed limits are
separate from the correct enumeration of the authored slots.


## Dispatcher branch domains and bounded random placement

7DF:4A6 uses the quality207 guarded assignment02E9 only.7DF:50A's reviewed set
contains twelve authored assignments after the01B2 false reset. It excludes early
item relocation, the quality9/14/15 assignments that jump to a later return path,
and quality212 formation followed by early abort. These distinctions are based on
original control flow; verifying immediate arrays alone does not prove them.
Retain all existing frame/flag/NPC tests, false/no-move behavior, conditional207
alternate path and delayed work. Do not apply the earliest or last local0 capture
to every dispatcher move. The source verifier checks each selected original array.

6B3:240 uses two independent die_roll(-2,2) results around1460,1618,0. Native
die_roll swaps reversed bounds and includes both endpoints, giving the25-point
square enumerated in the policy. The verifier checks original bound arguments,
separate calls, locals, base coordinates, additions and resulting point set.
Preserve original random draws, actor selection, loop order and effects.

Current coverage:34 computed domains/154 records (76Map0,72Map1,6unresolved).
Including four84E consumers,38 of47 authored/caller computed sites have expanded
records. Nine still need expansion: four remaining linear formulas and five
caller-supplied movement sites. Assignment/domain coverage still does not certify
complete runtime travel paths or final structural ownership.


## Last linear staging formulas

| Site | Exact authored formula/domain | Range evidence |
| --- | --- | --- |
|1C7:BF9|2360,1866+2*k,0 for k0..7|Helper98D has11 unique NPC refs; helper988 filters28,26,168. Only nearby/moved survivors increment the counter. Preserve list order and proximity semantics.|
|437:155|937,1777+4*k,6 for conservative k0..8|Native party list has at most Avatar+8followers; prisoner removal can reduce it. Preserve original counter/party state; nine slots are an upper bound, not nine asserted participants.|
|7F0:057|2357+2*k,1506,0 for k0..7|Avatar is skipped; at most8followers remain. The same XY arrays supply schedules; effectiveZ0 is native behavior.|
|759:0DC|1520,1933,0|Counter4 resets0 before the selected actor moves. Increment follows movement;00EA jumps forward, and later scheduling starts a fresh invocation. No late jump enters the move stage after the reset.|

759 therefore does **not** accumulate an ever-growing destination line across
invocations. Preserve its actor-number<-255 filter, caller/selection behavior,
random choices and delayed execution. The verifier checks the reset, formula,
post-move increment, forward jump and absence of later branch targets into the
post-reset move stage. Bound/eligibility review remains distinct from operand
checks and from native arrival certification.

All four domains now have26 explicit conservative point records. Current computed
inventory:38 domains/180 records (101Map0,73Map1,6unresolved). With four84E consumers,
42of47 authored/caller computed sites have expanded domains. The remaining five
are caller-supplied sites85D:057,8F2:075/09F,9AC:0A3 and9B6:0B6. Their existing
correction rules remain valid; direct and scheduled caller map domains still need
full disposition. Structural and runtime gates on covered domains remain open.


## Caller-supplied domain follow-up

The [spatial helper review](SPATIAL_HELPER_DOMAINS.md) now supplies expanded direct
caller domains for85D,9B6 and9AC and bounded initial-entry evidence for8F2. All47
computed authored/caller movement sites have domain records; this is inventory
coverage, not dependency closure. Thirty-five9AC caller records retain explicit
value/diagnostic review, seven negative-X calls retain schedule/capture review,
and dynamic8F2 entry is not exhaustively disproved. Numeric computed proposals now
cover41sites/259records (169Map0,82Map1,8unresolved). Preserve original unsafe or
zero-coordinate staging semantics; no proposed number establishes native arrival.


## Direct helper argument-domain closure

All113 direct9AC caller argument domains now have records:80 locally proved
nonnegativeXY blocks,23 locally proved negative-X blocks,9 captured-base reviews
and1 finite random domain (200 points). The103 local push-block proofs reject
interior jump targets; all25 enclosing diagnostic-bearing calls retain their
whole-function diagnostics. Source argument proof does not clear quest/control,
schedule or full-path requirements. See [helper domains](SPATIAL_HELPER_DOMAINS.md).

The numeric computed proposals now contain41sites/468records
(172Map0,288Map1,8unresolved). Captured and negative-X domains remain dynamic
contracts rather than invented coordinates. All47 computed authored/caller sites
retain their existing domain/entry records; actor/schedule and final structural
closure are still separate. Historical checkpoint counts above are retained.

## Remaining anchor context and proposed point-map closure

Native roofed/roofless atlas context and original root/height evidence resolve the
last eight computed, two literal and two schedule point gaps. The reproducible
[bounded roof/root report](../validation/remaining-anchor-context-20261205.json)
covers12 points and10 associated gate/marker roots. Five exposed serpent-gate
arrivals have no stored mountain roof overhead and retain Map0. Their companion
eggs are original type9 markers, not teleporters. The gatehouse northern path and
Tolerance exposed courtyard also retain Map0.

The northern lava-ring shrine at2598,26,0 and detached starfield/throne dais at
2364,70,1 are proposed Map1 scene allocations. U38's historical forest-detour label
is travel context, not the shrine's physical terrain name. Exact scene volumes and
perimeters remain design work. The flag4 utility staging point retains Map0 and
its original guard/captured return; no standability or quest completion is inferred.
Shamino's Wait ocean placeholder retains Map0 metadata. Unused Kessler's cavern-void
duty is proposed Map1, beneath original mountain root u7ifix3f:000C9C at storedZ5;
this does not establish a walkable room or authorize reactivating the actor.

Current proposals:158 literal sites (96Map0/62Map1),468 computed domain records
(179Map0/289Map1),356 initial actors (218Map0/138Map1),581 schedule records
(489Map0/92Map1). None has an unresolved numeric point-map assignment. All approvals
remain pending. Historical totals above remain dated snapshots. Point-map closure
is not final 3D ownership, dynamic control-flow closure or native traversal proof.
All322 transition treatments remain unchanged; no runtime PASS was added.

## Current Fawn scene bindings

Five exact detached scene selectors now participate in the shared authored-point
resolver. North-pod reconciliation changes17D:12E plus one625 arrest target and four
9AC destination records toMap1. Current literal totals95Map0/63Map1; computed
468records174Map0/294Map1. Earlier totals above remain prior checkpoints. All
original operands/guards and destinationXYZ are unchanged; approvals remain pending.
