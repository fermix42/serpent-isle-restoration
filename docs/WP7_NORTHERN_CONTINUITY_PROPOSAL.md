# Revised northern continuity — owner review, December 8, 2026

**Proposal only: not installed. WP7 remains open; WP8 held.** The owner likes
the water blend, rejects the inherited water markings, requests modest varied
blocking icebergs throughout icy waters and asks to dissolve the old cleared
rectangle. Custom chunks are expressly encouraged. This revises the previous
proposal below; it does not authorize geographic installation.

## Demonstrated inherited artifact

Exact tile trace at X96–127/Y784–815 finds 1,024 original icy-water cells
(shapes 3/6). The installed coastline treatment instead contains 908 plain
water cells and 114 selected original water cells. The earlier
`native_water_seam` ledger identifies the retained fragments. Partial water-art
selection created repeated dark markings: these are neither relocated dungeon
objects nor artifacts first introduced by the latest proposal. The initial chat
explanation attributing them to the latest blend was wrong and was corrected
once the original and installed grids and the older conversion ledger were
compared. The entire 1,024-cell sample is reconciled in this revision.

## Revised native result

Normalize complete ocean-water patterns on both sides of the old rectangular
allocation, using the same native icy-water patches and blue-ripple blend style
the owner likes. Ocean connectivity confines the operation to sea water rather
than indiscriminately painting inland pools. A rounded, gently irregular
coast-following field joins the northern latitude field, removing the old
straight water boundaries. Existing nonwater geography is preserved.
3,155 previously selected northern seam cells change as part of the complete
patterns; water pixels that happen to retain the same original tile word are
not inferred to be isolated fragments.

Propose **62 scattered iceberg groups / 440 native ice pieces**, using
32 complete original assemblies in three sizes and varied authored forms.
All new ice lies in the northern icy sea above Y687; the southern taper and
curved crossing bands retain open water. This replaces the earlier proposal's
29-group distribution. Existing natural ice and both shore junctions remain
unchanged; no new enclosing wall or shifted natural shore is introduced.

An attempted reflected-assembly prototype **failed** native inspection: expected
frame 33 loaded as frame 1. The ordinary terrain loader masks to five frame
bits (`objs/chunkter.cc:155`); generic object reflection support is not terrain
reflection support. That prototype stopped at 25 assertions with one failure,
exited normally and was never installed. The unsupported transformation is
removed. The final proposal uses complete original authored orientations and
underlays; no arbitrary bitmap rotation, invented frame or engine workaround.
The earlier report's interpretation of high encoded bits as terrain reflection
must not be relied on. Original encoded template bytes remain preserved.

The existing custom-terrain generator appends **1,932 new templates** while
preserving all 3,475 current templates. The proposal changes 1,738,944 exact
Map00 tiles. Map01's complete grid and all other 291 native payloads remain
unchanged. No owner selection is rounded to chunk boundaries. The problem was
selection/composition logic, not a native inability to create custom chunks.

## Qualification and review handoff

- **468 final native assertions PASS**, zero failures: all 440 new pieces
  physically present on active Map00 at correct XYZ/frame/owner; all ten
  original raft members present; quest flags unchanged; native save/load and
  sixteen distributed new-ice persistence samples.
- **11 structural checks PASS**, including unchanged nonwater terrain, all
  preexisting terrain ice, shore junctions, raft/story locality, shared templates,
  Map01, complete original assemblies and the noninstallable fixture marker.
- All **62 groups have complete terrain-clear rings for a 12×12 footprint**:
  7,216 anchor positions checked. This is a terrain model, not native raft
  collision/navigation certification. Full-height, dynamic and world-wrap
  collision, boarding/story replay and an actual voyage remain NOT TESTED.
- Two independent native-resource outputs reproduce the manifest and all 293
  resource hashes. One final native roofed Map00 export yields 144 verified
  2048-square PNGs and a clean exit.
- All **619 protected owner files retain bytes and timestamps**, including the
  current installed candidate, saves, active gamedat, settings, audio and
  executable. No save conversion or new game is introduced by proposal work.

Private review reuses the existing comparison interface: whole-map previous
proposal/revised comparison; northern panorama; aligned slider with previous
proposal or installed reference; iceberg/clearance highlighting; and coordinate
close-ups of inherited markings, scattered ice, the water transition and the
unchanged raft context. Original/Map00/Map01 remain in the unchanged existing
planner. No editor framework or production engine change.

The retained authorized b7d1b71f7 CLI-only compatibility host and ordinary
executable are unchanged. Fixture setup copies the current same-mod save and
uses native party teleports with eggs disabled; it does not force quest flags,
control the owner desktop or automate a preceding campaign chain. The failed
prototype and final evidence are retained privately; source, findings and the
[curated revised receipt](../validation/wp7-northern-continuity-revision2.json)
are public engineering material. Proprietary imagery/resources and raw saves
remain private.

Recommendation: review the complete revised northern result before any
implementation. Current installed saves retain their existing compatibility;
no future installation or native sailing result is implied. **WP7 open; WP8
held.**

