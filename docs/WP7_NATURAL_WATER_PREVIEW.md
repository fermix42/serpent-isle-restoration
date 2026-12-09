> December 9 installation update: the owner approved the combined revised water blending and Moonshade correction. The exact reviewed candidate is now [installed and validated](WP7_APPROVED_WATER_BLENDING.md); earlier preview/hold statements below are historical. Saves/settings preserved. WP7 OPEN; WP8 HELD.

> December 9 follow-up: the owner identified detached water strips south/southeast of Moonshade. The [local Moonshade join revision](WP7_MOONSHADE_WATER_REVIEW.md) fixes that editing-boundary remnant while preserving the previous preview elsewhere. Both remain review-only; nothing new installed.

# WP7 natural water revision - December 8, 2026

The owner rejected the installed temperate-water pattern because it retained a perfect square. The source-placement method was physically qualified but visually inadequate. A revised native Exult preview is ready. **Not installed; owner visual review is required. WP7 OPEN; WP8 HELD.** The installed mod, planner baseline, saves and settings remain unchanged.

## Demonstrated defect and corrected diagnosis

The reported flat-water hole is exactly X544-559/Y1648-1663: a16x16-tile rectangle inside the ripple pattern. The source-art scan finds16 large rectangular plain holes and33 large isolated rectangular texture patches touching the preceding/revised warm-water treatment. This is a family of visual failures, not one missed tile.

The previous method selected whole16x16 native donor arrangements using a few distance samples. It applied individual output tiles, so selections were technically exact, but the donor contents and donor choice were still rectangular. Copying authentic source arrangements and passing native physics tests did not establish natural visual composition. I noticed the square gaps during review and incorrectly accepted that result before installation.

A second defect in the placement model treated every nonwater terrain anchor as coastline. Original shapes985/1008 are named waves; shapes613/918 are surf. They are water scenery rather than landmasses, regardless of their original collision flags. Treating them as shore creates false calm-water pockets and biases distance measurements. The revision uses the existing natural-material inventory and native mountain footprints to identify coast, while preserving all scenery and its collision behavior.

The preceding report's assertion that original ripples are almost absent beyond96 tiles used that flawed coast proxy. That numerical interpretation is withdrawn. Recomputed preserved-original samples against natural shore still show stronger near-coast texture, but also substantial variation farther offshore. For example, the corrected96-111 tile bin contains17,199 ripple cells and45,555 plain cells. The original art was authored; neither report establishes an exact procedural original distance rule. The preview's continuous taper remains a visual reconstruction for owner judgment.

## Revised method and scope

The existing generator now evaluates a continuous world-coordinate coastal field with curved, smoothly varying transitions. It uses the native full-ripple arrangement and original blue transition flats, choosing pixel-matched original artwork for intermediate strength. It makes no16x16 geographic on/off decision and does not copy donor holes. No new graphics, palettes or production engine changes are introduced.

The water-only join extends up to32 tiles into adjacent warm water so recovered and retained areas meet without a hard selection outline. The preview changes853,815 exact warm-water tiles, including671,892 adjoining-water context cells, and appends2,108 immutable custom terrain templates. These are texture changes; all original land, shoreline/surf scenery, structures and stateful records stay in place. The broad adjoining-water treatment is visible in the whole-map comparison for review before any installation.

Eligibility is restricted to the ocean component, excluding disconnected inland pools and natural land/mountain footprints. Northern water atY<900, the original cold-water artwork, the dark northern water flat and1,735,109 traced northern water/blend tiles are preserved. A96-tile cold-water exclusion is an editing guard, not an assertion about the original warm-water placement rule. Raft/story scripts, all NPCs/schedules/eggs, IFIX/IREG, Map01 and the approved cliff/bank/end-cap corrections are unchanged. Only u7map/u7chunks differ; the other292 payloads and all existing terrain-template bytes remain identical.

## Evidence and limits

The independent source-pixel geometry audit detects enclosed plain holes or textured islands at least8 tiles in both dimensions, fully rectangular and bounded by the opposite warm-water texture. It finds49 in the installed treatment and zero in the revised affected water. It classifies actual native flat pixels rather than template IDs. This targeted check catches the reported failure; it does not replace owner visual acceptance or certify that every contour is artistically ideal.

Independent generation reproduces all294 payload hashes and the manifest. Full-grid comparison verifies exact changes, identical water TFA, ocean-only scope, protected northern blends and immutable terrain prefix. The established stock compatibility host was reused without changes. Native before/preview checks pass7,166 assertions:2,247 samples cover every resulting template used by changed regions, all96 replacement native shape/frame combinations and all49 reported rectangle centers, with active/owning-map, native collision,12x12 raft clearance, dungeon/lighting metadata, save/load, quest flags and retained-geometry guards. These are representative runtime checks plus exhaustive resource comparison.

Native roofed and roofless whole-Map00 exports completed (288 images). Normally timed captures show708 changing blue-water pixels outside the party center, confirming native palette animation. The reported site, wider transition contours, other cases and whole-map comparisons are available privately. Both near-shore continuity and the outward curved fade have been visually reviewed in the native exports.

All628 protected existing files retain exact bytes and timestamps after testing, including the installed mod and owner saves/current gamedat/settings/audio/executable. The preview's do-not-install marker remains present. The planner still describes the installed baseline, not this unapproved proposal. No full campaign replay or sailing qualification is claimed. No revised installation or owner visual acceptance is claimed.

Public method: tools/extend_temperate_ocean.py and tools/audit_temperate_water_geometry.py. [Validation receipt](../validation/wp7-natural-water-preview.json). Full native resources, artwork, captures and saves remain private. The preceding installed report remains historical evidence of runtime results, with its failed visual outcome recorded explicitly.
