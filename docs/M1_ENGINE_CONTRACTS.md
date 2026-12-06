> **M1 accepted; WP4/WP5 implementation authorized — December 6.** R1/R2/R4
> approved; O1 and R3 Option A remain binding. Implement demonstrated prerequisites,
> deterministic two-map generation, initial Map00 ocean and map-aware integration.
> Stop at isolated integrated-candidate handoff before full WP6 campaign qualification,
> WP7/WP8 or release. Earlier pending/unauthorized statements below are historical.
> Authority: [owner approval](../inventory/approved-m1-implementation.json).

> **R3 Option A approved — December 6:** complete turret, snowy setting and
> associated dungeon belong on Map01; restore native ocean on Map00 in WP4.
> Existing selectors and88 native Type11 links unchanged; T-061/T-067 stay Type7
> on Map01. R1/R2/R4 remain pending. M1 not accepted; implementation not authorized.

> **December 6 simplified architecture:** [Current owner review](M1_OWNER_REVIEW.md)
> and [implementation specification](OWNER_DIRECTED_IMPLEMENTATION_SPEC.md) control.
> Map01 keeps complete original terrain; initial Map00 ocean is WP4. Earlier
> cropped masks, 64-tile envelopes, orange-contact worklists, corner terrain
> exclusions and deferred initial ocean requirements below are historical.
> Canonical ownership evidence remains applicable. No implementation authorization.

# M1 engine contracts and correction constraints

**Current owner-directed supersession:** [M1 owner review](M1_OWNER_REVIEW.md) and
[implementation specification](OWNER_DIRECTED_IMPLEMENTATION_SPEC.md) control the
revised scope. Numerical counts and cut/projection examples below are historical
where superseded. No continuous-cut or shared mutable projection backend is
required by the revised proposal. No implementation or M1 acceptance is implied.

**O1 supersession:** The complete Monitor allocation and Harnna duty remain nativeMap0. Monitor cuts, callback/proximity adapters and six memorial projections are eliminated. Other numericalMap1 hypotheses require geographic evidence and remaining owner approval before they can create engine requirements. EarlierB-specific figures/examples below are historical; current matrices and M1_DECISION_PACKAGE.md govern.


Research checkpoint, not M1 approval or an implementation. Source references use
DWD Exult commit `dcf7e4f9f1ffd7a6b02cfbf27235de155ddb3b62`. These findings
constrain the forthcoming ownership and dependency matrices; they do not assign
maps from the old review envelopes.

## Native transitions

`objs/egg.cc`, `Teleport_egg`, already supports coordinate intermap eggs (type11).
Its data1 low byte selects the destination map, whereas an ordinary type7 egg
uses that byte as marker quality. Preserve source criteria, distance, probability,
flags, XYZ and directionality. Never convert a marker egg by changing type alone.

`gamewin.cc`, `Game_window::teleport_party`, moves the Avatar and eligible party
members to the destination map, finding nearby spots for companions. Dead, waiting
or unable-to-act companions can remain behind; this is existing behavior, not a
license to move every NPC or declare party fidelity tested.

The post-arrival `Map_chunk::try_all_eggs` scan skips type7 but not type11. Its
recursion guard stops nested scans, not the first additional hatch. Thus an
intermap receiving egg at the landing could cause a second transfer. The
[read-only audit](../tools/audit_arrival_eggs.py) reconciles all322 original source
records against312 coordinate destinations: **zero** coordinate arrivals lie in
an original teleport's activation square at the same lift. All original criteria
are party_near or avatar_near, for which `is_active` requires exact lift and square
membership. This result is independent of proposed ownership and removes this
specific concern for coordinate conversions. It does not certify newly added
continuous-entrance portals or dynamically created/repositioned eggs.

The ten marker rows remain separate: eight have initial matches and two lack a
matching initial local marker. Preserve the latter original no-op behavior unless
later original script state establishes a destination. For working marker paths,
resolve quality/frame/range on the owning map at activation time; do not freeze
a movable marker to its initially observed coordinate. A map-aware usecode wrapper
can retain marker selection and call existing map-qualified movement. Its search
requirements must be reconciled with the query limitation below before choosing
an engine extension.

## Identity, initialization and schedules

`readnpcs.cc` keeps one global NPC registry. Map separation must relocate those
actors, never manufacture duplicate copies from a duplicated initial map.
`actorio.cc` reads an actor's map byte but forces it to0 for a new game. Saves
already write the current actor map. Trusting the original new-game reserved byte
globally would change vanilla behavior and is not the proposed correction.

`Game_window::setup_game` initializes actors before the ordinary first-usecode
bootstrap. Actors restore schedules during loading. A later usecode relocation
cannot establish that initial placement and schedule restoration happened on the
correct map. A mod-opt-in initial-map manifest, applied before placement and
schedule restoration, is the engine candidate to evaluate against final ownership.