---

## Previous proposal retained as history

The following records the preceding proposal. Counts, distribution and the
reflection interpretation are superseded by the revision above.

# Northern-ocean continuity proposal â€” December 8, 2026

Prepared for owner visual review. **Not approved for implementation and not
installed. WP7 remains open; WP8 sailing remains held.** The installed approved
raft opening remains the baseline, manifest
`2adc4775898a7daaf42804b03639839c23b768524b5935ace114fb48faf1a127`.

The owner observed that original northern water starts at an obvious boundary,
while restored parallel ocean lacks ice and uses a different blue background.
The owner also corrected the suggestion of nonblocking icebergs: the proposal
must preserve ordinary native iceberg obstacles and route around them.

## Proposed result

Extend native icy-water texture across restored northern ocean, using actual
original water patches and their reflection bits. A frame-number contact sheet
is not a spatial water template; an early private render using that arrangement
was rejected internally as too regular. Use original blue-water ripple frames
for a broader, curved transition toward ordinary ocean water. No new artwork,
palette edit, shared-shape change or production engine modification.

Scatter **29 complete native iceberg assemblies /196 terrain ice pieces** in
the far north, with all new iceberg terrain above Y488 (hard placement limit
Y512). Copy the assemblies' original ice/void underlays as well as their visible
terrain objects. These are obstacles under native movement rules, not iceberg
art assigned water movement properties. Surface flecks in the original water
art retain the game's original water behavior.

Leave wide separation between new groups rather than recreating a fence.
Placement excludes retained Map00 objects/triggers with conservative margins,
preserves broad placement-free crossing bands, and checks surrounding baseline
open water. These geometric guards are **not native raft navigation proof**.

The complete proposed Map00 treatment changes1,130,331 exact tiles. Water texture
tapers south of the iceberg placements; it does not add icebergs at the southern
edge of the cold-water band. All preexisting nonwater terrain, natural ice,
both retained shore junctions and the raft/story locality remain unchanged.
All original IFIX/IREG, actors, schedules, eggs and spatial Usecode resources
remain byte-identical. Original boarding1F8/party-approach90D fallback is retained.

The existing conversion grid/append-only terrain method is reused.971 templates
are appended to the current3,475-template pool; no shared template is edited.
Map01's complete grid and the other291 resource payloads remain identical.
The two private fixtures reproduce the same manifest and all293 resource hashes.
The fixture manifest is explicitly noninstallable and carries a DO NOT INSTALL
marker. The installed planner baseline is not advanced.

## Demonstrated evidence and limits

The retained authorized CLI-only compatibility baseline b7d1b71f7 supplies the
existing ordinary executable and Driver. No engine source or binary is changed.
The controlled fixture copies the current same-mod continuation archive, with
party teleports/egg suppression disclosed as setup. No quest flag is forced,
campaign chain automated or owner desktop controlled.

**216 native assertions PASS**, zero failures and normal native shutdown:

- All196 proposed iceberg pieces physically exist on active Map00 at their
  proposed XYZ/frame and owning map.
- All nine original raft sections and the original barge root remain present.
- Quest flags remain unchanged during observations and after native save/load.
- Eight distributed iceberg samples persist after native save/load.

**Ten independent structural checks PASS**, covering the exact two-resource
scope, unchanged template prefix and Map01, preexisting nonwater terrain and
shore junctions, raft locality, complete native iceberg underlays, far-northern
placement, noninstallable status and all nonterrain/Usecode resources.

One final native Map00 roofed export produces144 verified2048-square PNG pieces
with clean exit. Whole-map before/after, aligned comparison with optional
iceberg-location highlighting, and four coordinate-labelled close-ups are
provided privately. Close-ups cover new northeast ice, the western water join,
the southern water fade and the unchanged raft locality. Original/current
Map00/Map01 remain available in the existing planner. No new map editor is built.

**NOT TESTED:** actual raft swimming/barge footprint collision, full-height and
dynamic obstacles, world-wrap routes, boarding/story-chain replay or an actual
voyage. Source review confirms the original raft uses MOVE_SWIM and the native
four-high barge collision path; complete original nonwater/solid underlays are
retained in each new assembly. Physical object presence alone is not accepted
as proof of collision. A successful render is not sailing qualification.

All293 installed payloads still match the accepted installed candidate;
616 other protected existing files retain bytes and timestamps. The owner's
current continuation archive retains its hash. Saves, active gamedat, settings,
audio, installation and executable are untouched. Current saves retain their
existing compatibility; no new game, conversion or replacement archive is
introduced by preparing this proposal. Future installation is not claimed.

Recommendation: review the whole northern-water treatment and complete iceberg
distribution together. Await owner approval or revision before implementation;
then qualify the approved obstacles and native clearance without broadening
WP8. This is not WP7 acceptance. Copyrighted imagery, complete native resources
and raw save fixtures remain private.

Curated evidence: [validation receipt](../validation/wp7-northern-continuity-proposal.json).
Generator: [existing-infrastructure proposal adapter](../tools/preview_northern_continuity.py).
