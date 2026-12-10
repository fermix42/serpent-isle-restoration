> **Subsequent report10 resolution:** the clipped fragment one row above the main iceberg is now corrected. See [completed floe-seam investigation](WP8_ICE_FLOE_SEAM_CORRECTION.md). The pending-clarification account below is historical.

# WP8 owner maritime issue batch — December 9, 2026

Nine demonstrated defects from the ten-report batch are corrected and installed.
One iceberg-edge observation remains open for clarification; it is not marked
fixed. WP7 remains accepted and closed, and WP8 remains open for maritime playtest.
Original reports stay unchanged and private.

## Corrections and systematic coverage

**Water, reports 1, 2 and 6.** The previous treatment stopped at recovered-water
and context boundaries, leaving open steps and strips. Its enclosed-rectangle
audit did not detect those boundaries. The replacement uses one exact Euclidean
coast-distance field across connected temperate ocean, with world-coordinate
shore variation and original native transition flats. All 686,688 changed tiles
retain identical native terrain metadata. Shared templates are immutable; 1,419
custom templates are appended and only 5,259 edited map pointers change.

All northern terrain below Y1400 is unchanged. A smooth water-only join runs
from Y1400 to Y1528. Disconnected water is excluded. The reported southern
white speck was cold-water frame 6/9 at (2060,2513); it is corrected. The whole
southern review found 52 cold-water tiles, but only that one belongs to connected
ocean. The other 51 are preserved.

**Cliff joins, reports 4, 5, 7 and 8.** A full Map00 native render scan found
four matching exposed faces. Three contain an enclosed combination of black
underlay and palette-cycling water; the fourth is an exterior black wedge.
Black-pixel removal alone left blue slivers and was rejected during live-render
review. The final repair completes all 2,556 gap pixels using original cliff
rock, transparent elsewhere. Native roofed and roofless renders confirm zero
remaining black or water pixels in all four repair masks.

Four frames are appended to native mountain shape 195; all original twelve
frames remain exact. Each ordinary IFIX infill footprint sits wholly inside
existing solid mountain geometry. Lift 1 and compensated frame origins preserve
world-pixel alignment and meet the existing roof-cap top at lift 6. Surrounding
native walking/swimming and raft-sized clearance are checked against baseline.
Original structures, records and XYZ remain intact. A separate 27-pixel dark
outline without a blank tile is retained as native shading, not classified as
another missing face.

**Floating mountain, report 9.** All 14,093 elevated mountain IFIX records were
reviewed against connected ocean. Exactly four roof-only records form the
reported suspended assembly. These also stood over water in the original game;
their placement is not attributed to map separation. The decorative remnants
are removed from Map00. The nearby original monster egg and all scripts remain
unchanged. The shapes have no activation handlers, and reviewed literal
candidates refer to coordinates elsewhere. This is supporting source evidence,
not a general proof about arbitrary computed Usecode references.

## Iceberg observation still open

Report 10 is at Avatar (518,614), with the iceberg at (529..540,612..623).
All eight original terrain pieces are physically present. The native artwork
and all northern terrain are unchanged, including the previously repaired cores.
The white platform is the original ice raft, not a temporary diagnostic platform.

Comparison of 9,216 native pixel positions identifies 4,946 ice-body pixels.
Outside the green cursor overlay, no body pixels are missing with a one-native-
pixel allowance for display scaling. Small isolated animated water glints are
excluded from the ice-body component. The comparison accounts for recorded
camera scroll and the screenshot guard-band crop. Separate native renders also
show the complete original assembly.

The owner was asked whether the concern is the straight edge beside the raft
or the area beneath the cursor. That clarification remains pending. This evidence
does not decide whether an original artistic contour should be revised, and the
observation is not closed as a completed fix. Original raft and iceberg graphics,
collision and Usecode remain untouched.

## Validation and installation

The final candidate passed 1,068 native before/after checks and another 1,068
against the registered installed mod. The retained native raft evidence adds
49 lifecycle/collision checks: boarding, steering, physical passengers, retained
ice obstruction, disembarkation, reboarding and persistence. These raft checks
preceded only the final mountain-mask artwork completion; their terrain,
IFIX, Usecode and northern scene resources are identical. Total applicable
native assertions: **2,185 PASS, zero failures**, normal completion throughout.

All 2,048 quest flags and 356 actor identity/map/inventory/duty summaries are
preserved. Disposable continuation copies and egg-disabled entry/parking
teleports are disclosed setup. This is not full campaign or every-tile voyage
qualification. Discarded prototypes and zero-assertion diagnostic sessions are
excluded from final PASS totals. The final recipe independently reproduces the
manifest and all 294 resources.

Only eight payloads change; the other 286, including Map01, Usecode, IREG, NPCs
and schedules, are identical. No production engine changes or mandatory DWD
dependencies are introduced. Current manifest SHA-256:
`695e1a1e1577c3fa1e293697f6e216673dcc0b04641849e655ea38ecd2cc9dfe`.

Both the previous mod and the interim artwork candidate have verified backups.
Of 663 protected existing files, only eight intended resources and the manifest
change; the other 654 retain bytes and timestamps. All fourteen save archives,
twenty report files, current gamedat, executable, F12 workflow, audio settings
and the new borderless display configuration are preserved.

Restart Exult and load an existing same-mod save. No new game or conversion is
required. See the [sanitized validation receipt](../validation/wp8-maritime-issue-batch.json)
for bounded coverage and the remaining clarification. Original assets, native
imagery, saves and raw fixtures remain local/private.
