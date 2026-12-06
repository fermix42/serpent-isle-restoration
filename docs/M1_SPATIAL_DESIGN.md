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

# M1 spatial integration proposal

**O1 supersession:** The complete Monitor allocation and Harnna duty remain nativeMap0. Monitor cuts, callback/proximity adapters and six memorial projections are eliminated. Other numericalMap1 hypotheses require geographic evidence and remaining owner approval before they can create engine requirements. EarlierB-specific figures/examples below are historical; current matrices and M1_DECISION_PACKAGE.md govern.


Implementation design in progress for WP3/WP5. This establishes common correction
rules and validation requirements; it does not discharge all263 movement sites,
approve cuts, or authorize WP4 conversion. Final per-site ownership assignments
must reference the exact region specification rather than review boxes.

The [Monitor sector proposals](MONITOR_SECTOR_BOUNDARIES.md) now instantiate two
entrance planes and lower-layer root recipes, with original native collar checks.
They are concrete examples for the remaining sectors; roof/terrain closure and
full-world structural closure remains required. All322 transitions now have
proposed treatments and the reviewed numeric movement domains have point maps;
these assignments do not establish complete migration volumes.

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
|Continuous walking cuts|WP4 reviewed aperture data plus the [opt-in seam contract](CONTINUOUS_CUT_TRANSPORT_DESIGN.md): per-actor transit, continuation and cross-aperture view/interaction. Proposed native eggs are a geometry demonstrator, not final transport. Do not generate cuts from every model seam.|Both directions, alternate approaches, large party, gate/door open and closed, no repeat-transfer loops or surface leaks.|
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


## Detached-scene script contracts

The [selected site contracts](../inventory/detached-scene-script-contracts.json)
cover30 original intrinsic sites. Six726 find_object calls use the Avatar object
returned at726:08A. Native object-receiver lookup searches that owner's inventory;
retain these container/identity operations rather than turning them into Map1 world
queries. This avoids unnecessary changes to item searches after a scene transfer.

The four reviewed outbound moves resolve Map0:6D7 party return1288,1583,0;
726 Avatar1668,123,0;72B/72C Avatar1671,114,0. Preserve party-versus-Avatar semantics.
6D7 then dispatches an ordinary Avatar path to1288,1590,0 with callback6D7/event10.
Qualify the preceding party return; retain the path's original three-element array
and ordering. No intermap path-array extension is implied by this sequence.

72B and shared7B2 require scene/item-map-aware nearby searches and object placement.
In72B:05E5 capture the source position and map before72B:05EF removes it, then use
both for72B:05F9 replacement placement. Preserve original empty-query behavior;
this contract does not invent a destination when the original loop captured none.
7B2 also has callers outside this scene, so carry its source-item map rather than
hard-code Map1 throughout the handler. Delayed effects/scripts retain their original
identity and timing. These bounded source contracts do not close all branches,
transitive helpers, cached activation or converted-candidate behavior.


## Current design closure versus later candidate validation

The numerical assignment inventories and mechanism contracts above are research
evidence. A generated-candidate test is deliberately deferred until WP4/WP5; its
absence does not require replaying original quests or researching every branch.
The remaining research work must change an implementer's specification, rather
than merely increase original-game runtime coverage.

