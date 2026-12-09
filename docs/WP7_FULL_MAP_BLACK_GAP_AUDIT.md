> **Subsequent silhouette finding:** the southern water-fill correction removed black pixels but left the original cliff profile incomplete. A [native cap restoration is prepared for review](WP7_CLIFF_PROFILE_REVIEW.md), not installed. The earlier black-pixel/collision results are bounded and do not establish complete coastline appearance.

# Full Map00 black-gap audit — December 8, 2026

The preceding floor-remnant correction was limited to the former barrier corridor
and new iceberg placements. **It did not scan the entire map for black spots.**
The owner's report at Map00 (797,838) demonstrated a missed black strip. This
follow-up scans the whole restored overworld, corrects demonstrated defects and
keeps native scene-edge questions visible. **WP7 OPEN; WP8 HELD.**

## Whole-map coverage and findings

All 9,437,184 Map00 tiles were examined. Native original, previously installed and
corrected roofed/roofless atlases each provide 288 full 2048×2048 images: 603,979,776
pixels per layer. `tools/audit_native_black_tiles.ps1` reads indexed native PNGs
and counts actual RGB-black pixels in every 8×8 world tile, with no screen sampling.
The terrain pass resolves sparse patched shapes over original graphics, examines
black/transparent floor components and validates all 7,429 distinct encoded terrain
words against actual native frame counts. No invalid terrain-frame references occur.

The previous world contained 960 raw black/transparent-floor components, 750,637
tiles overall, mostly hidden under artwork or belonging to retained original
interiors/scene voids. A raw black floor is not alone proof of a visible defect.
Actual native black pixels and terrain-connected ocean adjacency narrow this to
nine scene-edge cases. That adjacency is a search aid, not navigation qualification.

Three small northern strips total 78 tiles: X673–681,770–798 and815, each at
Y832–833. They use original shape48/frame5, a black flat. They lie outside the
previous selected-ice search bounds and survived both earlier cleanup passes.
Although also present in original terrain/rendering, they are exposed artifacts
in the now-approved open raft ocean and are corrected to locally matched water.

The global comparison also identifies six newly exposed void-floor cells beside
the cliff near (1983,2557). A native mountain piece at (1987,2559), shape195/frame2,
was allocated to Map01; its graphic previously covered these Map00 floor48/frame4
cells. Frame4 is transparent, leaving black where that graphic no longer paints.
The complete relocated piece and retained cliff pieces stay at their approved
owners/coordinates. Water replaces only the six exposed floor cells. Native
swimming AND walking collision remains identical at all six: retained mountain
pieces continue to block the cliff. No proxy actor or duplicate cliff object is added.

Five other cases match the original scene edges and are preserved, flagged for
geographic review: (1999,1014), (830,1180), (2110,1247), (2030,1288), (1428,2013).
They include ice-cliff/interior voids, cliff details and wall/dock boundaries.
Their exact 80 ocean-edge review tiles are advisory overlays in the refreshed
planner; they do not expand or override painted intent. Original scene darkness
is not automatically cleared, and no new geographic decision is inferred.

## Correction and demonstrated checks

`tools/preview_black_ocean_cleanup.py` consumes a hash-guarded exact-cell ledger
and verified candidate in a fresh private output. Only 84 cells change: 78 northern
black floors and six southern void floors. Five deterministic custom templates are
appended; all previous shared templates remain byte-identical. Map01 and the other
292 payloads, including graphics, IFIX/IREG, NPCs, eggs, schedules and Usecode,
are unchanged. Two independent conversions reproduce all 294 payload hashes.

The existing unified CLI uses disposable copies of the current same-mod save,
native teleports with eggs disabled and no quest-flag assignments. Before 85 and
candidate 169 assertions pass. The registered installed mod, without a patch
override, passes 414 assertions covering the corrections, native cliff blocking,
prior floor corrections, retained iceberg pieces, original raft, quest flags and
save/load persistence. Live before/after and post-save/load captures reproduce
the four corrected locations. These are mechanism/appearance tests, not a voyage.

A repeated full-map native scan verifies all 78 strip tiles contain zero black
pixels in both layers. Corrected cliff cells contain no more black than in the
original layers. Across the whole map, newly entirely black tiles visible in BOTH
layers relative to original decrease from one to zero. This does not declare all
original dark interiors or scene edges defective, nor qualify every visual feature.

## Installed candidate and preservation

The correction is installed with a complete prior-mod backup. 625 existing files
were tracked: only u7map, u7chunks and the installed manifest change; 622 others
retain bytes and timestamps, including every owner save, current gamedat, settings,
audio and executable. No new game, save conversion or replacement owner save slot
is required. Restart Exult before loading the existing compatible save.

The planner has 288 fresh corrected Map00 images, the original atlas and retained
Map01 imagery backed by unchanged resources and shared-template-prefix proof.
All 864 imagery pieces are hash-verified. Five original scene-edge review overlays
are added; application behavior and existing painted selections are unchanged.
Native graphics, world records, exact raw ledgers, saves and image review galleries
stay private. No production engine changes are involved.

See the [validation receipt](../validation/wp7-full-map-black-gap-audit.json) for
candidate hashes, totals, review cases and limits. This is complete for the stated
Map00 black-gap audit, not general whole-world visual acceptance, a renewed script
audit, full campaign automation or WP8 sailing acceptance.
