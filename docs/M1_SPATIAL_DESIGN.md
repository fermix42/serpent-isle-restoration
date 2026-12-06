# M1 spatial integration proposal

Implementation design in progress for WP3/WP5. This establishes common correction
rules and validation requirements; it does not discharge all263 movement sites,
approve cuts, or authorize WP4 conversion. Final per-site ownership assignments
must reference the exact region specification rather than review boxes.

The [Monitor sector proposals](MONITOR_SECTOR_BOUNDARIES.md) now instantiate two
entrance planes and lower-layer root recipes, with original native collar checks.
They are concrete examples for the remaining sectors; roof/terrain closure and
the full322-transition/205-binding reconciliation are still required.

## Spatial references

Keep three different concepts explicit:

1. An original authored location: immutable original XYZ plus a semantic region
   selector. Resolve its map using the approved partition, not proximity to the
   Avatar or a nearest-room guess.
2. A live world position: actual map plus XYZ, obtained from the object at capture
   time. Use it for return positions and relative movements. A boat later occupying
   vacated Map0 coordinates must not resolve to the dungeon at the same XYZ.
3. An identity: NPC number, live object/container reference or party membership.
   Preserve identity across relocation; map lookup is a property of that identity.

Do not change legacy position/query array contracts globally. A restoration helper
can construct a map-qualified movement array from a separately stored XYZ/map pair.
Queries need their own explicit map contract. A reference to a destroyed object is
not repaired by adding a map; preserve original lifetime/reacquisition semantics.

## Dependency and correction contracts

|Dependency|Treatment and implementation location|Required later validation|
|---|---|---|
|158 literal movement sites|WP5 usecode: qualify each authored destination with its semantic region; retain actor identity, XYZ, script delay and surrounding conditions. Leave a site unchanged only when its entire reachable source/target domain proves same-map.|Static site count reconciliation; exercise each distinct relocation mechanism and exceptional branch in generated candidates.|
|105 computed movement sites|Classify provenance as live position, authored formula, marker, caller-supplied destination or offstage storage. Propagate map from that provenance. Never default every unknown to Map0.|Per-site disposition links; assertions on source and destination maps, formula result and identity.|
|21 explicit player/party computed paths|Use the existing specific semantic review as the starting point. Capture map with saved returns; preserve story-selected companion and travel order. Do not replay full quests merely to reconfirm formulas.|Distinct branch/formula and return round trips, including save/load between capture and use.|
|Classifiers993/994 and56 direct callers|WP5: qualify coordinate regions by map, but retain each caller's intended semantic region class. A single `if map!=0` is insufficient for city cellars, trials and dungeon subregions.|Every original named region anchor; paired identical XYZ on the other map; wilderness/unknown fallback.|
|Marker eggs|Preserve quality/frame/range, selection order and dynamic marker motion. Resolve on the correct map at hatch time. Preserve unmatched original no-op paths.|Eight initial matching paths, two unmatched paths, moved marker, duplicate marker on another map, save/load.|
|Coordinate eggs|WP4 data: retain type7 for same-map destinations; type11 only for cross-map links. Preserve all activation fields and directed XYZ. No added portal for an authored same-map link.|All322 rows reconcile; native source activation and return relationship checks. Existing arrival-area audit is a structural baseline.|
|Continuous walking cuts|WP4 reviewed data: place minimal paired transition zones at approved cuts, with clear landing positions and deliberate source lifts. Do not generate portals from every model seam.|Both directions, alternate approaches, large party, gate/door open and closed, no repeat-transfer loops or surface leaks.|
|Remote object/egg searches|WP5 helpers plus narrowly scoped engine support if needed: query intended map without switching the Avatar/view. Keep radius, frame, quality and ordering.|Two maps with identical XYZ/shape; offscreen receiver; target chunks unloaded; no unrelated cache-in events.|
|Script-created/moved objects|WP5: distinguish container insertion from world placement. Create/locate in the intended map; carry map for subsequent position arithmetic. Retain attached scripts and ownership.|Create, delayed move, destroy, unload/reload and save/load; nested containers remain intact.|
|NPC initialization|WP4 one actor placement manifest; WP5 opt-in loading support before actor placement/schedule restoration where required. No duplicated NPC records on copied maps.|Every active NPC number unique; zero wrong-map initial schedules; natural new-game opening and mod-disabled behavior.|
|Native schedules|Keep same-map records unchanged. Explicitly qualify cross-map destinations with pending destination persistence; choose opt-in metadata or proven equivalent scripted schedule after exact ownership is assigned.|Time-boundary transitions on/offscreen, sleeping/waiting actors, schedule changes, save mid-route, no duplicated actors.|
|Native world-loading fixups|Route the twelve SI map patches and Silver Seed lever correction to the approved object-owner map; preserve registration order, native filters and repeated-load behavior. See the [curated manifest](../inventory/native-map-fixups.json).|Both active and offscreen map loads, original fixes exactly once in equivalent state, no accidental same-XYZ modification on another map, unload/reload and new/load game.|
|Scripted NPC/companion relocation|WP5: retain global NPC IDs, party membership and quest/control conditions. Change destination qualification only. Do not use generic party teleport to replace an individual relocation.|Hawk, arrest/trial companion selection, resurrection, dismissal/rejoin, actor death and offstage return.|
|Party transitions|Use existing native intermap party movement. Preserve waiting/dead/unable-to-act exclusions and landing search semantics. Do not silently force companions to follow.|Eligible arrivals, excluded members, crowded landing, carried inventory, following after return/load.|
|Environment and geographic events|WP5: qualify region predicates and event targets. WP4 preserves source eggs/flags and structural roofs. Do not move global time/quest state into per-map copies.|Weather/music/dungeon lighting, cached-in/once eggs, unloaded-map events, revisiting and save/load.|
|Ship/voyage/barge staging|Preserve original authored scripted voyage and identity; qualify each staging/shore destination individually. It is reference campaign behavior, not restored free sailing.|Hawk's original storm/voyage/shore sequence, party and barge ownership, load during staging. Sailing remains WP8.|
|Silver Seed|Use one shared actor/party/quest identity universe. Treat expansion destinations, created actors and return capture as explicit spatial dependencies, irrespective of physical map number.|Entry/return, saved return map, seven created-actor paths, expansion states, save/load and base-campaign return.|
|164 path-and-callback calls|Keep same-map paths and three-element loc arrays. For a path crossing a new cut, preserve destination map, callback item/event, success/failure semantics and party-following across portal transit. A four-element array is unsupported here.|Crossing and non-crossing paths, event14 failure, blocked gate, interrupted transit and save mid-route.|
|Native saved-position travel|Retain existing XYZ/map persistence for3BB:071/120/129; verify capture source is on the active map. Do not duplicate its state with a new helper.|Capture, map crossing, load and return; remote capture only if a real affected source domain requires it.|
|15 camera changes|Classify camera target map and scene staging; keep callbacks and cached activation on the intended map without relocating Avatar to satisfy a query.|Remote actor/object view, return to Avatar, scene interruption, cached events and save/load.|