| Deliverable | Current authoritative evidence | Remaining design work |
| --- | --- | --- |
| Region ownership |1391 larger-component proposals,197 residual dispositions and native roof crosswalk; actual-site retention policy|Complete whole-world terrain/root selectors for non-stencil allocations and explicit roof/context state treatment. Component-floor membership alone is not a full3D selection.|
| Exact boundaries |Monitor entrance planes/collars and two detached scene chunk/root selectors|Finish equivalent selectors for remaining allocation classes; expose genuine continuous-cut and northern detached-eligibility choices together.|
| Transition matrix |All322 directed records,83 intermap-coordinate candidates,226 same-Map1,3 same-Map0,8 markers,2 unmatched no-ops|Rebind affected entries only when final structural choices change; preserve marker dynamic domains and conditional nested endpoints. No need to rerun every original stair.|
| Scripted movement |All263 correction-domain records;158 literal bindings;47 computed authored/caller domain reviews including468 numeric records|Link runtime/captured destinations to final owner rules; retain explicit bounded dynamic contracts. Do not treat a dynamic live value as an unresolved numerical coordinate to be guessed.|
| Spatial dependencies |Intrinsic mechanism contracts, classifier/caller index, quality/marker reviews and selected per-site supplements|Complete actionable category/site-to-region dispositions where final ownership changes behavior, particularly classifier caller intent, remote world queries, camera and delayed scene work. Index inclusion alone is not a defect.|
| NPC/schedules |356 initial records,581 schedule rows,10 active mixed candidates, unique registry and replacement/revert contracts|Specify required nonparty transit at new cuts and concrete engine interfaces/metadata ordering. Retain unused status and original control state.|
| Saves |New restoration namespace, schema/partition identity, map-qualified returns/pending duties|Specify opt-in schema storage/rejection location using existing save facilities; no automatic old-save conversion.|
| Conversion/order |WP4/WP5 sequence above; immutable-source and root/container/barge constraints|Finish binary output/layout and ownership precedence sufficiently to reject conflicting/unassigned selected roots deterministically.|

Converted-world collision, multi-map saves, quest fidelity, party/NPC transit and
campaign acceptance remain future validation gates. They are not original-world
research PASS claims, and they do not authorize implementation before design review.
WP2/WP3 remain open because the design items in the right column are incomplete.


## Opt-in save partition compatibility interface

The [save contract](../inventory/restoration-save-partition-contract.json) specifies
restoration-owned `sirpart.dat`, an8.3 archive member compatible with existing FLEX
entry naming and ZIP saves. Its bounded canonical JSON carries project/format,
partition/input/conversion-rule SHA256 identities and a spatial-state usecode ABI.
The initial candidate requires exact equality with the active restoration manifest;
no implicit save migration, schema upgrade or downgrade is proposed.

Native IDENTITY is a separate game-family check. `restore_gamedat` permits the user
to override a mismatch (and accepts a legacy wildcard); both FLEX and ZIP restoration
then delete working state before extraction. Therefore IDENTITY alone cannot enforce
the proposed partition rejection guarantee. Do not overload it with project hashes.
For the opt-in restoration, inspect the partition member before either destructive
restore path. Missing/duplicate/malformed/oversized/incompatible metadata rejects
without a load-anyway bypass and without changing working gamedat. Check working-
gamedat resume and new-game initgame against the same expected manifest.

Saving must explicitly include the member in existing archive lists/counts and all
ZIP compression paths; adding a loose gamedat file alone does not persist it.
Keep native multimap chunk serialization and one global NPC registry. Captured return
maps and pending/restored schedule maps still require separately versioned runtime
state; this static manifest does not substitute for that persistence. Mod-disabled
behavior remains native. This is a demonstrated, narrowly scoped engine interface
requirement, not an implemented rejection facility or a new standalone save format.


## Deterministic conversion serialization contract

WP4 must use the existing engine resource layout. Native `Game_map::init_chunks`
opens one shared `<PATCH>/u7chunks`; `u7map` and IFIX/IREG names are map-qualified
through `Get_mapped_name`. Proposed Map1 therefore uses `map01/u7map` and
`map01/u7ifixXX` in the patch tree, not a second independent chunk dictionary.
Initial mutable state belongs inside generated initgame, with Map0 IREG members
and the existing native nested `map01` FLEX representation. Preserve all144
superchunk names and256 IFIX chunk entries per superchunk. Final member encoding
must be read back by the ordinary engine archive readers before qualification.

The generator plan must enforce these rules before producing candidate resources:

1. Validate every original input against the immutable fingerprint manifest and
   approved selector/rule versions. Reject unsupported headers, extended formats,
   truncated records, duplicate archive members and out-of-range chunk pointers.
   Existing research readers establish original-format parsing; they are not yet
   a lossless writer or proof that semantic decoding preserves every source byte.
