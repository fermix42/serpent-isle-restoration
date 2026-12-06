> **Implementation checkpoint:** the integrated native candidate is available for
> owner review. See [handoff](INTEGRATED_CANDIDATE_HANDOFF.md) for exact sources,
> local launch, validation and limits. Full WP6 campaigns, WP7/WP8 and release
> remain outside this completed implementation handoff.

> **M1 accepted; WP4/WP5 implementation authorized — December 6.** R1/R2/R4
> approved; O1 and R3 Option A remain binding. Implement demonstrated prerequisites,
> deterministic two-map generation, initial Map00 ocean and map-aware integration.
> Stop at isolated integrated-candidate handoff before full WP6 campaign qualification,
> WP7/WP8 or release. Earlier pending/unauthorized statements below are historical.
> Authority: [owner approval](../inventory/approved-m1-implementation.json).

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
   unpainted means retainMap0 except subsequent explicit owner corrections: upper-left void/island and amber migrateMap1; three extreme corner shore fragments become initial Map00 ocean without canonical surf copies; Map01 retains full original terrain.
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

Use `tools/owner_geographic_corrections.py` with original instance terrain and canonical roots. Upper-left native frame X48â€“255/Y0â€“95 supplies exactly16,640 nonwater original flat cells; select whole source roots by complete allocation and preserve its black/ethereal context. The frame is not a blind rectangle cut. Amber X1984â€“2175/Y2432â€“2559 moves all323 whole roots, including its ring, toMap1. Source purpose/access remains unverified.

Three extreme corner source frames identify only original natural flats and whole surf footprints, not every cell in their boxes. The exact1,920-cell cleanup mask and21 surf-root identities bind initial WP4 removal/ocean replacement. No canonical surf copies are made on Map01; its full original terrain remains. Include cleanup and initial ocean fill in the first authorized WP4 candidate; do not implement them during design. Native saved state and original resources are never rewritten here. Fawn and approved Monitor retain absolute protection.

## Complete original terrain on Map01

Map01 retains the complete 3072 by 3072 original native SI terrain, at original
coordinates, including original ocean, snow, void, both duplicate opening shores
and their complete surroundings. It has no cropped preservation edge. Native
Exult supplies scrolling, viewport, roofs, lighting, camera and map loading.
There is no 64-tile context requirement, viewport restriction or orange-tile
research worklist. The former masks and 4,250-template dry run are historical
analysis, not current generator requirements or candidate capacity certification.

Terrain retention does not copy a campaign. Preserve native terrain instance
shape/frame values throughout Map01, but partition canonical gameplay roots and
NPCs once. If a terrain template instantiates an RLE gameplay object, the converter
must suppress that nonowner instance through a derived template/record treatment;
never let copying u7map/u7chunks silently instantiate duplicate gameplay. Preserve
the underlying original terrain and log every such object-bearing cell treatment.
Shared source templates are immutable; derive map-instance variants, deduplicate
by full bytes and reject native template-index overflow. Recompute actual capacity
on the implemented converter rather than reusing a cropped-map dry run.

Original terrain may occur on both maps. Canonical doors, gates, switches, eggs,
containers/contents, quest objects, scripted objects, NPCs and mutable scenery may
not. Reproduce independent decorative scenery only with source identity,
shape/frame/XYZ, derived instance identity and an explicit noninteractive/context
classification. IFIX versus IREG is not itself a duplication rule. Static walls,
roofs, lights and collision-bearing props need targeted native comparisons where
context is actually missing; never duplicate them indiscriminately. The old 475
surf/wave copies are a useful source list, not an exhaustive new-map specification.

The complete-terrain instruction supersedes the earlier Map01 corner-flat
exclusions. Keep original terrain there as elsewhere on Map01; no special corner
scene copies or duplicate canonical surf roots are required. The 21 discarded
surf roots remain explicit Map00 cleanup removals. This resolves the distinction
between terrain everywhere and canonical objects only where assigned.

## Initial Map00 ocean replacement â€” WP4

The exact proposed stencil is the existing private row-major byte mask
`future-ocean-recovery-candidates.bin`: 3,000,606 selected cells, SHA-256
`14e6666aab735cd815810eb58eb1c6fcae1b76e53e2a2e4c56b2a12af012d7fd`.
Its name is historical; initial ocean replacement now belongs in the first WP4
candidate, before campaign qualification. It is not deferred wholesale to WP7.
The machine-readable contract is
[native-two-map-architecture.json](../inventory/native-two-map-architecture.json).

Reproduce the established recovery expression: union complete relocated core
and migration chunk cells; subtract retained modeled floors, complete retained
native root footprints, authentic surface guard, Fawn and approved Monitor;
then union the exact three corner-cleanup selectors. Paint and bounding boxes
are never final cuts. Map01's full terrain does not expand this Map00 stencil.

Remove migrated canonical structures, walls, roofs and associated scenery by
whole source identity. Remove obsolete surf/shore objects belonging to those
allocations; do not remove legitimate original coastal surf by brush position.
Both duplicate opening shores leave Map00; genuine opening shore stays. Include
the upper-left allocation, amber structure/ring and exact 1,920 corner cells with
21 surf-root removals. Preserve all other retained native gameplay identities.

