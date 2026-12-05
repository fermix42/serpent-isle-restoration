# M1 engine contracts and correction constraints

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
usecode schedule. Candidate examples include Harnna's memorial prayer versus
Monitor duties and mixed village/cave Gwani routines; whether each crosses maps
depends on the exact proposed cuts. No engine issue is justified merely by the
aggregate581 schedule count.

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
