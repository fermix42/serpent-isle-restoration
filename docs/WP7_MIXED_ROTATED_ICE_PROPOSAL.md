> **Subsequent owner approval:** this exact payload is [installed and verified](WP7_MIXED_ICE_INSTALLED.md). Proposal-only statements below record the preceding review stage. WP7 stays open; WP8 held.

# Mixed original and rotated northern ice — December 8, 2026

The owner approves the three original-pixel rotation examples for mixing into
the northern-ocean proposal, requests verification of their blocking footprints
and an updated map before installation. **This is a private review candidate,
not an installed update. WP7 remains open; WP8 remains held.**

## Proposed mix and conventional resources

Keep 62 proposed groups: 41 original-form assemblies and 21 rotated assemblies,
seven each at 90°, 180° and 270°. The rotations replace selected proposed groups
rather than increasing group density. Existing natural ice, both shore junctions,
raft/story locality, original nonselected geography and the liked water field
remain intact. Only the selected 21 proposed group rectangles change terrain.

The guarded existing converter restores the exact pre-placement water field
inside each selected rectangle, places the approved eight-tile-square rotation
at its center and rotates the original ground classification with the artwork.
Original terrain-RLE anchor ground is represented by native solid flat48;
ordinary native IFIX renders the approved graphics above it. Other ground cells
retain their original water/land classification under the same permutation.
This separates the painted silhouette from exact collision rather than making
the whole bounding rectangle solid or inferring collision from image colors.

Native terrain carries five frame bits, but **original-format IFIX carries six**.
Use actual new frames26–31 and58–63 on the existing ice shape234. All 26 original
frame payloads0–25 remain byte-identical. Materialize the original native virtual
reflection images at32–57, preserving them rather than replacing valid old
graphics. The resulting64-frame shape uses Exult's existing literal-frame
handling. Shape numbers, original Usecode handler/name, TFA, dimensions, weights,
animation data and supplemental metadata files are unchanged. No engine or
Usecode workaround is required for the mod.

The sparse graphics FLEX has exactly one populated entry: modified ice shape234,
71,447 bytes including its directory. All other shapes fall back to the player's
original archive. This is not a full shapes.vga distribution. The modified ice
entry includes its preserved original frames; a release wanting no original
pixel payload can reconstruct the overlay locally from the player's assets and
the transformation recipe. No graphics or native payload is publicly released
by this work; original/derived graphics and raw fixtures remain private.

Only u7map/u7chunks and 14 existing IFIX files change, plus the sparse graphics
file. Every original IFIX member's record prefix is preserved; exactly84 static
records are appended. All277 other existing payloads, including IREG, initgame,
NPC/schedule data, Usecode and Map01, remain byte-identical. All5,407 prior shared
templates remain intact; append42 templates, total5,449. No chunk rounding or
shared-template edit. Three outputs reproduce the same manifest and all294
payload hashes; the final guarded generator reproduces the tested bytes.

## Native blocking qualification

**8,229 native assertions PASS**, zero failures: three before-reference checks
and8,226 mixed-candidate checks. Both sessions exit normally; final completion
is explicitly recorded. Use the existing unified Driver and authorized
compatibility baseline b7d1b71f7 with a23-line CLI-only collision observation
addition, committed as e1060ecb5; matching public adapter/docs3fb6e62ce. The
ordinary Release/x64 executable, existing output/object tree and native collision
implementation are used. No production engine behavior or installed executable
changes; no duplicate engine build or gameplay framework.

- Capture three retained original assemblies' native MOVE_SWIM and MOVE_WALK
  results before the art patch. All original references remain unchanged after.
- Every one of1,344 rotated footprint cells matches the rotated original native
  swim **and** walk result. No excess or missing blocked cells.
- All84 rotated static pieces exist exactly once on active Map00 at correct
  XYZ/frame. All272 remaining original-form pieces retain physical presence
  and swim blocking.
- Native12×12, four-high MOVE_SWIM footprints are blocked across all21 rotated
  groups. **6,212 native clearance anchors around all62 groups pass**, with zero
  rise/drop. This includes native object/height collision, not just terrain art.
- All356 original actor maps, membership, inventory counts and duties match
  the unmodified proposal. All quest flags remain unchanged; all ten original
  raft members remain physically present.
- Native save/load retains all84 new pieces/frames and quest flags. Full
  64-cell blocking masks for each of the three variants are checked again.

The fixture copies the current same-mod continuation archive; native party
teleports with eggs disabled are disclosed setup, not quest progression. No
quest flags are forced. Queries run only on already-loaded active Map00;
missing owning regions are prepared through normal native entry. The observer
is parked outside every tested footprint. No owner desktop control.

Incomplete setup prototypes are retained and excluded from PASS totals: an
unloaded superchunk edge returned null; a nearby observer correctly blocked a
larger clearance footprint; an out-of-range observer staging coordinate was
refused. Owning-map entry and bounded distant observer staging resolve these
fixture issues. Initial local build PDB/dependency failures are retained; the
same normal build succeeds with /Z7, resolved existing dependency paths and
matching Hostx64 tools. No gameplay workaround was added for any of these.

## Preservation and handoff

**17 structural checks PASS.** All619 protected owner files retain bytes and
timestamps. The installed manifest remains
`2adc4775898a7daaf42804b03639839c23b768524b5935ace114fb48faf1a127`.
No original saves, current gamedat, settings, audio, installation or executable
are edited. The source continuation archive remains unchanged; no new installed
save slot, conversion or new game is introduced by this proposal work.

A final native roofed Map00 export provides144 verified2048-square PNGs with
clean exit. Private review includes the whole-map and northern panorama,
previous-proposal comparison, color-coded group locations, and in-world
close-ups of each rotation. Existing original/Map00/Map01 planner baseline is
unchanged. The candidate is explicitly noninstallable and marked DO NOT INSTALL.

Native static placement/height collision, clear routes around the groups and
save/load persistence are demonstrated. Actual boarding, native controls and
pathfinding, a world-wrap voyage, full raft story replay and campaign-wide or
official-executable release certification remain NOT TESTED. These are later
gates, not results inferred from collision queries or clean process exit.

Recommendation: review the complete mixed map before authorizing installation.
**WP7 stays open; WP8 stays held.**

[Curated receipt](../validation/wp7-mixed-rotated-ice-proposal.json) ·
[Guarded converter](../tools/mix_rotated_northern_ice.py).
