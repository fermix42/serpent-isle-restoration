> **Owner acceptance recorded December 8:** map separation is formally accepted
> under the bounded criteria. WP6 is complete and WP7 is authorized. The following
> qualification report is retained as the acceptance evidence; its earlier pending
> language is historical. WP8 awaits explicit WP7 acceptance.

# WP6 targeted map-separation qualification — December 7, 2026

**Recommendation: ready for explicit owner acceptance of map separation, with the
bounded limitations below.** This is an engineering recommendation, not owner
acceptance, official-executable certification or campaign completion. Coastline
refinement and sailing remain held. [WP6](https://github.com/fermix42/serpent-isle-restoration/issues/7)
and the [master tracker](https://github.com/fermix42/serpent-isle-restoration/issues/1)
remain open for the owner's decision.

The [approved policy](../inventory/approved-wp6-targeted-qualification.json)
supersedes full-campaign automation as this gate's prerequisite. Full SI and Silver
Seed playthroughs remain release objectives. This report reuses qualified evidence
and adds focused tests without replaying unrelated quest chains. See the
[machine-readable receipt](../validation/wp6-targeted-map-separation.json).

## 1. Requirements satisfied by existing evidence

| Requirement | Evidence and scope |
|---|---|
| Approved geography and unique world ownership | Approved O1/R3 allocation and native readback: 3,000,606 ocean cells, complete relocated terrain, unique canonical object trees, 356 NPCs and 581 duties. Buildings, containers, IFIX/IREG and eggs retain allocation inventories. The current candidate's 292 non-Usecode resources remain byte-identical to Native transport D. This establishes resource reconciliation, not every possible interaction. |
| Collision and environment | [72 static collision/ground checks](../validation/stock-native-collision.json), including relocated dungeons; [18 active-map environment/lever checks](../validation/stock-native-environment.json). The initial inactive-map failures are retained, not converted to passes. |
| Every transition disposition | [322 transition rows](../inventory/owner-directed-transitions.json): original crossings use 88 native callbacks, same-map native mechanisms remain, eight matching markers and two original no-ops are accounted for; seven Silver Seed stair reset corrections are retained. Existing native crossing, same-map stair, scripted transfer and saved-return tests cover distinct contracts. This does not mean 322 runtime traversals. |
| Movement, creation, paths and callbacks | [Spatial reconciliation](SPATIAL_SCRIPT_RECONCILIATION.md): all 485 placement sites, 263 moves, 164 path calls, 104 schedule assignments, 215 activations, two schedule modifications and 1,578 immediate/delayed arrays are classified. Source coverage alone is not physical runtime proof. |
| Physical actors, dialogue, animation and timing | [Spatial receipt](../validation/native-spatial-script-reconciliation.json): physical temporary Batlin and Cantra, retained/reverse vision, Hounds/Banes and Edrin; actual chunks, ownership, visibility, frame progression, original dialogue, timing and persistence. Cantra comparison 31.75/32.27 seconds; Hounds 31.84/31.21; Edrin 49.14/49.75. No replacement timers. |
| Camera, mirrors and remote contexts | [Native camera contexts](../validation/stock-native-camera-contexts.json), [mirror/schedule boundaries](../validation/stock-native-mirror-and-schedule-boundaries.json) and the spatial receipt: native camera boundaries in both directions, original object creation, original guards and Avatar restoration. Not every remote target was entered at runtime. |
| Party and schedules | Natural opening and reunion, physical Shamino, [native dismissal/rejoin and deferred Wait boundary](../validation/stock-native-deferred-and-dismissal.json), Hawk activation, duty persistence and shared saved-return checks. Actual owner opening, Knight's Test/Banquet and Iolo recovery corroborate these mechanisms. |
| Native transport stability | [51 prior cache-correction assertions](../validation/native-transport-cache-correction.json), including live-reference observations, harder source eviction, wrappers and save/load. All 88 portal callbacks plus shared A104/A109 remain identical; new stress below exercises current resources. Owner liberated Fawn Tower without further crashes. |
| Silver Seed mechanisms | Existing environment/lever, collision, stair and saved-return evidence; new original/candidate lift branches below. Full expansion story/puzzle completion is not asserted. |

Owner-observed results also include the stated Fawn errands, equipment exchange,
letter delivery, Scots/map and replayed Cantra vision with physical Batlin. These
are attributed owner results on the existing DWD installation, not independent
official-executable certification.

## 2. Newly identified gaps and disposition

* Resurrection had only a native source contract. New actual corpse/callback tests
  close the local and cross-map corpse ownership/persistence gap.
* Silver Seed lift menu branches lacked direct comparative execution. All four
  branches now execute original native scripts and arrival/save checks.
* Current transport resources needed continuity and repeat-journey evidence after
  spatial placement changes. Exact resource/function comparisons and repeated
  native crossings close that bounded gap; prior live-cache evidence is reused.
* Current owner progress needed a new archive check. The latest archive is copied
  read-only, explicitly loaded in a supported disposable slot and round-tripped.
* Earlier structural-only audit claims remain narrowed: inventories do not certify
  physical presence at every site. Demonstrated scene families now have physical
  checks; unexecuted branches remain representative coverage, not blanket PASS.
* The cold inactive-map metadata concern is now closed as diagnostic-only by the
  [December 8 focused investigation](INACTIVE_MAP_METADATA_RESOLUTION.md). Native
  cold views/placements/movement load IFIX on the selected map; artificial foreign
  diagnostic loading can corrupt cached rendering but is not an original SI
  gameplay loading path. Entry alone is not asserted to repair a retained bad cache.

## 3. Additional tests and actual results

**68 runtime assertions passed in the initial WP6 qualification**, counted once for the selected final runs;
prior receipt totals are not added because their scopes overlap. The later
[metadata investigation](INACTIVE_MAP_METADATA_RESOLUTION.md) records its separate74 checks.

| Final run | Result | Controlled preparation and observed outcome |
|---|---|---|
| `wp6-seed-lifts-b` | 40/40 | Disposable original/candidate copies enable access flag 767; synthetic approach positions. Real shape958 activation, original Up/Down choices, four authored destination branches, physical eligible party, unchanged inventory/membership and native save/load. Original Map00 and restored Map01 preserve XYZ. |
| `wp6-resurrection-e` | 21/21 | Disposable native controls kill NPC2, find its actual corpse and invoke original helper96B with its three arguments. Third case moves only the corpse from Map00 to Map01 as setup. Original-local, candidate-local and candidate-carried cases persist death, revive a physical chunk actor at the corpse destination, restore inventory, retain original non-party state and persist revival. No production helper added. |
| `wp6-transport-stress-c` | 3/3 | Copied transport-upgraded fixture, synthetic Fawn approach; two real round trips, native save/load, subsequent north-road movement through trigger regions and returned gameplay control. Current run does not independently instrument cache pointers; prior typed cache evidence applies to identical transport functions/resources. |
| `wp6-owner-save-current-a` | 4/4 | Latest owner archive copied, renamed only inside disposable save directory, explicitly loaded; Avatar map/XYZ/health/inventory/equipment, all 356 identities/maps/memberships/duties and quest flags survive save/load. Source saves/config/usecode hashes unchanged. |

Failed fixture attempts are retained privately: missing Silver Seed access was an
original/candidate refusal; resurrection prototypes used a wrong helper arity,
unserviced acknowledgement or unsuitable corpse lookup. A later assertion wrongly
expected automatic party rejoining; original96B restores inventory and leaves
rejoining pending. These were test defects, not mod regressions. The corrected
final runs above pass actual outcomes. No owner desktop control was used.

## 4. Demonstrated regressions corrected

The existing installed candidate includes the physical Iolo/Shamino reunion
bindings, the native Fawn egg-cache correction and the Batlin/placement-family
correction. These retain their focused regression receipts and owner corroboration.
Batlin is temporary shape318/NPC-1 at 200,151,6, not canonical NPC287; it now shares
Cantra's Map01. The family fix also preserves captured owner maps and native
constructor forms. **No new production defect was demonstrated in this WP6 pass**;
therefore no new candidate installation or change to approved geography was needed.

## 5. Remaining limitations and practical risk

Severity here describes the bounded acceptance decision, not a promise of release
readiness. P0 is data loss/widespread failure; P1 is a demonstrated blocking
map-separation gameplay defect; P2 is a bounded limitation or residual risk.

| Severity | Limitation | Practical disposition |
|---|---|---|
| P0/P1 | None demonstrated unresolved by this qualification | Tested current saves and representative mechanisms pass. This is not proof that no undiscovered defect exists. |
| Closed | Inactive foreign-map metadata concern | [Focused source/cold-runtime investigation](INACTIVE_MAP_METADATA_RESOLUTION.md): diagnostic-only load can corrupt rendering; reviewed native gameplay does not perform that foreign IFIX load. No mod/engine correction needed. |
| P2 | Representative rather than exhaustive story/transition coverage | All transition dispositions and spatial sites reconciled; not all 88 links or later quest-state combinations run. Continue owner/community testing; full campaigns are later release work. |
| P2 | Official executable gameplay not certified | Native API/format/source checks and baseline-host actions support compatibility. Actual official binary gameplay acceptance remains a separate release gate; no minimum official release is newly certified here. |
| P2 | Save migration and interrupted scripts | Current same-native, transport-upgraded saves pass. Older pre-transport saves, foreign imports and already-broken in-flight scenes are not upgraded/certified by this code-only update. Completed scenes do not replay automatically. |
| Held scope | Detailed coast and sailing | Neither implemented nor tested by this qualification. Await explicit owner map-separation acceptance. |

## 6. Engine dependencies

No new production engine changes or mandatory DWD features. Current mod resources
use conventional native Usecode and standard map/IFIX/IREG/NPC/schedule formats.
Official1.12.1 headers/source contracts remain the pinned compatibility reference.
The CLI host is the authorized pre-Restoration baseline
`dcf7e4f9f1ffd7a6b02cfbf27235de155ddb3b62` with CLI-only diagnostics; no Restoration
production runtime behavior is introduced. Fixture-only controls are not installed
or distributed as candidate resources. Owner executable/settings/audio are preserved.

## 7. Exact candidate and save compatibility

* Generator source: `ee4da46564d86c5ed0dbf9b0b1d5486f53166550`; prior published
  receipt commit `d5b3a269fcecf7618cc21e0969ca70fc4f2be3ea`.
* Usecode SHA-256: `918565e30c869e683d79076b568270225be0a352cb1836ab7b8b7000f1ecdeb5`.
* Manifest SHA-256: `eee72a07d2a7e6e4ea83dcc6ce8136cd84077837d2df464684283a89c9a0cd6e`.
* All 293 installed payloads match; 292 non-Usecode resources match Native
  transport D. All 88 portal callbacks and A104/A109 are byte-identical.
* Baseline executable SHA-256:
  `e530ca894d96fc16668f10062a829fc5f9c6b9046741945abbcea41d7dc16902`;
  diagnostic source `76c1b1ea9`, ordinary Release/x64 build with `/DEBUG:NONE`.
* Current transport-upgraded native saves remain compatible. No new game is
  required for this script candidate. Owner archives, settings and executable
  were not modified; raw archives and fixture state remain local/private.

The [prior install receipt](../validation/native-spatial-script-reconciliation.json)
records backup, 319 protected files and installation verification. This report's
receipt records fresh installed continuity and current-save hashes without
publishing private archive names, paths or contents.

## 8. Acceptance recommendation

The bounded requirements have sufficient source/resource evidence, representative
native mechanism execution and owner gameplay corroboration to recommend owner
acceptance of map separation. The December 8 investigation closes the specific
metadata uncertainty with 74 additional runtime assertions, including explicit
diagnostic negative controls. It does not expand campaign coverage claims or
remove the separate official-executable gate.

Only the owner's explicit acceptance changes the gate. This report does not start
coastline or sailing work, close the master project, certify release readiness or
substitute for the separate official-executable gate.