2. Resolve original identities by source member and original byte offset. Terrain
   identity is world tile instance, not shared template offset. Build a private
   ownership plan first. Each original mutable root has exactly one owner; carry
   true inventory/readied contents and attached special records/terminators intact.
   Check conflicting or unresolved positive selection before writing anything.
3. Apply exact approved root exceptions first, actual-site retention/eligibility
   next, explicit scene volumes and collar/context rules next, then approved
   component/layer rules. A lower-priority rule cannot silently override a higher
   rule. Equal-priority contradictions are errors. A root extending through a lift
   boundary remains whole; a container child's gump position is never a world tile.
4. Preserve original IFIX records and IREG byte spans/order wherever no approved
   transformation applies. When rebuilding a stream, retain chunk/list delimiters,
   readied indices and attached scheduled-script/special data. The ordering ledger
   must distinguish original ordering from deterministic inserted records.
5. Barge-list objects are independent world roots but share an assembly ownership
   constraint. Their original serialized occurrence may be nested in the barge
   stream: emit that occurrence once, not again as an ordinary top-level root.
   Container descendants of barge members remain contents of their actual owner.
6. Never edit an original shared512-byte terrain template in place. Keep original
   indices/bytes, construct required per-instance256-cell variants, append unique
   new templates in deterministic first-use order (map number, superchunk, local
   chunk), and rewrite only the affected map pointers. Equal variant bytes share
   one appended index. Reject overflow of the native16-bit template index instead
   of wrapping or renumbering original templates unpredictably.
7. Explicitly distinguish source-record relocation, approved scenery/context copy,
   and terrain-instance variation. Context copies must have an approved mutation/
   query/collision disposition; IFIX origin does not establish immutability. No
   duplicate NPC/container/door/egg identity is permitted as a scenery shortcut.
8. Apply type7/type11 transformations from the directed transition matrix, retaining
   original activation/high data bits and lifts. Keep same-map Silver Seed type7
   workaround semantics, dynamic marker lookup and the two original unmatched
   no-ops. Insert only the approved authoritative new-cut mechanism in declared deterministic order; native demonstrator eggs and actor seam transfers must not independently double-trigger.
9. Keep NPC records globally unique. Apply the initial-map manifest before native
   placement/restoration, schedule row maps by validated source identity/index and
   runtime overrides by their own state. Do not duplicate npc.dat for the second
   map or infer NPC maps from terrain pointers at load time.
10. Emit candidate files only into a fresh local staging tree. The output manifest
    lists every path, source digest, transformation rule, owner and output digest.
    Reject source/game/save/config paths and overlapping staging/input trees.
    Repeated generation from identical inputs/rules must produce identical bytes.
    Read back output and reconcile every original record/assembly/descendant,
    transition, native patch, actor and schedule against its declared treatment.

Exact vacated-Map0 and Map1-exterior terrain treatment remains an approval/specification
gate. It must not be filled by a guessed water/void tile or by treating every remaining
copy of the original world as accessible. WP4 may not implement the later coastline
or sailing design. Once the noninteractive candidate treatment is selected, its exact
cell/template recipe must join the approved manifest and the same readback checks.

These are implementation constraints, not a claim that a converter, template variants
or separated initgame have been produced. Whole-world selectors and the unresolved
context/terrain choices must be finished before this serialization plan can run.


## Classifier caller map origins

The [classifier caller census](../inventory/geographic-classifier-callers.json)
resolves the historical56-callers wording:56 functions contain94 direct calls,
90 to994 and4 to993. The shared994 body captures Avatar XYZ and calls993. Its
90 callers therefore obtain map qualification at the wrapper's Avatar capture;
they do not each require an invented authored destination. The direct6AF:0A4 call
uses Avatar position captured at6AF:047. Direct994:00D is the wrapper's own call.
Direct8F9:009 and8FA:0BC use8F7's saved position and require the matching persisted
saved map, rather than the current Avatar's map.