`Schedule_change` contains time, type, days and XYZ, with no map. Both original
four-byte and Exult eight-byte formats lack a destination-map field. Native
`Actor::set_schedule_and_loc` and offscreen schedule teleportation use the actor's
current map. Do not reinterpret a byte already used by the existing format.
Same-map schedules need no format change; cross-map schedules need explicit map
metadata and persistent pending destinations, or a demonstrated equivalent
usecode schedule. Candidate examples include Harnna's authored06:00 crypt-coordinate
entry versus Monitor duties and mixed village/cave Gwani routines; whether each crosses maps
depends on the exact proposed cuts. No engine issue is justified merely by the
aggregate581 schedule count.

The [encoding reconciliation](../validation/schedule-encoding-20261205.json)
independently reproduces all581 rows for255 NPC lists with zero mismatches,
including523 rows for active and58 for unused actors. Harnna's activity7 is
`tend_shop`, not prayer; the earlier description inferred intent incorrectly.
Her authored647,2563,0 entry lies in C-27F-9A4. Preserve this surprising original
value; audit schedule overrides/reversion separately rather than repairing it.
The other three entries and her initial position are in surface Monitor. A
proposal moving the crypt to Map1 therefore needs a cross-map schedule disposition,
subject to original runtime schedule/control conditions; counts alone do not
prove she actually visits every authored entry in every quest state.

## Spatial values and searches

`get_object_position` returns exactly XYZ; `get_map_num` separately returns an
object's map. `move_object` accepts an explicit fourth map element. Preserve that
existing capability instead of adding a redundant movement intrinsic.

Do **not** globally append a map to every XYZ array. In
`Usecode_internal::find_nearby`, a four-element array means the result of
click_on_item, while three/five-element query arrays carry coordinates and
optional quality/frame. Movement values and search values have different
contracts. Capture dynamic return positions as an explicit position/map pair and
adapt only the affected call sites.

`objs/find_nearby.h` chooses `gwin->get_map()` even when invoked through an object
on another map. `find_nearby_eggs` and `find_nearest` inherit that assumption.
Coordinate `find_object` queries also use the current map. Global NPC references
and container/party references are identities, not coordinate searches; retain
them. Off-map query corrections must load required target chunks without moving
the Avatar, switching the active view, or triggering unrelated cached-in events.
An explicit map query contract or receiver-map correction needs compatibility
analysis; it must not silently change legacy array shapes.

## Geometry and lifts

The architectural ledger is an XY candidate model, not a3D collision partition.
`Map_chunk::setup_dungeon_levels` uses mountain-top metadata; SI translucent
frame0 coverage can span an entire16x16 chunk. `add_dungeon_levels` assigns SI
dungeon lift5 irrespective of the actual roof object's lift. Therefore neither
model membership nor a roof anchor yields a migration lift boundary by itself.

Classify ordinary buildings, surface roofs and displaced allocations separately.
Specify movable object ownership at the root record, preserving contained items
and scripts. Include structural closure deliberately: an object's anchor below a
cut can have a footprint or height crossing it. Never truncate an object record
at a lift plane. Retained surface superstructure and vacated cave foundations
need collision/occlusion assertions; replacing cavities with navigable water is
outside M1/WP4 and remains gated by ocean restoration.

## Status

The arrival audit closes one concrete conversion concern without adding an engine
issue. Initial-map, schedule and query limitations are source-confirmed, but their
minimum required scope still depends on final partition and dependency assignment.
Converted-world runtime, save/load and campaign checks remain NOT TESTED.

## Broader intrinsic discovery and additional contracts

The [source-driven intrinsic audit](../tools/audit_spatial_intrinsics.py) reads
original function headers and Exult's opcode-size/intrinsic-name tables. It parses
all1237 functions and reproduces all263 movement-site IDs exactly. The
[candidate index](../inventory/spatial-intrinsic-sites.json) also includes spatial
queries, creation/removal, identity, schedules, environment, delayed scripts,
pathing and stateful travel. Inclusion is not a finding that a call needs changes;
sound/visual effects and identity calls often stay unchanged. Direct coordinate
comparisons and external-function effects still need separate analysis.

Original sites3BB:071 and3BB:129 call `save_pos`;3BB:120 calls
`teleport_to_saved_pos`. Native `save_pos` stores XYZ **and** the active map, and
`ucinternal.cc` persists/restores both. The saved-position teleport already passes
that map to native party travel. Preserve this implementation when its source
item is on the active map. If an affected caller can capture a remote item,
`save_pos` currently takes the active map rather than the item's map; that is the
specific domain to check, not a reason to replace working native persistence.

