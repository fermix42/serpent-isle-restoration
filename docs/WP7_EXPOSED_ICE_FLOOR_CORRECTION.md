> **Follow-up full-map audit:** this earlier corridor/placement pass did not reach the black strips at Y832–833. See [whole-Map00 black-gap coverage and correction](WP7_FULL_MAP_BLACK_GAP_AUDIT.md).

# Exposed ice-floor correction â€” December 8, 2026

The owner's normal playtest demonstrated square and rectangular ocean remnants,
including a flashing square. They are genuine mod defects, reproduced at the three
reported Map00 locations. The correction is installed. **WP7 stays OPEN; WP8 stays HELD.**
Restart Exult and load the existing compatible save. No new game or conversion is needed.

## Demonstrated causes

At (1758,376), the new original-form iceberg donor rectangle copied unrelated
snow and floor cells outside the complete iceberg artwork. One exposed native
shape12/frame0 cell consists of 64 pixels of palette index226. Normal engine palette
rotation includes indices224â€“231 (`gamewin.cc`, native color rotation), so the
square visibly flashes without any object-frame change. Four real-time renderer
captures reproduce its RGB changing from (178,214,242) to (113,174,230) to white.
The nearby ordinary snow square stays pale. Approved rotated sprite pixels and
frame addressing are unchanged and are not the source of this failure.

At (652,806) and (529,760), the former artificial barrier cleanup left floor
fragments. Its shape filter cleared3/11/12 beneath selected iceberg render bounds,
but mixed terrain included snow/land floor shapes16/25/31; nearby underlay cells
also survived outside the old search bounds. The result was exposed floor
rectangles and unnecessary nonwater collision in the approved ocean.

The previous 8,229 blocking/presence assertions and 17 structural checks did not
verify that every exposed flat was visually appropriate, or exercise palette
cycling at these locations. The earlier receipts remain bounded historical evidence;
they do not establish full visual acceptance. This report corrects that gap.

## Correction and coverage

`tools/preview_exposed_ice_floors.py` produces a deterministic private exact-tile
correction candidate. The former barrier's graphic bounds plus an8-tile search
margin and all41 original-form placement envelopes define search areas, not
chunk-rounded edits. Only exposed nonwater flat-floor cells are eligible.
Surviving ice graphic bounding tiles, all21 rotated8Ã—8 bodies, the raft/story guard
and nonterrain object footprints are protected. Connected large land or protected
object/story components are skipped and reported for clarification. None occurred.
The resulting2077 exact edits comprise1894 old-barrier and183 new-donor cells;
shapes31:814,11:484,16:592,25:140,12:47 become locally matched native water.
All62 retained iceberg groups stay in place. The two shore junctions and all
retained original iceberg anchors/artwork remain unchanged.

The original northern proposal generator now copies donor floor cells only within
the selected assembly's actual native graphic bounds. Search envelopes no longer
confer ownership of unrelated floor tiles. The post-conversion floor reconciliation
also handles the inherited old-barrier remnants; changing only the new donors
would not have fixed the two western sites.

Only Map00 `u7map` and append-only `u7chunks` change.70 custom templates are appended;
the complete previous shared template pool remains byte-identical. The other292
payloads, including sparse graphics, IFIX/IREG, Usecode, NPCs, schedules, eggs,
Map01 and initgame are byte-identical. No production engine code is changed.

## Demonstrated validation and preservation

- Two independent conversions reproduce all294 payload hashes exactly.
- 2077 corrected cells pass actual native swimming-collision queries.
- 246 assertions pass through the registered installed mod with no patch override:
 corrected water, original-form/rotated physical pieces, all10 original raft pieces,
 quest flags, disposable save/load and corrected-water persistence.
- Four real-time renderer captures before and after at each of the three sites,
 plus post-save/load captures, show the rectangles and flashing square removed.
- The complete previous mod is backed up.624 pre-existing files were tracked;
 only the two terrain resources and installed manifest change.621 other files
 retain bytes and timestamps, including all owner saves, active gamedat, settings,
 audio and executable. The backup and local receipts remain private.
- The planner uses the corrected installed baseline and288 fresh native Map00
 images. Original-map and Map01 images are retained with resource proof: Map01
 resources are unchanged and every Map01 terrain pointer references the identical
 previous shared-template prefix. All864 imagery pieces remain hash-verified.
 Painting coordinates, advisory groups, prior selections and application code
 are unchanged. Use the refreshed bundle, not the historical mixed-ice baseline.

The [machine-readable receipt](../validation/wp7-exposed-ice-floor-correction.json)
records counts, exact candidate hashes, preservation and limits. Private before/after
native captures and current planner are in the local investigation artifacts;
proprietary art, raw world records and save fixtures are not published.

This is a focused correction to the approved cleanup, not whole-world visual
acceptance, full campaign progress or a raft voyage. Controlled disposable fixtures
copy the existing same-mod save and use native teleports with eggs disabled. No
quest flags are assigned. Official-executable owner acceptance and WP8 sailing
remain separate gates.
