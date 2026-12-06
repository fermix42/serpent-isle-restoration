# Revised owner-directed partition implementation specification

Status: proposed M1 design, no converter, production engine change or usecode
migration implemented. [Owner review](M1_OWNER_REVIEW.md) is the controlling
decision package. Historical inventories remain evidence; `owner-directed-*`
inventories supersede their numeric ownership for this proposal.

## Inputs and exact selectors

Require the immutable original SI input set and the exact owner-export digest in
`owner-directed-partition-design.json`. Validate all original asset fingerprints
before producing any candidate. Source assets, installs, saves and normal configs
are read-only inputs. Output goes to a fresh candidate directory; refuse original
game/install/player directories, an existing output or a mismatched source set.

`build_owner_partition_design.py` is an analysis compiler, not a map converter.
It emits curated design matrices plus private canonical selectors and byte-per-tile
analysis masks. Its current original-data prerequisites are the retained
inventory-v2, barge-aware world-record fixture, approved Monitor contact fixture,
original static assets and the supplied planner JSON. No original resource bytes
are emitted as candidate game resources. Reproduce into a fresh local directory.

The proposed rules, in order:

1. The original export remains unchanged. Apply the explicit owner clarification:
   unpainted means retainMap0 except subsequent explicit owner corrections: upper-left void/island and amber migrateMap1; three extreme corner shore fragments become ocean without Map1 preservation copies.
2. Interpret migration paint as focus. Select whole original modeled components
   touched by that focus; their seeds reproduce exact floor spans. Select neither
   an entire named review envelope nor a floor's bounding rectangle.
3. Protect complete O1 native context and Fawn city. Read original chunk-instance
   natural flats; protect four-neighbor natural allocations reaching owner-retained
   geography, with a two-tile coastal apron and whole-object footprint checks.
   This is a conservative retention guard, not collision or reconstructed coast.
4. Positive authored-world exceptions keep the selected Sunrise/Balance allocation,
   complete Dream building and both complete duplicate opening shores together.
   These exceptions and their exact source extents are explicit owner proposals;
   natural scenery inside an artificial scene does not make it mainland.
5. Add the five missed Dream floor fragments and complete the seven brush-crossing
   components. Report exact floor/whole-root extensions for owner approval.
6. A whole root follows its unambiguous component context. Protect roots whose
   full native footprint touches authentic retained surface; no partial object
   clipping. Handle nonsolid high props as part of their same complete allocation,
   rather than automatically retaining everything above lift4.
7. For unbound storage-context roots, apply the source-supported complete selected
   allocation and exact scene owners. Pure original ocean wave/surf instances do
   not migrate merely because they were painted; retain them unless they belong
   to a selected stored-roof interior or explicit complete authored scene.
8. Resolve every barge assembly and its world attachments as one owner. Contained
   descendants inherit their root. The original global NPC resource and nested
   actor inventories are preserved once; actor maps are assigned before native
   placement/inventory loading. No duplicate NPC registry or per-map NPC.DAT.

Any newly demonstrated mixed whole-root context or protected-footprint intersection
is a hard design error. Do not invent projections, clip the root or override the
owner's mainland direction to force totals. The present proposal has zero such
conflicts. Preserve this zero condition through converter readback.

The private `canonical-root-selectors.json`, `contained-selectors.json`, exact
preservation mask, surface guard and extension selectors are reproducible source
findings. Public fingerprints bind their identities and counts. Each world root
retains original source member/offset identity and encoded subtree order. Actor
inventory identity remains `(original NPC ID, native inventory tree)` in the
single unchanged NPC resource; runtime-created objects follow native identity
allocation and are not fabricated initial roots.

## Explicit owner correction selectors

Use `tools/owner_geographic_corrections.py` with original instance terrain and canonical roots. Upper-left native frame X48–255/Y0–95 supplies exactly16,640 nonwater original flat cells; select whole source roots by complete allocation and preserve its black/ethereal context. The frame is not a blind rectangle cut. Amber X1984–2175/Y2432–2559 moves all323 whole roots, including its ring, toMap1. Source purpose/access remains unverified.