The164 original path-and-callback calls comprise159 `si_path_run_usecode` and5
`path_run_usecode` calls. `Usecode_internal::path_run_usecode` accepts at least two
coordinates, but reads Z **only when array size is exactly3**. A four-element
movement-style XYZ/map array would therefore set Z to0 and still convey no map.
Keep local paths unchanged. For paths crossing a proposed cut, specify explicit
portal transit and callback/failure preservation: `teleport_party` clears actor
actions, so a new walking portal does not automatically preserve a queued path
callback. Confirm actual affected paths before filing an engine dependency.

The15 original `set_camera` sites also require target-domain classification.
`set_camera_actor` centers the view without explicitly changing the map;
non-actor camera targets similarly call `center_view` and cached activation byXYZ.
Do not silently switch the Avatar's map to make a scene appear on another map.
Keep a scene's participants/camera together where that preserves original staging,
or specify explicit view-map behavior if exact ownership demonstrates the need.

## World-owner map capture and proximity

`get_object_position` obtains the outermost owner's original tile coordinate.
`get_map_num` directly reads the receiver's chunk and can return-1 for a contained
item. Existing `get_container` is sufficient to follow ownership before reading
the map, so a restoration helper can capture matching XYZ/map without a new
engine intrinsic. Preserve invalid/unplaced-source behavior and-1 map semantics.

`Game_object::distance(const Game_object*)` compares tiles/footprints without a map
check. The usecode distance intrinsic delegates to it. Restoration proximity or
direction predicates must therefore establish the intended map domain explicitly;
objects with equal XYZ on different maps are not necessarily nearby. This does
not justify globally redefining the legacy numeric distance routine. Native
schedule/perception callers need their own map-domain review before any engine
correction is proposed.

## New continuous cuts differ from original stairs

`Teleport_egg::hatch_now` requires the triggering object to have the in_party flag,
including for native type11 intermap eggs. Existing authored teleport stairs have
that party-only limitation already. Adding a portal to a formerly continuous
cavern mouth introduces a new limit: a nonparty NPC cannot simply use that egg to
follow through. `teleport_party` also clears transferred actors' pending actions.
Do not describe a new walking cut as behaviorally identical to the original
continuous path merely because Avatar arrival works.

The final owner package must state the expected NPC crossing, path callback and
cross-boundary interaction behavior for new cuts. Requirements beyond native
map-boundary behavior could need additional engine work; enabling nonparty hatch
alone would not establish cross-map pursuit/pathfinding. No new engine issue or
implementation is justified until the required behavior and affected cuts are
specific. Existing stair tests remain valid and are not reopened by this finding.


The [actor/schedule map design](NPC_SCHEDULE_MAP_DESIGN.md) adds the full map-only
initial/schedule census, ten active mixed-domain candidates and source-confirmed
current-Wait, equality/busy and inactive-map execution requirements. It specifies
proposed metadata/persistence contracts without implementing them.

## Opt-in partition save preflight dependency

[Engine issue2](https://github.com/fermix42/dwd-exult/issues/2) records the demonstrated
pre-extraction compatibility limitation and the proposed
[archive-member contract](../inventory/restoration-save-partition-contract.json).
Native IDENTITY override and destructive restore ordering do not provide the required
hard partition guard. This issue is distinct from CLI teleport setup issue1; it does
not reopen publication issue10 or authorize implementation. Required validation
includes all existing archive modes, resume/new-game paths and rejection before any
working-state mutation.


## Proposed explicit map query interface

The [query interface proposal](../inventory/map-aware-query-interface-proposal.json)
adds explicit restoration-only map parameters outside existing coordinate arrays:
fifth argument for find_nearby, fourth for find_nearest, fifth for world branches
of find_object. Existing IDs and omitted-parameter behavior remain native. Do not
reinterpret click_on_item's four-element origin asXYZ/map, or replace its quality/
frame-bearing five-element form. Container/party inventory branches retain identity
semantics and are excluded from this world-query extension.

The nearby template currently binds gmap to Game_window::map, even when an object's
origin is on another map. An explicit backend map context is required; changing the
Avatar/view to perform a query would be a behavior change. Preserve exact filters,
wrapping, radius-zero XY matching, Object_reverse_sorter ordering, nearest squaredXYZ
and strict tie handling, plus the native70A workaround. An explicit query map does
not globally redefine legacy proximity or receiver-map rules in native schedules.

Target-chunk loading must preserve persistent deltas and normal owner-routed fixes,
without manufacturing Avatar proximity/cached hatches or advancing time. An empty
result from an unsupported unloaded-map operation is not evidence of absence.
Same/different-map, duplicateXYZ, nested-owner, unloaded/reloaded and ordinary-caller
checks belong to the future candidate validation. No query extension is implemented.