These category rules are not evidence that every query, classifier caller or
computed site has already received its final correction. The final matrix must
link concrete site IDs to these rules and exact owning regions, and retain bounded
unresolved targets where source analysis does not establish a domain.

## NPC and schedule strategy

Maintain the engine's single global NPC registry. Partition world object roots,
not the registry; there must be no second copy of an actor because Map1 began as
a duplicate terrain/object source. Preserve NPC numbers, inventory, scripts,
party references, flags and schedules. Inactive/reserved records remain reserved;
the356-record ledger is not356 actors to spawn. Original267 active records and89
unused records require separate reconciliation. Seven script-created expansion
actors remain creation events rather than extra initial actors.

Classify each of the523 schedule entries belonging to active NPCs against its
actor's initial and reachable maps. Retain the58 entries associated with unused
NPCs for provenance without activating them. Do not call all581 entries broken.
For cross-map schedule travel, specify a destination map and a deliberate transit
policy; an actor cannot pathfind continuously between disjoint maps. Prefer the
existing offscreen scheduling relocation semantics where equivalent, with an
explicit map. Onscreen border travel must use an approved crossing or an original
scripted disappearance; do not introduce visible unexplained teleportation.

Keep a pending target's map through save/load and schedule replacement. Preserve
ordinary waits, script interruptions and party overrides. Audit native schedule
object searches against receiver-map semantics as well as usecode queries.

New cuts in continuous paths need a separate NPC/interaction contract. Native
intermap eggs transfer party members; they do not by themselves establish
nonparty crossings, pursuit, callback continuation or interactions between maps.
This affects the choice of cuts and belongs in the consolidated owner package,
with any necessary engine dependency defined only after that choice. Existing
authored stairs already have their original teleport semantics.

## Save and compatibility recommendation

Recommend **new restoration games in a distinct mod save namespace** for the first
candidate. Existing original SI/SI Fixes saves are not automatically migrated.
They contain world deltas, cached chunks, actor state, saved returns and pending
scripts expressed under the original partition; loading them into a converted
world is not a valid compatibility strategy. Preserve their bytes and normal
configuration. No original-save migration is part of WP4/WP5 without a separately
specified, lossless migration and validation plan.

Restoration saves should record a project schema/partition identity, including
generator rule hash and usecode compatibility version. Save the maps of captured
return positions, pending schedule targets and other restoration-owned spatial
state. Use the engine's existing actor-map persistence; do not serialize duplicate
NPC registries. Capture both loaded and unloaded map deltas through existing save
mechanisms, then verify with representative multi-map save/load tests.