Three extreme corner source frames identify only original natural flats and whole surf footprints, not every cell in their boxes. The exact1,920-cell cleanup mask and21 surf-root identities bind future WP7 removal/ocean replacement. No Map1 copy is made. Keep the original Map0 fidelity stage until WP7; do not implement cleanup or ocean fill during design. Native saved state and original resources are never rewritten here. Fawn and approved Monitor retain absolute protection.

## Full visible surroundings preservation

`owner-directed-visible-surroundings.json` binds the source-backed rule for all404 connected original Map1 content-core allocations. Reproduce private `map1-core-preservation-mask.bin`, `map1-visible-required-mask.bin`, `map1-visible-background-mask.bin`, `map1-visible-conflict-mask.bin`, the final preservation union, background-scenery list and retained-context root contacts. Original core membership and canonical owners are unchanged. The separate background mask must never feed geographic ownership, transition/NPC/schedule routing or future Map0 ocean cleanup.

The current review envelope is the exact toroidal64-tile Chebyshev dilation of every core cell, excluding the owner-discarded corner shore cells. Native `Game_window::get_win_tile_rect` uses logical game pixels/c_tilesize; `gamerend.cc` expands chunk drawing for scrolling and projects lift by c_tilesize/2. A640x480 logical view spans80x60 tiles; the envelope adds24 tiles beyond its40-tile half-width. This is a bounded design/test profile, not an engine guarantee or new resolution limit. Before candidate fidelity validation, cover the actual supported logical viewport, scrolling, camera centers, shape art overhang and roofs. Enlarge the preservation context if needed; never claim runtime equivalence solely from dilation.

Preserve all original non-RLE background instances in that envelope (water, void, snow, scene terrain and shoreline), not just the floor mask. Independent native surf/wave copies use whole original footprints and exact original shape/frame values; Map0 canonical sources remain untouched. Other retained foreground/roof contacts are explicit unresolved visibility/collision requirements. They do not authorize moving Fawn or Monitor, making interactive duplicates, adding engine projections or silently leaving visible gaps. The union includes required source terrain in those contacts, but a converted candidate must prove the full rendered view and reachable context before acceptance. The174,537-cell potential conflict mask includes1,920 explicit corner exclusions; do not interpret all contacts as visible defects. Preserve native occlusion and collision; background copying is not permission to create new playable access to an unrelated area.

The opening stages must show original ocean on every supported view throughout arrival, animation, party placement and scripted transition. Roofed/roofless context must match each applicable original scene. Moon's Eye and other scripted camera targets require the same coverage at their owning map without Avatar movement. Those are targeted candidate checks, not a request for exhaustive campaign replay.

## Terrain and record serialization

Original terrain templates are shared by world instances and maps. Never edit an
original shared template in place. The design dry run evaluates complete original
512-byte chunks and derived variants only in memory, publishes their fingerprint
and proves capacity. It does not write `u7map`, `u7chunks` or object archives.

For a future approved converter:

- Map0 keeps all original non-RLE flats during the fidelity candidate. Original
  RLE instances owned byMap0 keep their exact shape/frame references; those owned
  byMap1 are replaced with the existing native ethereal-void flat, shape48/frame0.
  This temporary vacated storage is not claimed as restored ocean.
- Map1 keeps original non-RLE shape/frame instance values under the complete
  visible-surroundings preservation union, plus canonical Map1 RLE instances and
  the explicitly enumerated independent native surf/wave scenery copies. Derive
  separate IDs such as `(background, source root ID, Map1)` for these475 scenery
  instances; never count them as migrated canonical roots or shared mutable
  projections. No NPC/egg/door/container/quest object or roof duplication is
  implied. Outside the verified visible envelope native void is permitted; its
  edge must not become visible during supported gameplay/camera views.
