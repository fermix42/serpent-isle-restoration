> **Subsequent owner decision, December 8:** map separation is formally accepted,
> including this diagnostic-only closure. WP6 is complete; WP7 is authorized.

# Inactive-map metadata investigation — December 8, 2026

**Disposition: close the WP6 gameplay concern as diagnostic-only.** The active-map
assumption in the engine is real, and deliberately violating it can produce bad
rendering. The bounded source call graph and cold native tests establish that the
reviewed original/restored gameplay paths do not perform that foreign IFIX load.
No mod correction or production engine change is needed. Map separation remains
ready for explicit owner acceptance; that acceptance has not been recorded.

[Receipt](../validation/inactive-map-metadata-resolution.json) ·
[WP6 qualification](WP6_MAP_SEPARATION_QUALIFICATION.md) ·
[WP6 issue](https://github.com/fermix42/serpent-isle-restoration/issues/7).

## Metadata and consumers

`Game_map::get_ifix_chunk_objects` calls `Map_chunk::setup_dungeon_levels` after
reading the chunk's IFIX objects. That routine consults `gwin->get_map()` when
applying normal/snow mountain-top footprints to intersected chunks. If an inactive
map is explicitly loaded, those writes go to the active map at equal XY rather
than the IFIX owner's map.

| Derived value | Effect and relevant consumers |
|---|---|
| Per-tile `dungeon_levels[256]` | Mountain-top footprint coverage; SI normalizes a covered tile to height5. `set_scrolls` and Avatar movement read it into the view's dungeon classification. `paint_blackness` uses coverage to mask non-dungeon tiles. |
| `dungeon_lights` / `non_dungeon_lights` | The routine recounts the owning chunk's ground lights only when it has dungeon levels. Missing coverage leaves lights classified outside. `paint_chunk_objects` selects one of these sets; the clock uses the resulting light strength and dungeon state for palette selection. Object frame/light changes also consult coverage. |
| `ice_dungeon` quadrant flags | Snow mountain pieces set these bits on the owning chunk itself, without the erroneous active-map lookup. This specific cross-map write defect does not relocate the flags. With all quadrants set, the renderer uses ice mask color73 instead of black. No new broad ice-dungeon certification is claimed. |

Dungeon classification also selects the night/dungeon palette irrespective of
daylight. Roof cutoff (`get_render_skip_lift`) comes from the native roof/cache
query, not directly from `dungeon_levels`. The forced foreign scenery load also
exposes active-map assumptions in derived chunk/render cache initialization; the
negative control reports cutoff255 instead of5. We record that observed effect
without attributing every artifact solely to `setup_dungeon_levels` or expanding
this into a general cache audit. These fields are derived state, not quest flags,
NPC identity, schedule data or persisted world-object ownership. Collision does
not consume `dungeon_levels`; the diagnostic artifact is not evidence of a new
normal-gameplay collision regression.

## Can native gameplay cause this initialization?

The bounded call graph starts at the one `setup_dungeon_levels` call site, rather
than reauditing original scripts:

1. IFIX setup is reached through `get_ifix_chunk_objects` → `get_ifix_objects` →
   `get_superchunk_objects`.
2. Ordinary screen loads (`read_map_data` from scrolling, rendering and viewport
   centering) operate on the selected `Game_window::map`. Thus the map receiving
   the IFIX load is the active map.
3. The other superchunk readers are editor shape scanning/location services and
   `ensure_chunk_read`. The latter is used by editor location search and our
   explicit-map diagnostic. They are not original SI Usecode intrinsics.
4. Native `create_new_object2`/`update_last_created`/`move_object` place objects via
   `Game_object::move` and `get_chunk_safely`. Creating a chunk container does
   **not** read its IFIX or call dungeon setup. Native nearby queries and actor
   placement do not add a foreign IFIX-loading route.
5. Avatar `move_object` selects the requested map before centering/loading it.
   The candidate's existing A103 camera composition uses that native operation to
   select the target map, restores Avatar ownership without a scenery load, then
   invokes the original camera operation. It does not initialize IFIX with the
   old map selected. All15 original camera calls already use this composition.

Therefore the relevant source paths have no ordinary native Usecode route to the
specific foreign-map IFIX initialization. This is a statement about the inspected
baseline and current conventional candidate, not every conceivable engine mod,
editor operation or future diagnostic.

The authorized host is based on `dcf7e4f9f1ffd7a6b02cfbf27235de155ddb3b62`, before
Restoration production changes. Its difference remains CLI source/build wiring
and CLI speech acknowledgement only. The sole new host change exposes two
read-only values in `view_state`: dungeon classification and renderer cutoff.
No loading, camera, cache, metadata, scheduling or rendering behavior was changed.

## Existing dependency inventory reviewed

The existing8,782-site ledger and placement reconciliation were reused. Only the
metadata-loading risk was traced:

* All15 `set_camera` identities are listed in the new receipt, including original
  3A6 viewer calls and9B6 scene movement/camera composition. Their shared A103
  contract covers map selection before a view loads.
* All17 original3A6 camera-actor creation sites retain their approved Map00
  destinations. A telescope on Map01 creates its target without loading IFIX;
  the subsequent native composition selects Map00 before the view loads.
* Original207:0BE creates the Batlin stand-in before Cantra's9B6 movement/camera
  sequence. The existing Map01 placement is retained; actual cold execution is
  tested below.
* Existing captured-owner placements, such as6D9:22F and7B2 helpers, use the same
  native placement path. NPC movement/schedule/path operations do not introduce
  another IFIX-reader entry point. Their prior gameplay qualification is retained.

No original script, geography or previously qualified mechanism was changed.

## Controlled native tests

**74 runtime assertions pass**, including deliberately corrupt diagnostic negative
controls. Those controls are not counted as successful normal gameplay. Final
raw evidence remains local/private; no original assets or saves are published.

| Run | Actual scope and outcome |
|---|---|
| `metadata-native-cold-b` — 50 checks | Original/restored native creation and NPC16 movement into initially unloaded dungeon391,1382. Read-only `load:false` queries prove IFIX stays cold after placement. Real camera selection loads the correct map: height5, native ground torch in the dungeon-light set, roof cutoff5. Actual Avatar entry and save/load preserve correct metadata. Two diagnostic-only cases intentionally force foreign `load:true`; their expected failures/recovery are described below. |
| `metadata-cantra-cold-a` — 14 checks | Original and current restored Cantra/Batlin vision, with disclosed disposable disappearance prerequisites. Target IFIX is cold before actual ball activation. Both report dungeon height5, ice=false, matching light counts and roof cutoff15 throughout the remote samples; physical actors, animation, dialogue/control and native persistence pass. Prior timing comparison remains consistent. |
| `metadata-viewer-cold-b` — 10 checks | Actual original3A6 magic telescope/mirror viewer at2364,168, accessed on original Map00/restored Map01. The randomly selected destination is demonstrably cold before use; both native timed views return. Restored target2405,1184,14 is on retained Map00. Five sampled tiles, dungeon classification and roof cutoff match an independent original-SI entry at the identical target. Subsequent entry preserves the samples. Original's separate random view584,2480,14 is recorded without pretending the two random selections were identical. |

The dungeon fixture supplies a native ground torch701/quality60 so lighting-list
classification is observable, rather than comparing two empty light sets. It uses
fixture-only controls and temporary camera actors; those controls are not candidate
resources. NPC16 is placed and held in native Wait in disposable copies. The actual
Cantra and3A6 viewer runs use current production mod resources/original scripts.

Actual CLI screenshots were visually inspected. Healthy original/restored dungeon
entry captures have identical PNG SHA-256
`70cda0d25d7fdcb9f142c9e7c3759e2f1f7128d7c5ed26616f5ea4fa6c0538e0`:
same exposed corridor/roof cutoff and illumination. The artificial retained-cache
negative control instead renders an obscured/black view. These private captures
support rendering observations only; normal decisions use structured state.

## Persistence and the diagnostic negative controls

The diagnostic concern is not dismissed as visually harmless:

* `inspect_map_tile(map=1, load=true)` while Map00 is active reproduces missing
  Map01 dungeon coverage. After a remote view, height is0, the added light is in
  the outside set and the roof cutoff is255. The setup is explicitly artificial.
* If Avatar entry occurs directly while that bad target remains cached, height0
  persists. Native entry does **not** unconditionally recalculate already-loaded
  IFIX. It would be wrong to rely on entry alone as a general repair.
* In the tested camera-return-then-entry path, native eviction/reload reconstructs
  height5 and moves the light to the correct set. Both negative controls rebuild
  correct metadata after native save/load in the active destination.
* Clean native creation/movement/view/entry paths never acquire the bad state.
  The real Cantra scene and original3A6 viewer load their cold target correctly
  before the metadata influences their visible remote view.

An early fixture assertion incorrectly expected corrupted metadata always to
persist through camera return and entry. It was corrected after the observed
reload, and a separate direct-entry control verifies the retained-cache case.
The first viewer fixture treated `state.video` as window dimensions; it is a driver
name. The corrected client reads its disposable logical-window configuration.
These setup errors are retained as test errors, not mod regressions.

## Resolution and acceptance recommendation

Close the inactive-map metadata concern for WP6: **diagnostic-only foreign loading,
with no demonstrated or source-reachable original SI/current-candidate gameplay
regression through the inspected native paths**. The engine assumption remains;
this does not claim it was repaired. Foreign forced loading must not be used to
prewarm a gameplay-fidelity session. Editor/diagnostic operations remain outside
the ordinary play contract.

The installed candidate is unchanged: generator commit
`ee4da46564d86c5ed0dbf9b0b1d5486f53166550`, Usecode SHA-256
`918565e30c869e683d79076b568270225be0a352cb1836ab7b8b7000f1ecdeb5`.
All293 payloads remain identical to the WP6 candidate. Owner saves/settings and
executable are preserved. No new production engine dependency, mod patch or save
migration is needed; prior current-save compatibility remains valid.

Recommendation: **accept map separation when the owner chooses**. The specific
metadata uncertainty no longer justifies delaying that decision. Representative
campaign coverage and official-executable certification retain their separately
documented scopes. No exhaustive campaign claim, automatic acceptance, coastline
work or sailing work follows from this investigation.
