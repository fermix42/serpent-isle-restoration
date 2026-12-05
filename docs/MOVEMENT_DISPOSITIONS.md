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