- Include full selected component floors, complete native root/roof footprints,
  both complete opening contexts and reviewed Map1 authored points except the explicit corner terrain exclusions in
  that union. The terrain under a coordinate is preserved even when the recovered
  architectural model supplies no chamber. Preserve authored invalid/void points
  as authored; this is not permission to repair them.
- Reuse original template indices for byte-identical chunks. Append unique
  variants in native superchunk0..143, chunk0..255, Map0 thenMap1 first-use order;
  deduplicate by complete bytes, not hash alone. Patch only owned map-instance
  references. Reject an unsigned16 template-index overflow.
- Preserve original IFIX/IREG object fields, flags, quantities, quality, frame,
  lifetimes, container order, embedded data and special records. Repack by the
  owning map/chunk without changing original coordinates or splitting subtrees.
  Record a reversible provenance map from original IDs to serialized records.
- Treat IFIX-time dungeon setup, mountain chunk expansion and later IREG behavior
  according to the owning map's native metadata. Do not turn generated context
  into independent mutable copies of original objects.

The future recovery candidate mask combines selected storage/complete context,
then excludes retained floor geometry, all Map0 root footprints, the native
surface guard, Fawn city and O1, except the explicitly directed three corner cleanup masks. Amber is migrated, not protected retention. It defines later WP7 investigation scope.
Actual fill/coastline reconstruction is separately reviewed; the original data
does not establish every intended coastline inside vacated storage. Do not render
speculative water as established geography in M1 visuals.

## Teleports, scripts and geographic semantics

Consume all322 rows in `owner-directed-transitions.json`. There are88 native
Type11 coordinate crossings,62 native Type7 Map0 links and162 native Type7 Map1
links; eight marker queries stay same-map and two original no-ops remain no-ops.
Keep original frame, criteria, activation distance, probability, once/hatched/reset,
night and direction semantics. Encode Type11 destination map and coordinates in
the native format. Retain source-object identity. Do not add `siregg.map`, a global
quality emulation layer or a second teleport architecture.

The bounded consumer review still applies: selected frames0/5 exclude the reviewed
frame6/7 branches, no selected native hatch fixup changes mechanism, direct shape275
quality writes were not demonstrated, and all ten original6B6 callers remain more
than30 tiles from the revised88 candidates. Preserve the diagnostics and dynamic
uncertainty limits. Accepted22 native representative assertions are historical
evidence for these mechanisms, not88 new converted-link passes.

All263 original movement sites retain their existing semantic correction rules:
158 literal destination bindings (47Map1/111Map0),105 computed/runtime/caller
contracts,468 authored computed points, and81 NPC-placement helper destinations
are rebound. The 263 rows are a complete qualification worklist, **not a claim
that263 different functions or8782 intrinsic sites need edits**. During WP5, use
map-explicit authored moves and destination-owner map capture; elide a rewrite
only when the original same-map behavior is proven equivalent. Count actual
modified sites/functions from the future compiled diff, rather than fabricating
that count during design.

Live position captures keep the legacyXYZ value and a separate matching map across
offset arithmetic, helpers, delays and save/return arms. Do not append map fields
to APIs that do not accept them. Preserve actor/party distinctions, guards, random
draws, item inventory searches, comparisons, query ordering and callback completion.
Original same-map path callbacks stay native. A changed destination map requires
the authored transfer before a normal local path; no walking seam is introduced.

Use `owner-directed-spatial-dependencies.json` for all8782 original site identities
and the17 existing mechanism contracts; the revised backend eliminates artificial
cut/projection obligations. Geographic classifier993/994 retains original ordered
predicates, strict edges and return values for the owning original allocation.
Use explicit map-qualified region ownership so vacated Map0 storage cannot
impersonate a migrated region. The nine source-reference probes are rebound;
94 direct classifier caller origins remain covered by the existing source ledger.
Unknown original fallbacks remain original; never replace allMap1 with one region
code. Equivalent native helper families retain their previously reviewed argument,
default and indexing behavior, including dormant branches.

