> December 8 update: owner approved implementation. This review is now installed and validated in the [combined batch](WP7_APPROVED_GEOGRAPHY_BATCH.md). Earlier hold/proposal statements below are historical. WP7 OPEN; WP8 HELD.

# Icy outer cliff and connected bank — held review proposal, December 8, 2026

The exposed black rectangle near Map00 (1999,1014) has been researched against
original terrain, both current map allocations, native artwork, existing object/
NPC inventories and the actual engine. **This is a preview only. Nothing is
installed. WP7 remains OPEN and WP8 remains HELD.**

## Research finding and upper boundary

This case differs from the separately accepted southern cap. The original and
installed maps both contain a 960-tile black field at X1980–1999,Y976–1023. The
native snowy outer faces (shape168, frames6/7) stop at (1987,975), while the
existing mountain-top assembly continues beside the field. The proposed edit
therefore completes inherited exterior scenery; it does not retrieve another
canonical piece from Map01.

Inspection expanded across the upper/right boundary, including the original
mountain wall above the retained structure. Following the owner's observation
about that wall, the upper black space is preserved behind its existing boundary.
Three original solid-void samples, three native mountain samples and three
outside-ocean controls retain their native collision masks. World geometry and
existing valid artwork outside the edit remain unchanged. No upper interior
void or traversable northern snowfield is converted into a new coast.

## Owner-selected version and bottom correction

The owner selected the complete upper/middle assembly as the closest solution
and rejected the inward curve that left a water channel. The revised preview
keeps that selected upper and middle exactly intact. Only the 128 bottom tiles at
X1992–1999,Y1008–1023 differ from that selection: the detached floe pocket is
replaced by a solid icy bank meeting the lower cliff. No new whole-water tile
separates the mountain and the existing shore. All 576 bank tiles remain connected
nonwater land; the mountain wall is a continuous 192-tile native barrier.

The composition extends 12 ordinary native snowy mountain faces using complete
nearby assemblies from the same coast. Ground textures are original native snow.
Six appended indexed shore frames make only a small seaward rounding of the
last column in the bottom section, at most six pixels; the whole tile remains
land for normal native collision. They select unchanged original snow/water
pixels without filtering. Every original flat12 frame0–5 stays byte-identical;
its total frame count is 12, preserving the previous bit5/reflection mode. All 64
original/approved iceberg frames and every other sparse shape entry stay intact.
No isolated floes or new iceberg obstacles are added to the ocean.

Relative to the installed baseline, exactly 768 tiles change at X1984–1999,
Y976–1023. One deterministic custom terrain template is appended. Existing shared
templates, canonical objects, NPCs, schedules, eggs, Usecode and Map01 terrain/
objects are retained. Three resources change: u7map,u7chunks and the sparse
shapes archive; 291 others are byte-identical. Map01 references only the unchanged
original flat12 frames. No original object footprint or NPC/schedule anchor
intersects the edited tiles. No production engine modification is involved.

## Demonstrated evidence and hold

Two independent conversions reproduce all 294 payload hashes. The existing
unified CLI passes 4 before and 995 proposal assertions with zero failures. All
768 edited cells report the expected real native terrain/frame and swim/walk
collision on active Map00. All 12 mountain objects are physically present. The
full cliff barrier, new bank frames and representative shore cells persist after
disposable save/load. Nearby NPC state/duties and quest flags are preserved.
No flags were assigned and no quest chain or voyage was automated.

Fresh roofed and roofless native exports provide 288 pieces. The bank has zero
black pixels in both layers; the normal roofed exterior has no fully black gap
tiles. Two black tiles in roofless mode remain behind the unchanged lower
mountain-top edge, west of the physical bank/wall. They are retained interior
void, not a restored ocean channel. Same-camera live native before/after and
post-save/load captures are retained privately.

The installed manifest and all 294 payloads remain unchanged. 622 other protected
pre-existing files retain bytes and timestamps, including owner saves, active
gamedat, settings, audio and executable. No current planner baseline or owner
painted selection is changed. The private review includes the selected-versus-
revised bottom, original-versus-proposed coast and expanded upper context.

The [receipt](../validation/wp7-ice-cliff-review.json) records exact hashes, bounds,
counts and limits. The [held correction queue](../inventory/wp7-held-geographic-corrections.json)
records the southern cap as owner-accepted but explicitly held, and this bottom
revision as awaiting visual review. These are independent review layers over the
same installed baseline; future batch implementation must compose them together,
not overwrite one candidate with another. The owner's installation hold remains
in force until explicitly released. Artwork, native resources and raw fixtures
remain private; this is not a release or general coastline/sailing acceptance.