The [94-site disposition matrix](../inventory/geographic-classifier-dispositions-proposal.json)
assigns map-value origin, WP5 location and future validation to every direct site.
It preserves all30 caller-function diagnostics and eight literal-reference candidates
without claiming branch reachability or dynamic entry closure. Existing117-site
movement-helper caller output remains semantically identical after adding the
classifier-only audit mode.

The shared classifier must preserve original semantic return codes at their owning
allocations while consulting the approved map-qualified partition. A blanket
Map1-wilderness return would break special/city-related interiors; vacated Map0
coordinates must not impersonate the migrated region merely because XYZ match.
Final semantic region rules still depend on the approved allocation definitions.
Saved-return validation must change maps between capture/classification and include
save/load. This is source/map-origin closure, not final classifier implementation.


The [single consolidated decision package](M1_DECISION_PACKAGE.md) now separates
consequential choices and recommendations from independent technical closure. It is
a preparation draft, not an approval request or a claim that M1 is ready.


## Camera target-map disposition

The [camera origin audit](../inventory/camera-target-origins.json) and
[15-site disposition matrix](../inventory/camera-dispositions-proposal.json) identify
11 Avatar views and four other target domains:3A6:2AC selected created scene actor,
410:3AC NPC37,7FD:075 original script item,9B6:0ED selected/created actor after its
placement/schedule setup.7FF:153 and931:3FC are Avatar views through get_npc_object,
not unknown NPC selections. Immediate native operands verify410/440 targets despite
their retained whole-function diagnostics. No diagnostic is silently cleared.

Native set_camera closes gumps and centers an actor/object, but set_scrolls still
reads Game_window::map and computes roof/dungeon state from it. Therefore a remote
actor on another map cannot be certified by XYZ-only camera movement. Same-map
calls retain native behavior. A cross-map view requires an explicit view-map/loading/
cache-activation contract that preserves the Avatar's actual map, original scene
identity, controls and later return to Avatar. Do not teleport the Avatar merely to
make a remote scene visible or let view changes silently retarget world queries.

9B6 is concrete mixed-map staging: its six reviewed authored destination records
include three Map0 and three Map1 entries. Qualify the view from the actor after
placement, retaining coupled caller selectors. This does not prove all source-map
combinations execute or approve a broad camera redesign. Native candidate checks
must cover same/different maps, equal XYZ, cached scene eggs, return, interruption
and save/load. The existing scenery-query census reproduces unchanged after adding
the camera audit mode; no engine/rendering implementation was changed.


## Indexed dependency to implementation-contract matrix

The [complete indexed-site matrix](../inventory/spatial-dependency-dispositions-proposal.json)
links all8782 intrinsic candidates to17 explicit
[treatment/location/validation rules](../inventory/spatial-dependency-rules-proposal.json).
This supplies traceability for the original census, not8782 defects or completed
per-branch map assignments. Site applicability, final semantic owner and existing
source diagnostics remain governed by the specific movement/query/classifier/camera/
actor supplements. Direct external classifier calls retain their separate94-site matrix.

The rules distinguish preserved global identity, ordinary party membership, existing
map-qualified placement/saved-position APIs, restoration usecode corrections and
conditional narrow engine requirements. `update_last_created` already reads a fourth
map element; `create_new_object2` delegates to that placement path. Use those native
facilities rather than proposing redundant creation/placement intrinsics.

Coverage includes1421 schedule-state,824 world-or-inventory query,1578 attached-script,
838 position-capture,947 creation/placement,234 path/callback and239 proximity/terrain
sites, as well as the263 movement sites.668 audio-initiation calls retain accepted
backends/IDs/synthesis and original timing; only demonstrated geographic initiation
predicates belong to restoration usecode review. No audio implementation is reopened.
602 visual-effect and59 environment sites have explicit scene/global-state contracts
without claiming every event needs changes. Global quest/identity state is never
copied per map.