Fill wholly offshore stencil cells with existing native ocean flats using a
fixed, source-fingerprinted ocean template/frame recipe chosen in WP4. A dry-run
manifest must list source references, changed cell spans and whole-root removals.
There is no native-void intermediate acceptance candidate. At protected land
contacts retain the genuine shore and identify localized coastline joins; use
existing native coast/water assets and test continuity/collision/water behavior.
If the proposed stencil conflicts with authentic geography or a whole retained
root, reject that output and record the localized correction; do not erase land
to force counts. This is an exact proposed stencil, not a claim that reconstructed
coastline art or collision has already been validated. No new landmasses or major
island redesign. Detailed coastline refinement and maritime qualification remain
WP7/WP8 after campaign and owner acceptance.

Serialize IFIX/IREG fields, flags, quality, quantity, lifetimes, embedded records
and container order unchanged except reviewed map/egg corrections. Preserve XYZ,
whole subtrees, barge assemblies/attachments and reversible original identity
provenance. One global NPC registry and unchanged opaque NPC inventories remain;
no per-map NPC.DAT. All generation uses immutable fingerprinted inputs and fresh
mod-owned outputs, with repeat generation and native readback required.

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

Map00 has no added campaign portal to the vacated staging allocations. Preserve
original one-time script guards and directed transitions. Map01 has the complete
original terrain, but its unused overworld receives no duplicate NPCs, quest
objects or campaign population. Inventory actual ingress/egress, original barriers,
dungeon boundaries and scripted transfers from the existing matrices. Verify
unintended access and return to staging in the candidate; do not invent walls,
invisible barriers or teleport restrictions merely because background exists.
Player-controlled sailing is prohibited on Map01. All five native barge assemblies
remain Map00; the opening ship is a stationary scene. Enforce future sailing map
eligibility in WP8 without changing original opening mechanics.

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

## R3 approved: complete snowy turret allocation on Map01

On December6 the owner selected Option A: complete turret, original snowy mountain
setting and associated dungeon on Map01, with native ocean restored in the vacated
Map00 allocation. Preserve original XYZ, scene objects, corpse-to-skeleton trap,
stair activation and gameplay relationships. Existing canonical/ocean selectors
already describe Option A; retain their fingerprints. T-061 and T-067 remain
same-map Type7 on Map01; total proposed Type11 links remains88.

The old X752..767/Y864..879 turret-only retention alternative is not selected. It
also excluded much of the original snowy setting, so it was not a complete island
preservation specification. Claw-side remains a historical provisional label;
original proper-game identity is unconfirmed and the location spell is generic
wilderness. See inventory/approved-r3-option-a.json and the current owner review.
No resource conversion, ocean replacement, production engine or usecode work is
authorized by R3 design approval. R1/R2/R4 and full M1 acceptance remain pending.

## WP4/WP5 sequence and acceptance

1. Obtain M1 review of R1â€“R4 and separate implementation authorization. Freeze
   input, canonical ownership, ocean stencil, correction rules and save ABI.
2. Implement demonstrated engine prerequisites in the ordinary DWD executable
   and build; verify normal games/mods without opt-in. Keep protected experiments,
   audio and accepted behavior untouched. No speculative new engine facilities.
3. WP4 deterministically derives two full source worlds, partitions canonical
   content exactly once and applies initial native Map00 ocean replacement.
   Map01 keeps complete original terrain; no viewport-based crop or void fill.
4. WP5 applies the 88 native Type11 links and map-qualified usecode/NPC/schedule,
   opening, creation/search/classifier, saved-return and native fixup corrections.
   Reuse existing detailed dependency matrices, changing bindings only if ownership
   changes. Implement no parallel teleport backend or autonomous walking seam.
5. Structural validation reads back every terrain instance, root/subtree, actor,
   egg and reference. Compare two fresh outputs, full Map01 terrain coverage,
   canonical uniqueness, corner removal exceptions, Map00 protected geography,
   ocean/water cells, template capacity and fingerprints. Compare original files
   AND directories before/after; include source provenance/publication checks.
6. Compare actual native gameplay and visuals systematically: representative and
   exceptional Type11 mechanisms/both directions, all same-map and marker/no-op
   dispositions, actual arrival/input owner, roofs/light/collision, opening from
   original initial party through genuine-shore arrival, equipment/storm/timing,
   companions, schedules/replacements, remote Moon's Eye view/return, native
   fixups/Silver Seed, save rejection and multi-map persistence. Verify original
   isolation and demonstrated sequence-breaking routes; correct actual defects.
7. WP6 completes original SI and Silver Seed campaign qualification and obtains
   owner gameplay acceptance. Loading and isolated checks never establish campaign
   fidelity. Only then undertake detailed WP7 coastline refinement and WP8 Map00
   sailing and maritime qualification.

Design checks are structural/provenance only. Converted-world rendering, collision,
natural opening, access, save/load and full campaigns remain NOT TESTED. The current
work stops at the M1 owner-review gate: no converter, ocean edit, production engine
change or usecode migration is authorized by this specification revision.
