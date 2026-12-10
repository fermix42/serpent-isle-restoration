# WP8 report 10 — clipped floe above the iceberg

The owner clarified that report 10 concerns the small ice fragment above the
main iceberg, at Map00 tile (533,611). This correction is installed. All ten
reports in the maritime batch now have demonstrated corrections. WP7 remains
accepted and closed; WP8 remains open for maritime playtest.

The earlier comparison inspected the main iceberg at Y612..623 and missed the
fragment one row above it. Its physical-presence observations were valid for
that body, but did not resolve the owner's actual report. The old scope and
pending clarification are superseded by this investigation.

## Cause and correction

The northern water treatment copies native multi-tile texture arrangements and
preserves separate iceberg-floor masks. At their joins, a background ice-floe
tile can lose its neighboring continuation. The reported fragment is native
shape3/frame21 immediately above a preserved floor tile; its bottom edge ends
abruptly at a tile boundary. It is separate from the solid iceberg scenery.

The correction replaces damaged background-floe fragments with complete original
cold-water flecks/glints, using two native shape6 frames whose ice artwork does
not touch their tile edges. It does not extend decorative texture across the
protected physical iceberg floors. No sprite graphics or original objects move.

The native-render audit reads all 144 Map00 image pieces at full resolution,
including map-edge and wraparound neighbors. It detects at least four consecutive
visible ice pixels cut short across an ocean-texture tile boundary, checking that
the source is the background flat rather than overlying scenery. Connected
texture parts are reconciled together; successive native exports confirm the
repair does not leave a neighboring half behind.

The final full-map scan has **zero remaining matches**. This is coverage of the
demonstrated long, straight texture cutoff, not a claim that every artistic
contour or one-pixel glint in the world has been redesigned.

In total 4,660 exact water cells change. More than 350,000 coarse cold-water
texture cells remain intact. All edited tiles retain identical native TFA bytes,
including water, solid, height, class and footprint metadata. Original solid
icebergs, their restored cores, the raft and its storyline remain unchanged.

Only `u7map` and `u7chunks` change. The shared terrain prefix is immutable;
350 templates are appended and only 1,971 edited map pointers change. The other
292 resources are identical, including graphics, IFIX, IREG, Usecode, actors,
schedules and Map01. The northern generator now explicitly requires this terminal
native-render seam qualification after all donor/floor-mask edits.

## Validation and preservation

The exact final candidate passed 1,654 native before/after checks. Another 1,654
passed against the registered installed mod: **3,308 PASS, zero failures**, with
normal completion. Checks cover stratified edited cells, all changed border
cells, native swim/walk/raft-footprint collision, the original eight iceberg
pieces, all nine raft sections, all 2,048 quest flags, 356 actor summaries and
native save/load persistence. The reported area was inspected in actual native
runtime images and before/after map crops.

Scene entry and distant party parking are disclosed egg-disabled setup in
disposable same-mod save copies. They are not a campaign or voyage claim.
The original file records and raw images remain private. Every generation pass
independently reproduces its manifest and all 294 resources.

Installed manifest SHA-256:
`2fcff7181b024800a22d8fae572f9df4330cdc40d2502e042810a6be000d34d0`.
A verified full backup retains the previous complete-face candidate. Only two
resources and the manifest change among 663 protected files; the other 660 retain
their bytes and timestamps. All fourteen save archives, twenty report files,
current gamedat, executable, F12 workflow, audio settings and borderless display
configuration are preserved. No engine change or mandatory DWD dependency is
introduced.

Restart Exult and load an existing same-mod save. No new game or conversion is
required. See the [validation receipt](../validation/wp8-ice-floe-seam-correction.json).