## Opening and access

Both complete duplicate shores areMap1, genuine shore/MonitorMap0. Preserve original
initial party records and guarded32B arrival, one-time6CB setup and759 event order.
Qualify32B:041 asMap1,759:0DC companion waiting destinations and759:2B7 Iolo return
asMap0, and759:2F1's original X+176 Avatar return asMap0. Preserve storm sound,
effects, companion removal, inventory exchanges, flags and original delays. Do
not replace the original progression with a fabricated final teleport or new
ship movement. The scene's original southern stair and items follow the scene.

Map0 has no campaign portal to vacated staging. Keep original one-time scene
mechanisms and directed access rather than adding public entrances. Map1 outside
selected preserved environments is native void; do not build a coherent navigable
ocean or allow player-controlled sailing there. Original scripted travel is still
preserved; all five original barge assemblies stayMap0 under this partition.

## Actors, schedules, views and engine prerequisites

The initial assignment table covers356 identities, including89 unused records;
107 are proposedMap1. Native `Actor::read` forces map0 for a new game before
placement and inventory loading. Retain the narrow validated opt-in initial-map
contract, applied at that point. On save load, retain saved maps, not initial ones.

The existing NPC map byte is a bounded alternative: it would still need an opt-in
change to the forced-new-game-zero rule and a recursive original NPC-resource
rewrite in the converter. The proposed validated map table reuses the partition
metadata parser and preserves the original NPC resource/inventories unchanged.
Use a generally useful mod opt-in interface rather than hard-coded restoration
actor rules; no second actor serialization or duplicate source distribution.

All581 original duty rows are bound,77 toMap1. The global original schedule resource
stays unchanged once; attach destination maps by source digest/NPC/original row.
Runtime set/modify/revert/run must update maps atomically with native duty state,
using the existing detailed schedule ABI proposal. Persist live, old/restored and
pending target maps. Equality/busy shortcuts compare map plusXYZ. The four nonunused
mixed domains are Iolo3, Hawk40, Ded_Automaton185 and Sabrina217; preserve their
original Wait, party, dead/dormant and story-control guards. Unused mixed records
remain unused. Domain differences do not authorize autonomous cross-map walking.

For actual authored cross-map duty placement, preserve native offscreen-transfer
and story-entry behavior with explicit target maps; Iolo's opening and Hawk's
release/voyage remain ordinary scripted transfers/replacements. Do not implement
a global nonparty portal walker. Required candidate tests cover sameXYZ/different
map, inactive actors, exact activity selection, replacement/reversion and saved
pending transitions. The Bwundiai replacement duties now bindMap0, eliminating
their earlier artificial cave/snowfield map discrepancy.

Retain partition save preflight before any destructive extraction for all native
FLEX/ZIP forms; use the existing detailed bounded compatibility contract. A new
restoration candidate starts fresh. Original/SI Fixes saves are rejected safely;
there is no automatic importer or identity wildcard. Native global NPC inventory
and actor-map save behavior remain one canonical state per actor.

Fix native chunk metadata/fixups to use the map being loaded, not whichever map
is currently viewed. The13 fixup groups are rebound in the partition summary;
Skullcrusher storage, Thoxa's duplicate-stage dock and Silver Seed setup now have
explicit owners. Register native map patches on the explicit owning map from the fixup matrix,
never whichever map happens to be active after initial Avatar placement or a
remote camera change. Reuse native patch collection/filter/order semantics; mod
map assignments must not duplicate a patch on both maps. Original Silver Seed
hatch/reset behavior and placed markers
remain native. No global metadata policy is inferred solely from a height threshold.

