> **Current owner direction, December 8:** WP7 remains open for geographic
> corrections. The [exact-tile planner](WP7_GEOGRAPHIC_CORRECTION_PLANNER.md) is ready.
> Further relocations and enclosure removal require reviewed/approved selections
> and proposed results; the currently installed candidate is unchanged. WP8 held.

# WP7 native coastline restoration candidate — December 8, 2026

The owner formally accepts WP6 map separation, including the final diagnostic-only
metadata closure. WP6 is complete. This WP7 candidate refines recovered ocean and
shoreline artwork while preserving the accepted canonical Map00/Map01 allocation.
WP8 is held until explicit owner acceptance of WP7. Full campaigns and actual
official-executable certification remain separate later release objectives.

## Geographic and artistic changes

The converter makes13,924 terrain-cell changes, with no original land reshaping:

| Final change category | Cells | Treatment |
|---|---:|---|
| Matched native shore transitions |175| Reuse actual untouched original shoreline tiles with the same neighboring land words/orientation. |
| Source-aligned native water seams |5,099| Recover appropriate blue/foam native artwork near replacement boundaries, fading to original deep ocean. |
| Far-northern native floe fringe |4,288| Owner-selected sparse tapered fringe; actual new locations Y146..415, with a hard Y<512 limit. Native water flats retain ocean physical properties. |
| Empty-background cleanup, exclusive category |4,362| Replace exposed solid-void remnants with native ocean. Another178 cells of this same4,540-cell cleanup carry the floe-fringe category above. |

The [exact background defect policy](../inventory/wp7-empty-background-cleanup.json)
records a4,540-cell L-shaped component at X2032..2303/Y0..207. Native comparisons
demonstrated an exposed black strip at the recovered-water boundary. This is empty
background, not an original landmass: zero retained object-footprint intersections
with an eight-tile guard, zero actor/duty hits and zero authored placement/transition
coordinate hits in the reused inventories. Only that exact fingerprinted component
is cleaned up; there is no general replacement of dungeon/void floors. Original
canonical object ownership and Map01 are unchanged.

Ice occurs only in the far north, as explicitly clarified by the owner. Temperate
shores retain their native grass, sand, rock and surf. Marsh/swamp/glyph tiles are
excluded from new donors. The earlier inspection atlas included marsh artwork;
it was not a proposed grass replacement. No new artwork, grass recoloring or
replacement vegetation is introduced. Original shore silhouettes and angularities
are preserved rather than redesigned for appearance.

## Deterministic generation and preservation

`tools/refine_native_coastline.py` validates the accepted base manifest and Usecode
fingerprint and the approved initial ocean stencil, applies source-aligned native
water/shore rules and the narrowly verified background correction, then appends216
terrain templates. The native pool totals3,363 of65,536 available indices. The
complete accepted pool prefix remains byte-identical, protecting Map01 and old
indices. All293 resources reproduce exactly in two independent output directories.

Only `u7map` and `u7chunks` change. The other291 resources, including Usecode,
initgame, IFIX, IREG, all actors, inventories, eggs, schedules and quests, are byte
identical. Map01 pointers and all their referenced template bytes are unchanged.
All original authentic land, settlements, buildings, docks, beaches and scenery
remain in place. No original XYZ or gameplay operation changes.

Reproduce from lawful original assets and the retained accepted candidate:

```text
python tools/refine_native_coastline.py --static SI_STATIC --base ACCEPTED_CANDIDATE --ocean-mask APPROVED_PRIVATE_STENCIL --output FRESH_PRIVATE_OUTPUT
```

The accepted base is reproducible through the existing native build pipeline;
its generator source is `ee4da46564d86c5ed0dbf9b0b1d5486f53166550`. This stage
records base/input/policy/tool/resource hashes. Complete assets and per-tile source
contents stay private; public inventories carry counts, coordinates and hashes.

## Visual review

Private review artifacts include a whole-world comparison and close views of the
far-northern fringe, Arctic water seam and temperate shoreline. Both panels use
native full-resolution Exult roofless exports at the same scale and palette.
Additional whole-world Map01 exports are unnecessary: exact pointer/template and
all other resource equality establish that Map01 did not change.

