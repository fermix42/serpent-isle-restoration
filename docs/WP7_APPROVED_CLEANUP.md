# Approved WP7 painted cleanup — December 8, 2026

The owner approves finishing the reviewed cleanup before addressing the northwest
raft enclosure. This supersedes the proposal-only status for the reviewed scope.
WP7 remains open for owner acceptance; WP8 sailing and enclosure work are excluded.

## Result

Recover native ocean in all reviewed black/white background patches and the amber
scene east of Monitor. Preserve the complete enclosed dungeon on Map01, including
its rooms, roofs, perimeter, cave context, contents and trap. The three paint
strokes remain input evidence for one scene, not three independent decisions.
All original XYZ and authentic Map01 terrain are preserved.

The final correction changes 14,151 exact terrain cells and 72 canonical scenery/
trap owners. It appends five custom terrain templates while preserving all 3,363
existing templates byte-for-byte. No chunk rounding or global template edits.
Thirteen of 293 resources change: u7map/u7chunks, five IFIX pairs and initgame.dat.
The other 280 resources, including Usecode, are identical. Map01 pointers and all
their referenced template bytes, all NPCs, inventories, schedules and quest data
are preserved. IFIX original member ordering is retained. The sole IREG change
moves the intact original type6 missile trap to Map01 without changing its bytes.

Native rendering exposed one additional patterned flat at2896,1434 (shape0/frame57)
inside the owner's painted dungeon area. Its water collision classification had
excluded it from the initial visual cleanup mask. Include it in the ocean fill;
do not infer complete visual cleanup from terrain movement properties alone.
The source flat remains untouched on Map01. Final native roofed/interior exports
show no remaining dungeon pieces in Map00. The whole cleared dungeon review
image contains only native ocean pixels.

## Reproduction and evidence

`tools/apply_wp7_geographic_cleanup.py` reuses the existing native resource
primitives, validates the approved proposal/paint/baseline fingerprints and writes
only a fresh private candidate. Two final guarded conversions reproduce the exact
candidate manifest and all293 resource hashes.

Final manifest SHA-256:
`8ae98ecd716d0a51ade8c0bdc96ed18e2067197c368685b413cda0fb62e9c397`.
Unchanged Usecode SHA-256:
`918565e30c869e683d79076b568270225be0a352cb1836ab7b8b7000f1ecdeb5`.

The existing unified CLI's new `stock_geographic_cleanup_checks.py` adapter runs
on the retained baseline `b7d1b71f7`, descending from authorized `dcf7e4f9f` without
Restoration production behavior. No engine change or new test framework.
**101 focused checks PASS**: one private-copy structural check and100 engine
assertions, including all37 moved IFIX/IREG objects physically absent on Map00 and
present exactly once at original XYZ/frame/lift on Map01, all ten paint locations'
native ocean/collision and save/load, the final patterned-flat correction,356 NPC
identities/maps/membership/inventory counts/duties and all quest flags. Teleports
are disclosed disposable fixture setup with egg activation suppressed; they are
not natural campaign progression. Twelve independent resource/preservation checks
and six final named-continuation checks also pass. Do not add overlapping retained
runs to these totals as independent campaign coverage.

Four complete native buildmap exports provide576 verified2048px pieces; the
existing planner is refreshed with864 verified original/current pieces, roofed
and interior layers, against this exact candidate. The old planner, original
paint/export and prior proposal/failed evidence are preserved. The new baseline
has a separate browser-storage identity, so prior paint is not silently reapplied.

Earlier evidence is retained: the first collision assertion incorrectly expected
water to be walkable by the Avatar and was corrected to compare native ocean
collision; a subsequent actual native render identified the patterned flat and
prompted the final correction. Successful dispatch or dialogue is not treated as
physical scene proof.

## Existing saves and limits

Terrain and IFIX corrections apply through ordinary mod resources. Existing saves
serialize the missile trap's old IREG owner, so installing initgame alone cannot
correct that saved instance. Prepare a same-mod continuation copy which changes
only u7ireg47/map01/u7ireg47 to transfer that exact original record; refuse ambiguous
or modified trap identities. Original archives and active gamedat remain untouched.
Native load/save/reload validates the new copy and preserves Avatar/inventory,
all356 actors/duties and all quest flags. No new game is required. Foreign or older
incompatible saves are not newly supported; other historical archives need the
same explicit copy upgrade to obtain the trap correction.

The installed mod is updated only after a complete previous-mod backup and exact
resource verification. A new continuation slot is added, never an existing save
overwrite. The installation receipt records final paths and source protection.

Missile flight/damage timing and full campaign replay are not newly certified;
native egg type, data, trigger/probability and XYZ are unchanged, and physical
ownership/persistence are verified. Official-executable/manual acceptance remains
a separate gate. No production engine changes, new native Usecode, settings/audio
changes, ice removal, sailing implementation, release or default-branch merge.

## Installed handoff

The verified consolidated mod is installed with all293 payload hashes checked.
The complete previous mod is backed up. Only the thirteen approved payloads and
its manifest change among the protected existing files;602 other recorded files
retain bytes/timestamps. All original archives, active gamedat, settings, audio
and executable are unchanged. A new native continuation is available in slot13.
Load that copy to receive the saved missile-trap ownership correction; using
Continue on the untouched old active world does not migrate its saved egg.
No new game is required. Six additional registered-installed-mod load/save and
physical-trap assertions PASS in a fresh CLI run.

The refreshed planner uses the installed manifest above, dataset
`8cc958fe290e07cf455351909ff499b6a7ecfc82083e70863bf2bd1c7a0a17df`.
Original drafts remain preserved under their old baseline identity.
