> **Subsequent playtest defect corrected, December 8:** exposed floor rectangles and palette flashing were missed by the earlier bounded checks. See [demonstrated correction and validation](WP7_EXPOSED_ICE_FLOOR_CORRECTION.md). WP7 remains open.

# Approved full-perimeter opening — December 8, 2026

The owner approves implementing and validating the reviewed full-perimeter
proposal, retaining both shore junctions, natural northern ice and the original
raft/story, preserving saves and keeping WP7 open. This satisfies the previous
proposal-only hold for this exact mask. WP8 sailing remains held.

## Exact conventional-resource correction

`apply_wp7_raft_opening.py` consumes the approved mask and original whole-floe
selection, verifies their fingerprints and builds only a fresh private native
candidate. The output terrain bytes must match the already reviewed native
preview. The smaller western/southern alternative is not implemented.

The opening removes 1,840 artificial barrier terrain-ice instances in 195 floe
groups and substitutes 27,754 exact terrain cells, including their solid
underlays. Both retained shore junctions (eight pieces), all 6,371 other inspected
ice instances and all protected natural-land cells remain unchanged. Nonblocking
icy-water texture and native northern shore/island scenery remain.

Only u7map/u7chunks change. The other 291 conventional payloads, including all
IFIX, IREG, initgame, NPC/schedule data and Usecode, remain byte-identical.
Append107 custom templates; preserve the existing3,368-template prefix and
Map01's complete terrain grid. No shared template edit, chunk-boundary expansion,
new artwork, new Usecode, production engine modification or new dependency.

Two independent builds reproduce the same candidate manifest and all293 native
resource files. Thirteen independent structural checks verify the exact mask,
reviewed-render equality, full northern-ice/shore preservation, Map01, the
unchanged boarding locality and all mutable resources.

## Native physical and persistence qualification

The existing Driver is used by `stock_raft_opening_checks.py` on the retained
authorized CLI-only baseline b7d1b71f7 (ancestor dcf7e4f9f). **153 native assertions
PASS**:60 baseline and93 opening checks. Both runs use disposable copies of the
same current-mod save, with party teleports/egg suppression disclosed as setup;
there is no natural quest progression or sailing claim.

Coverage includes24 distributed barrier samples physically present before and
absent after, native8/8 ocean at all replacement samples, all eight retained
junction pieces plus16 other natural-ice samples, the original barge and every
one of its nine ice sections physically present at original XYZ, all356 actor
identities/maps/membership/inventory counts/duties and all quest flags. Native
save/load retains the opening, raft and quest state. The original save archive
is read-only throughout qualification.

The entire ten-part raft, boarding handler1F8 and approach/callback helper90D are
unchanged; original fallback and flag/event behavior are preserved. Terrain in
the boarding locality is unchanged. The dormant NPC245 duty crossing the former
western boundary remains native unused/off-world state, with no activation,
schedule edit or actor relocation. This reuses the prior targeted source review;
it does not reopen comprehensive Usecode or campaign auditing.

## Installation and save contract

After qualification, back up the complete previous mod before replacing the two
approved terrain resources and candidate manifest. Preserve settings, executable,
audio, all existing saves and active gamedat. The installation receipt records
exact hashes, backup and final registered-mod smoke checks. No save conversion,
new save slot or new game is required for this terrain-only opening. Previously
qualified current-mod saves retain the same compatibility scope; unrelated
foreign/old-partition saves are not newly supported.

Native world-map renders and the refreshed existing planner use the exact final
candidate. Original drafts, proposal previews and prior candidates stay local and
preserved. Copyrighted images/resources and raw owner fixtures are not published.

## Limits and next gate

Static12-by-12 clearance evidence from the proposal remains valid because the
terrain is byte-identical to that preview. It establishes a bounded geometric
connection to western outside water, not a complete native height/dynamic
collision sweep, world-wrap route or voyage. No boarding/story chain or sailing
voyage was replayed; original boarding/story inputs and physical assembly are
preserved. No sailing controls or engine rules are implemented. WP7 remains open
for further owner review; WP8 remains gated by explicit WP7 acceptance.

## Installed handoff

All293 installed payloads are verified against manifest
`2adc4775898a7daaf42804b03639839c23b768524b5935ace114fb48faf1a127`.
A complete previous-mod backup is retained. Only the two terrain payloads and
the mod manifest change among619 recorded existing files;616 retain bytes and
timestamps. All original saves, active gamedat, settings, audio and executable
are untouched. Nine registered-installed-mod assertions PASS, including saved
Avatar/quest retention, physical retained shore junctions/raft and save/load.
No new save slot, conversion or new game is needed.

Four complete native exports provide576 verified pieces; the refreshed planner
uses864 original/current native pieces and dataset
`106bcf40eb1fd50cb83aa2496277443b539cea215e873fcf2f51f816d86683e8`.
Old planner bundles and owner drafts remain preserved.
