> December 9 installation update: the owner approved the combined revised water blending and Moonshade correction. The exact reviewed candidate is now [installed and validated](WP7_APPROVED_WATER_BLENDING.md); earlier preview/hold statements below are historical. Saves/settings preserved. WP7 OPEN; WP8 HELD.

> Visual review update, December 8: the owner rejected the rectangular water pattern. The previous runtime checks remain valid but did not certify natural composition. The strict offshore-distance interpretation below is withdrawn after correcting wave-scenery coast classification. See the [natural-water revision and native preview](WP7_NATURAL_WATER_PREVIEW.md). The revision is not installed. WP7 OPEN; WP8 HELD.

# WP7 temperate ocean placement — December 8, 2026

The owner asked to analyze original game data and Exult, then apply the original sparkly-water placement treatment to new open ocean, excluding northern icy water. The installed conventional mod is now updated. WP7 remains OPEN; WP8 remains HELD.

## What the original does

Plain water and rippled/sparkling water are authored terrain, rather than an automatic ocean-depth or weather effect. Original flat shape8/frame8 contains 64 pixels of palette index80. Warm ripple artwork primarily uses shapes19/30 with additional native transition shapes. These retain the same original water TFA bytes [24,0,0]. Spark pixels include palette indices224–231. Exult paints terrain flats in objs/chunkter.cc (render_flats/paint_tile); Game_window::rotatecolours in gamewin.cc cycles 0xe0–0xe7, producing visible animation. It does not decide where to place ripples. Native original two-byte terrain decoding supplies five frame bits; raw source words are copied unchanged, without inventing rotations or animation metadata.

The restoration's initial ocean conversion deliberately used original XY64,2304 as a safe water donor. That donor is plain shape8/frame8. Applying it throughout recovered geography preserved water movement but omitted temperate coastal patterning. Earlier narrow seam restoration left isolated original ripple patches. Northern continuity work addressed the cold water separately.

The original overworld shows broad textured coastal bands and plain farther offshore. We measured preserved original warm-water samples against water-path distance from retained coastline. Counts of ripple (shapes19/30) versus plain8/8, in 16-tile distance bins:

| Distance | Ripple cells | Plain cells |
| --- | ---: | ---: |
| 0–15 | 200477 | 135182 |
| 16–31 | 189471 | 43194 |
| 32–47 | 58709 | 52551 |
| 48–63 | 14841 | 63348 |
| 64–79 | 3763 | 61629 |
| 80–95 | 380 | 55998 |
| 96–111 | 2 | 52100 |

This is evidence for an authored placement tendency, not proof of an exact original procedural formula. Coast distance is a practical reconstruction rule; original native pattern variation is preserved through complete donor arrangements. The replacement does not cover the entire deep sea with sparkles.

## Applied correction

The generator reuses 981 verified pure-water original 16x16 donor arrangements, matching their four-point coast-distance profiles to recovered areas. It selects deterministically among close matches for native variation and applies only eligible individual water tiles. The existing approved ocean-recovery mask identifies newly allocated water even where original resources happened to contain plain water; later recovered plain cells are also eligible. This avoids leaving artificial holes solely because a relocated scene originally had a water underlay. Retained original plain water outside recovery remains intact.

108,009 exact water tiles change across 473 native terrain regions. 79 custom terrain templates are appended; existing shared templates remain byte-identical. 236 donor arrangements are used. All replacements are original blue water flats with exactly the original ocean TFA. No artwork, palette, original shoreline, land, RLE scenery, IFIX/IREG, NPC, schedule, egg, Usecode, Map01 resource or previously approved cap/bank is modified. Only u7map/u7chunks change; the other292 payloads are identical. Whole source tile arrangements retain the original graphical vocabulary; selections are never expanded to terrain-region boundaries.

All Y<900 water remains untouched. Existing cold-water/transition artwork is ineligible, and new treatment stays more than96 water-path tiles from northern ice/cold texture. The first actual changed tile is Y934. The actual ripple extension reaches at most91 water-path tiles from the coast; offshore plain water remains. The earlier icy blending, native icebergs and raft storyline resources are unchanged.

## Verification and installation

Independent generation reproduced all294 payloads and the exact manifest. A complete world-grid comparison proved all other world cells unchanged and the old shared terrain prefix retained. Every changed tile has the original ocean TFA. No new artwork or production engine change was required.

The established stock compatibility host at e1060ecb57790d766d50ab6f94086138ed86e9a5 was reused without engine edits. Native before/candidate checks passed2,225 assertions. 692 representative cells cover every one of224 new native shape/frame combinations and every changed16-tile region. Checks compare active/owning map, native shape/frame, swimming/walking and12x12 raft collision, dungeon lift, ice-dungeon and inside/outside lighting metadata. Save/load, original cliff/bank/dock/cold-water guards and unchanged quest flags pass. This is representative runtime sampling plus exhaustive resource validation, not108,009 separate gameplay observations.

Four normally timed Exult captures show276 changing blue-water pixels outside the party center in the final candidate; the earlier plain-water control had zero. This demonstrates native palette animation. Both roofed/roofless native full-Map00 exports completed (288 images). Native before/after views and the864-image planner were refreshed; original and Map01 imagery reuse is supported by identical resources, shared prefix and original frames. Existing advisory review spans and owner painted selections are preserved.

After installation, the registered mod with no patch override passed another267 assertions, including all224 added water words, native open-water clearance and disposable existing-save save/load. All294 installed hashes match. Of627 protected pre-existing files, only the two authorized terrain payloads and candidate manifest changed; the other624 retain exact bytes and timestamps after tests. A complete rollback backup was retained. Owner saves/current gamedat, settings, descriptor, executable and accepted audio remain untouched. Restart Exult before loading the existing compatible same-mod save. No conversion or new game is required.

Final owner visual acceptance remains pending. No full campaign or sailing qualification is claimed; WP8 stays gated. Native images, game resources and saves remain private. The public [receipt](../validation/wp7-temperate-ocean.json) and tools/extend_temperate_ocean.py record the method and coverage.