Reject incompatible restoration schema transitions with a clear diagnostic
before applying a destructive migration. Preserve the source save and create a
separate destination for any future explicit migration. This is a proposed
compatibility contract, not a claim that an engine-level schema rejection facility
already exists. Check existing mod/save facilities before proposing an extension.

## WP4/WP5 sequence and structural gates

1. Finish exact ownership/lift specification, per-transition and per-dependency
   assignment. Consolidate consequential map/special-location/save decisions for
   one owner review. Record approval; retain prior proposals in Git history.
2. Freeze immutable input hashes and approved rules. Specify binary parsing,
   record identity, root/container closure, terrain sharing and output layout.
3. In WP4 only, generate into a new staging directory from explicit input lists.
   Never edit original assets or a player installation. Partition roots exactly
   once; retain original record ordering where semantics depend on it.
4. Reconcile terrain/chunks, IFIX/IREG roots, egg flags, container trees, unique
   NPCs and schedules. Emit local full reports and public aggregate summaries.
   Compare repeated output hashes. Unassigned selected records, conflicting
   owners or structural closure ambiguities are hard failures, not defaults.
5. In WP5 implement opt-in engine prerequisites and restoration usecode/data
   corrections in dependency order: spatial values/queries, initial actors,
   schedules, transitions/returns, region callers, quest and expansion events.
6. Validate a fresh disposable generated candidate: exact arrival/map ownership,
   companions, key/gate behavior, offscreen actors/events and multi-map save/load.
   Existing original-world runtime evidence supplies expected behavior; it does
   not certify the converted candidate. Broader campaign qualification is WP6.

WP4 vacated Map0 handling must prevent interaction leaks or sailing beneath
retained floating cave roofs, but must not implement the later ocean/coastline
design. No conversion, engine integration, ocean restoration or sailing is
implemented by this specification.


## Exact detached lava-shrine allocation proposal

The [scene selector](../inventory/detached-scene-selectors-proposal.json) specifies
Map1 proposal NORTHERN_LAVA_SHRINE at inclusive XY2560..2639,0..79, all original
stored lifts. Terrain context is exactly original chunks x160..164,y0..4. Keep whole
selected roots with true contained descendants; no global lift5 slicing or independent
copy of an interactive object. These bounds cover the complete isolated lava/context
allocation visible in native roofed atlas0A, including authored6D7 arrival2598,26,0.

The [original-root audit](../validation/detached-scene-closure-20261205.json) selects
465 roots:367 terrain,38 IFIX,60 IREG, plus2 true contained descendants. There are
no incoming or outgoing raw-TFA footprints across this perimeter, including toroidal
world-edge handling. Stored lifts include18 roots at5 and21 at6; the scene has two
type1 eggs and one type5 egg. Fingerprints retain reproducibility without publishing
the complete original root distribution. This supplies a concrete non-roofed scene
selector, not a new teleport, actor or geometry change.

Owner acceptance of detached special-scene relocation and vacated Map0 handling is
pending. Native converted-candidate lava hazards, raised props, eggs and scripted
arrival/return remain validation gates. Raw-TFA footprint closure does not establish
native walkability or reachable perimeter closure. Preserve original source metadata,
ordering and mutable identities; no implementation is authorized by this proposal.


## Exact detached starfield-dais allocation proposal

The same [scene-selector policy](../inventory/detached-scene-selectors-proposal.json)
now specifies NORTHERN_STARFIELD_DAIS: inclusive XY2304..2431,0..127, all original
stored lifts, terrain chunks x144..151,y0..7. Native roofed atlas09 separates this
starfield/stone allocation from the northern tower fragments below y128. The latter
remain independently conditional; this selector does not approve or absorb them.

Original raw-TFA audit selects226 roots (139IFIX/59IREG/28terrain), no contained
descendants and zero incoming/outgoing footprints. Stored lifts range0..11; selecting
only low roots would omit part of the raised scene. There are21 eggs:20 initial
usecode eggs invoking726(1),72B(1),72C(2),7B2(16), plus one type2 egg. These handlers
remain dependency review targets, not newly verified quest behavior.

The two proposed scene boxes are disjoint. Existing reviewed authored destinations
inside them are6D7:0FF in the lava allocation and725:1DB in the starfield allocation;
both already propose Map1. No literal destinations or84E placements occur in the
lava box; no computed numeric-domain destinations or84E placements occur in the
starfield box. This bounded anchor cross-check is not dynamic target closure.
Owner acceptance, mutable identity preservation and converted-candidate behavior
remain pending. Keep original coordinates and all layers; no maps were generated.