Mechanism coverage does not settle cross-map transport, roof/context state, unknown
remote targets or final geographic classes. It allows equivalent operations to share
one implementation/validation contract while exceptions retain their own records.
The matrix is reproducible with tools/build_spatial_dependency_dispositions.py and
contains technical IDs/rule links only, not original bytecode or resource payloads.


## Proposed temporary exterior fill material

The [candidate exterior proposal](../inventory/candidate-exterior-terrain-proposal.json)
identifies existing original shape48/frame5 (encoded terrain word0x1430) as the
reversible black negative-space fill for exact approved candidate exterior cells.
Four original map/chunk samples reproduce that shape/frame; original TFA bytes are
8,0,0 (solid/nonwater/height0), tied to the input digest. Native Check_terrain marks
it solid and the lift0 movement check blocks ordinary walkers without swim/fly.
No water, coastline, new artwork or game resource was generated by this selection.

This is a material proposal, not an exterior-sealing proof. Flying, swimming-capable,
ethereal/map-edit and raised movement have different native rules. The preserved-cell
mask and relevant movement-class boundaries still require specification/validation.
Use per-instance chunk variants only in approved cells; retain source provenance so
WP7 ocean construction remains separate. Preserve authored paths, roofs, structures,
scene areas and entrance collars. O5's review must include this exact temporary
material and its limitations rather than a guessed water/void tile.


## Preserved-cell mask audit and Furnace exchange selector

The root reconciler can now form an analysis-only2D preservation union: the private
proposed floor mask, complete Map1 root XY footprints, exact detached scene rectangles
and declared Monitor collar/plane cells. Its current1736803 cells are not full3D
volumes, native collision or an approved fill mask. No game terrain is generated.
The public report carries hashes/counts and bounded omissions; the full byte mask
is neither published nor used to convert resources.

Cross-check1126 Map1 source/destination/movement/table/actor/schedule point records.
The first union omitted10 teleport destinations plus unused Kessler row536. This
shows why full root counts and teleport identity agreement alone cannot approve an
exterior fill. Do not add isolated landing pixels to hide missing room geometry.

Two omissions are the Furnace northern exchange. The exact proposed allocation is
inclusiveXY2560..2623,80..127 (chunksx160..163,y5..7), all stored lifts. Native atlas0A
shows its furnished room separately from the lava shrine;115 roots (20IFIX/37IREG/
58terrain), no descendants and zero incoming/outgoing raw-TFA footprints. Two original
type7 eggs at lifts0/3 remain intact. This preserves complete context for reviewed
T-185/T-213 arrivals without claiming those travel paths have native PASS evidence.

The union now omits nine reviewed points: T-016/136/137/173/190/192/196/218 destinations
and unused Kessler row536. `fill_authorized` remains false. Each omission needs its
actual allocation/context resolved; Kessler's unused/void status must not be repaired
into a new reachable room. Eight teleport targets and this inactive anchor remain
explicit research work, not a certified candidate boundary. Current proposed root
maps update to135679Map0/157138Map1; all330 source/marker identity checks still agree.


## Pothos detached corridor preserved context

The exact proposed POTHOS_DETACHED_CORRIDOR selector is inclusiveXY320..351,
2080..2175, all stored lifts (chunksx20..21,y130..135). Native roofed atlas61
shows the full isolated portal/statue corridor, its original water/negative-space
context and southern arrival area. It excludes the neighboring pod at394,2162.
The audit selects32 IREG world roots plus7 true contained descendants, no incoming/
outgoing raw-TFA footprints. Three type5 eggs invoke797; monster/music/teleport eggs
retain their original fields, identities and ordering. No new route or portal is added.

This whole-room rule preserves T-190 destination343,2166,0 without inventing an
isolated landing pixel. It is a proposed basement/corridor allocation, not migration
of Pothos's actual-site Moonshade house or a new native travel PASS. Root proposals
now135648Map0/157169Map1; descendants1533Map0/1798Map1. All330 transition identity
checks remain consistent. The1739874-cell analysis union still excludes T-016/136/
137/173/192/196/218 destinations and unused schedule536. Fill authorization is false;
Fawn layering/eligibility, lower-storey and original void targets remain separate.

