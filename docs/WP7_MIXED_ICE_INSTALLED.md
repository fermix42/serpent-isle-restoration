> **Subsequent playtest defect corrected, December 8:** exposed floor rectangles and palette flashing were missed by the earlier bounded checks. See [demonstrated correction and validation](WP7_EXPOSED_ICE_FLOOR_CORRECTION.md). WP7 remains open.

# Approved mixed northern ocean installed — December 8, 2026

The owner approves the reviewed mixed original/rotated northern-ocean result.
The exact reviewed payload is installed, with a verified complete previous-mod
backup. **WP7 remains open; WP8 remains held.** This is approval of the current
geographic correction, not full WP7 acceptance or a public asset release.

**Restart Exult, then load the existing compatible save.** The restart loads the
new sprite archive rather than retaining the previous graphics cache. No new
game, conversion or replacement save slot is required for the validated current
continuation. Original save archives and active gamedat are untouched.

The installation contains 41 original-form groups and 21 approved rotations,
seven of each angle, retaining 62 groups overall. Natural northern ice, both
shore junctions and the original raft/story locality remain intact. The approved
water blend and inherited-marking correction are retained.

Reviewed manifest:
`abb58ba3279713551bf8f4f7a3763eb041fc3fffa234f41f5485490428f7d360`.
Approved installed manifest:
`1f6f04575b948f0de3fb8bc958d1c0be55aa5957b4420212dba1a6d928d402bf`.
Only approval/stage metadata changes between these manifests; **all 294 native
payload hashes reproduce the reviewed candidate**. Release readiness remains
false; no full campaign or official-executable certification is implied.

All 294 installed resources are verified after copying. Changed resources are
u7map/u7chunks, 14 IFIX files and the new sparse iceberg graphics overlay.
Original IFIX records, all prior terrain templates, Map01 and other 277 existing
payloads remain identical. No Usecode, NPC/schedule, IREG, initgame, configuration,
audio or executable change. The previous mod and its descriptor are backed up;
known-file rollback is prepared and no recursive deletion is used.

Retained qualification: **8,229 native assertions and 17 structural checks pass**,
including exact swim/walk footprints, native 12×12/four-high clearance and
blocking, native static-piece presence, quest/actor preservation and save/load.
See the [qualified proposal](WP7_MIXED_ROTATED_ICE_PROPOSAL.md).

**322 additional registered-installed-mod assertions PASS** with normal exit.
The existing Driver launches the registered sirnative01 mod, without a patch
override, in a fresh marked disposable run. It loads a private copy of the
current continuation, verifies all 84 rotated pieces, raft blocking across all
21 rotated groups, full cell masks for the three rotation types, all ten raft
members, quest flags and native save/load persistence. The isolated save path is
asserted before copying any test archive. No owner desktop control or normal
visible game session is launched.

Of 621 protected existing files, exactly 17 approved existing mod files change;
the other **604 retain bytes and timestamps**. The new sparse graphics payload
and two installation notes are added. All original saves, current gamedat,
settings, audio, executable, mod descriptor and unrelated installed content are
preserved. No optional-content reinstall or new dependency.

Four fresh native exports produce **576 verified PNGs** with clean exits. The
existing planner is refreshed against the installed manifest with **864 verified
original/current images**, roofed and roofless views, an exact-tile dataset and
62 added advisory masks for the newly installed iceberg groups. These masks do
not expand or round paint. Planner application code is unchanged; earlier
bundles/selections remain preserved. Native captures are independent snapshots;
full PNG byte identity across runs is not asserted.

Native data, imagery, backup locations and raw save fixtures remain private.
Public engineering source/report/receipts contain no extracted asset payload.
Actual boarding, full raft-story replay, controls/pathfinding and world-wrap
voyages remain later qualification. **WP8 is not started by this installation.**

[Installed validation receipt](../validation/wp7-mixed-ice-installed.json).