The final review is under the local `test-output/wp7-coastline/review-final/`
directory. Native exports contain144 superchunk PNGs per Map00 candidate. The
review renderer is `tools/render_coastline_review.ps1`. Copyrighted imagery is
never uploaded to GitHub. This is a static visual comparison, not campaign or
time-of-day certification. Final aesthetic acceptance belongs to the owner.

## Validation, collision and preliminary navigation

Independent native readback passes15 structural/preservation checks. The focused
baseline run passes51 real engine assertions, comparing accepted/final terrain and
collision at12 changed locations across all four categories, native save/load,
the latest owner archive, all356 actors and quest flags. Synthetic approaches and
copied prerequisites are disclosed; no campaign progress is fabricated.

Every replacement uses the identical TFA physical properties of native ocean8/8.
No existing water cell is lost;4,540 empty-background cells become water. Thus the
water/land graph cannot lose connectivity or existing clearance. Original land
access, docks and existing geometry are preserved. No new solid objects or scenery
records narrow a route. Ice is native water-tile artwork, not a new blocking ice
object. The two changed resources introduce no new height, door or object-collision
rules. Runtime blocked/lift observations agree with the accepted candidate at the
tested sites.

This supports potential future ocean corridors; it is not an actual ship-footprint,
boarding, docking, barge-pathfinding or sequence-breaking certification. Those
belong to WP8 after owner acceptance. No sailing code, craft or game rules were
implemented here. Existing valid WP6 evidence is retained without unrelated replay.

## Save persistence and installation

Native `Game_map::init` reloads `u7map` from the mod patch on new/restored games;
ordinary saves do not freeze these terrain pointers. Native pool initialization
also reloads the patched template pool. This is why terrain-only refinement can
appear in existing saves. Appending templates additionally preserves all prior
indices. No IFIX/IREG scenery placement is changed, so there is no saved-object
refresh, deletion or migration requirement.

The latest transport-upgraded owner archive loads with unchanged Avatar state,
all356 canonical actors/duties/inventories/memberships and quest flags. New ground
art appears at the changed sites after load and survives subsequent native
save/load. **No new game or save conversion is required.** Existing unsupported
foreign/pre-transport save limitations remain as previously documented.

The consolidated candidate is intended for the existing ordinary mod entry,
`Serpent Isle Restoration (Playtest)`. Installation replaces only its two terrain
resources and mod receipts, after a complete backup of the accepted prior mod.
Executable, configuration, descriptor, audio, saves and current world remain
untouched. Restart the game to reload terrain resources. The installation and
existing-host verification are recorded in the [WP7 receipt](../validation/wp7-coastline-restoration.json).

The existing normal executable also passes49 installed-mod native checks using
its supported observations. Combined with51 baseline checks, this is100 runtime
assertions; the installed host does not substitute for the baseline356-actor/flag
observations or separate official-executable certification. Installation verifies
all293 payloads and320 protected files unchanged, with a complete accepted-mod
backup at application-relative `backups/restoration-wp7-20261208-6fec5c1`.

## Exact candidate and recommendation

* Coastline source commit: `6fec5c1a701d626cfd1a42c2ce0d9e4baec2a3da`.
* Manifest SHA-256: `65ea77524678b7c52bc28e635c01bd0f0d3c934a2daab3bc7dfe26c9d36024b2`.
* Map00 `u7map`: `b5305fa73c191a196103dfb32d1558b44c6817e05095e5f736ee4a01e8cd06b9`.
* Append-only `u7chunks`: `02e11d1fee0564deab09505ed5208976e573c6c1f4d42e9939407794dd79125a`.
* Unchanged Usecode: `918565e30c869e683d79076b568270225be0a352cb1836ab7b8b7000f1ecdeb5`.

Recommendation: review this conservative native candidate for WP7 acceptance.
The targeted introduced artifacts are corrected without creative land redesign,
loss of gameplay resources or a save reset. No production engine modification or
mandatory DWD feature is introduced. Private native visuals and an ordinary-game
look remain the owner acceptance gate; engineering validation does not decide the
artistic result. WP7 remains open until explicit acceptance; WP8 remains held.