## Whole north-pod reconciliation and preserved-mask result

The FAWN_NORTH_STRAW_CELL_POD scene selector uses inclusiveXY976..1023,1552..1583,
all stored lifts.148 roots/14 descendants and zero raw-TFA crossing footprints give
one proposed allocation for T-136 lift4 source and T-173 lift0 return. Exact scenes
now participate directly in authored-point resolution, above baseline component
recommendations and below exact retention/anchor overrides. No city upper structure
is selected through the separate lower-room review envelope.

Only T-136 changes numeric transition treatment: intermap candidate to native7Map1.
One literal and five computed destination records follow the same scene, including
the625 arrest target. Recomputed6B6 separation remains200..222tiles from the82
remaining conversion sources, outside radius30. OriginalXYZ/flags/native observations
are unchanged. Actor and schedule numeric point totals remain unchanged.

Current root proposals135500Map0/157317Map1, descendants1519/1812. The analysis
union1741410cells covers1133 Map1 point records except T-016/136/137/192/196/218
destinations and unused schedule536. Fill remains unauthorized. The concrete room
proposal resolves an internal split; actual town lower-storey, upper retention and
remaining void/platform context are not approved or inferred from this result.

## Uncovered destinations: unchanged void versus changed floor

Source map/chunk lookup now qualifies every uncovered point against the proposed
fill material. T-016/T-196 and unused Kessler536 already have original flat48/frame5;
the base terrain would remain byte-equivalent to the selected fill at those cells.
This does not certify their roof/volume context, actual safety or quest applicability,
and it does not turn a questionable original destination into a new walkable landing.

T-136/T-137 use original flat15/frame4 and15/frame5; T-192 uses50/frame4; T-218
uses147/frame20. These four floors would change under fill and require actual
room/layer/context preservation. All seven points remain listed in the report, with
four terrain-changing and three unchanged-base-flat cases distinguished. The fill
policy/source hashes are verified during lookup. Fill authorization remains false.

## Current Fawn retention reconciliation

The actual-site town selector928..991,1760..1823 retains792roots/33descendants
onMap0 at all stored lifts. Its four endpoint bindings and common root/point
resolver agree. Root totals are now135502Map0/157315Map1. The detached north pod
remainsMap1; T-136/T-173 become intermap, T-137/T-141 native7Map0 under their
separate northern-hatch binding. That hatch eligibility remains open.
Transition totals82intermap/225native7Map1/5native7Map0 supersede historical
82/227/3 references. Preserved union1741408cells/1129points leaves T-016/T-192/
T-196/T-218 and unused536 outside; only T-192/T-218 have changing base flats.
Fill remains unauthorized. Actor/schedule and movement destination map totals
are unchanged. The [bounded town script review](FAWN_TOWN_SCRIPT_REVIEW.md)
preserves original guards and owner-map requirements for6B1/6B2/6B8/734.

## Current landing/context proposal

All four changing-flat destinations T-136/T-137/T-192/T-218 retain complete
originalMap0 contexts. T-147/T-192 become reciprocal intermap proposals and
T-218 stays native7Map0. Totals83intermap/223native7Map1/6native7Map0; canonical
owners135505Map0/157312Map1. Original XYZ/activation fields/runtime statuses remain.

[Exact analysis masks](EXACT_PRESERVATION_MASKS.md) preserve1741758Map1 cells and
9406720Map0 cells, covering1126/1160 reviewed points with no omissions. Map0 passes
162205 canonical/context footprint checks. No fill or geometry acceptance follows.
The [linked-context rule](../inventory/shared-context-state-contract.json) selects
26734 canonical roots, including six memorial upper pieces needed for the lower
passage's overhead context. Proposed representations share canonical identity/state;
they are not extra original roots. [Context/view/seam interfaces](SPATIAL_CONTEXT_INTERFACES.md)
specify the substantive conditional engine scope. Final owner handoff still needs
the R04 affected-domain audit; candidate behavior remains NOT TESTED.
