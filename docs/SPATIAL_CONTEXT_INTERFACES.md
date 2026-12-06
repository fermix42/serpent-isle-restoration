# Proposed context/view/seam interfaces

**Current scope after owner approval:** Approved Monitor geography remains entirelyMap0, so it requires no cross-mouth view, path, interaction or alias interface. General interfaces below remain conditional on independently justified and approved map splits.


These are implementation contracts, not engine declarations or implemented APIs.
The restoration opt-in must be validated before enabling them. Normal Exult behavior
and the single ordinary build remain unchanged. Required engine work is substantive;
approving map numbers alone does not approve that work or prove its behavior.

## Common reference and presentation context

Use a context-aware reference containing canonical object identity, weak native
object binding and receiving map. Ordinary references with no projection retain
legacy behavior. A projected reference preserves one logical state/identity while
position/map-dependent operations retain its receiving spatial context. The
[shared-context contract](../inventory/shared-context-state-contract.json) specifies
query deduplication, equality, mutation, animation/script ownership and persistence.
Independent Game_object copies do not satisfy it: native objects have one chunk
pointer, and Usecode_value equality compares object pointers.

A view context contains explicit map, focus XYZ, camera/follow driver, scroll,
clip and derived roof/dungeon/ice/light state. Rendering helpers consume that
context instead of temporarily rebinding Game_window::map/Game_singletons::gmap.
Those remain gameplay state. Target loading accepts explicit map and visible
rectangle; the current read_map_data global-scroll wrapper is insufficient for
an independent view. Owner-map roof setup remains DWD dependency5.

Required interface operations, expressed as design signatures:

| Operation | Inputs and result | Invariant |
| --- | --- | --- |
| Resolve context reference | native/canonical reference plus receiving map → validated context reference | Never create a duplicate original identity or infer a map from equalXYZ. |
| Prepare view | target map/focus/rectangle → prepared persistent chunks and view metadata | No Avatar move, global-map swap, extra time/proximity events or partial view commit on failure. |
| Replace camera target | original target → prepared view commit | Retain existing set_camera intrinsic ID/argument count and original gump/call ordering. |
| Render view | explicit view context → image/light presentation | Terrain/object/blackness/occlusion/light helpers use the receiving map; source state ticks once. |
| Compose aperture | primary and secondary contexts plus approved opening/occluders → clipped image and pick domains | Secondary map is visible only through the opening; unique targets, original obstruction/range. |
| Resolve aperture interaction | screen/ray/source context → canonical target and target context | Never click a sameXYZ object elsewhere on the other map or bypass a door/curtain. |
| Plan route | actor context, final map/XYZ, approved directed edges → local legs and continuation | No generic map-inequality teleport and no terminal success at an intermediate hop. |
| Commit seam step | actor/action identity, edge, target footprint/lift → atomic transfer or native blockage | Preserve callback owner, final destination, inventory, targets and schedule; no party sweep. |

Implementation entry points include usecode set_camera/receiver/query adapters,
Game_window camera/scroll/transfer code, Game_map explicit rectangle loading,
Game_render map/terrain/object/light/blackness helpers and actor path/action
continuation. Native viewport checks require map equality before XY/lift tests.
Exact low-level signatures can follow project conventions; the data and behavior
contracts above must not be replaced by global-map swapping or separate simulation.

## Camera compatibility and lifecycle

Keep original actor following. Nonactor set_camera centers once and retains the
previous camera actor/follow driver, as native code does; it must not silently
become object-follow mode. Initial roof/light metadata uses the new focus/map,
while later native driver movement/recentering resolves that driver's actual map.
Invalid/destroyed/unplaced targets preserve native no-op behavior after original
gump handling, not a guessed valid map. Explicit Avatar return uses live Avatar
map/XYZ, even when equal to the prior remote focus numerically.

SI activate_cached returns unless the game is BG. Preserve this camera no-op;
remote SI viewing must not invent cached-in egg activation. View-only resource
leases must not invoke physical-travel emulate_cache: that routine removes
weather effects and purges scripts before its map-aware chunk comparisons.
Preserve native same-map behavior and separately review actual movement lifecycle.
Invalidate view/alias weak references before clear_world; native read_npcs resets
camera_actor to main_actor on load. Do not invent persistent remote-camera state.

## Continuous cuts and failure semantics

The [transport proposal](CONTINUOUS_CUT_TRANSPORT_DESIGN.md) remains authoritative
for the two exact Monitor apertures, directionality, per-actor transfer, native
collision/door rules, reciprocal guard and terminal callback behavior. The new
native-egg layout is a geometry demonstrator only. Do not enable both independent
eggs and seam transfer. Party eligibility for existing original stairs is unchanged.

Aperture clipping and cross-aperture interaction are required for fidelity, not
optional polish after Avatar transfer. Preserve original visible/reachable opening,
pursuit and projectile behavior. On unsupported operation, implementation validation
fails: no silent wall, lost callback, stopped NPC or invulnerable boundary. Native
walk/swim/fly/ethereal/raised and multi-tile collision must be checked where affected.

These source-supported contracts close the proposed interface shape. They do not
certify a prototype or remove owner scope decisions. Candidate V04/V10/V11/V14/V16
must verify the actual engine integration, persistence and visual behavior.

## Bounded overhead check at the proposed cuts

Original raw footprints put cache roof969/frame10 at lift5 across all four entry
rows (source u7ifix7b:001484). Memorial entry rows lie under roof962/frame10 or9
at lift11 (000FDC/000FC4). This is a column check, not full actor clearance. The
six retained memorial superstructure roots must therefore supply linked Map1
collision/view context; merely keeping their originals onMap0 drops lower-passage
context. The exact source group is included in the projection selector.

The original low-layer anchor range0..4 does not authorize clipping actor bodies
at lift5. Validate full native source/target body footprints, overhead context,
retained upper-floor ownership and every affected flying/raised approach. Changes
to canonical geometry invalidate derived collision, views and seam eligibility;
unsupported mutated geometry is candidate failure, not an assumption of immutability.