Retain a narrow generally useful camera-target-map enhancement: select/render the
target's owning map for remote scripted views and restore the Avatar view afterward,
without moving the Avatar, copying actors or introducing simultaneous portal views.
`Game_window::set_map` already selects a native map without moving an actor;
`set_camera_actor` currently scrolls without choosing the target map. Reuse native
map selection/loading/rendering/cache paths and preserve interruption/return and
cached activation semantics. This is not authorization to resume paused execution-
context experiments. Moon's Eye207/9B6 provides concrete cross-map view destinations.

Object-origin world queries should use native receiver-map behavior. Coordinate-
array or unloaded-map access only gets a new generic query primitive when a
specific reviewed operation cannot be preserved through ordinary usecode and
existing object-origin APIs. Preserve container searches, filters, order and actual
loading semantics; an empty unsupported query is not absence evidence. Native
saved_map already exists; prefer it and ordinary captured-owner maps over another
saved-position subsystem. No pursuit/combat/shared mutable projection engine exists
in the revised implementation scope.

## Bounded Claw boundary alternative

The whole-allocation proposal is not the only native-compatible partition. The
previous exact snowy-turret retention volume X752–767/Y864–879 has existing
coordinate boundaries T-061 and T-067. Retaining that context on Map0 while the
selected cave rooms migrate uses native Type11 on those two links, not a walking
seam or cross-map interaction system. Their original frame5/selector255 class is
already represented in the bounded compatibility evidence. This alternative has
no demonstrated additional engine requirement. Owner judgment determines whether
the small snowy site is authentic geography worth retaining; the current proposed
complete-allocation owners remain unchanged until that judgment. Regenerate the
whole-root/context and dependent point tables if the alternative is selected.

## WP4/WP5 sequence and acceptance

1. Owner reviews R1–R5 and records an accepted/amended partition. Freeze exact input,
   rule, selector, engine ABI and usecode compatibility digests. Rebuild affected
   design outputs if any choice changes; do not merely relabel current hashes.
2. Implement the offline converter from this deterministic specification (WP4).
   Generate only into fresh mod-owned staged directories. Read back every record,
   chunk instance and opaque preserved resource; compare two independent runs.
3. Implement only retained engine prerequisites in the normal DWD executable/build,
   isolated from protected audio/combat/Wait experiments. Verify generic no-opt-in
   behavior. Keep existing source/history, one global actor registry and native maps.
4. Apply WP5 ordinary usecode/data corrections from the rebound matrices: opening,
   authored/table movement, capture/return, classifiers, NPC duty/replacement and
   source-relative creation/query/view domains. Preserve original code/resources
   locally and publish original transformation tooling and technical deltas only.
5. Run structural readback, then representative separated-candidate native tests:
   both directions of the88 transitions by equivalent mechanism plus exceptions;
   marker/no-op behavior; natural opening; Fawn city/north pod boundaries; complete
   Dream/crypt/Claw geometry; roofs/lighting/collision; actor map before placement;
   schedules/replacements; Moon's Eye view/return; native fixups/Silver Seed;
   save rejection before extraction and persistence after valid saves.
6. Verify original resources, normal configs/saves and accepted features remain
   protected. Report PASS/FAIL/NOT TESTED from actual engine state, never dispatch
   alone or forced quest flags. Native originals are references, not converted
   fidelity passes. Original campaign/Silver Seed practical acceptance is WP6.
   Ocean/coast restoration is WP7; player sailingMap0 is WP8.

No step here starts until its applicable owner gate. Current design validation
does not certify candidate collision, natural opening, complete campaign behavior,
save migration or M1 acceptance. New material geometry consequences return to the
owner with bounded evidence; routine implementation details do not require repeated
approval once their work package is expressly authorized.

Four existing authored references at three corner coordinates (0,0;8,8;3066,3066) do not authorize copying corner land toMap1. Preserve their original computed/caller/schedule semantics and native Map1 void; the exact exclusions are recorded in `corner_authored_point_terrain_exemptions`. Candidate runtime behavior remains NOT TESTED.
