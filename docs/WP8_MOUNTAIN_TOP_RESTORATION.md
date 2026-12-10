# WP8 Map00 mountain-top restoration

**Owner approved, installed and validated — December9.** Installed manifest `20c2afd178da42a61744eb4f027e3976d8387e4aa0d30d028551680b28d420fc`. Restart Exult and load the existing same-mod save; no conversion or new game is required. WP8 remains open. Earlier proposal-only sections below are historical.

December 9, 2026. **Review-ready, not installed.** This is an intentional visual enhancement requested during maritime exploration. WP7 stays accepted/closed; WP8 stays open. The installed manifest remains `2fcff7181b024800a22d8fae572f9df4330cdc40d2502e042810a6be000d34d0`.

## Scope and native mechanism

The complete 3072×3072 overworld was audited, including existing opaque black ceilings and mountain-enclosed playable floor, rather than filling only individual black cells. Thirty combined envelopes include the entire Furnace enclosure and detached rooms. Original open ice floors and outdoor ground are excluded. The proposal adds14924 non-solid visual canopy objects using existing SI mountain artwork, with northern snow coverage. Warm composition follows an authored BG ridge arrangement using equivalent SI sprites. No original BG graphic distribution is required.

BG uses native mountain-top scenery at lift5, clipped when the camera enters the underlying cave. SI also has invisible/opaque ceilings at several heights. Native mountain-top classes alter dungeon metadata and snow classes alter ice metadata. To preserve those properties, the new visual pieces use ordinary building metadata at lift15; original ceilings continue to govern clipping. Original roof969:12 is opaque black, with5386 instances retained beneath the new visual cover. All42998 original IFIX objects retain their records, positions and order. Entrances, mountain faces, underlying rooms, stairs, eggs, actors, schedules and Usecode are retained.

Native walking exposed three legitimate enclosed-floor ceiling gaps: a northern passage, a detached room and a Furnace lava chamber. A canopy alone would conceal the party there. The proposal adds106 selective invisible native ceiling pieces over478 exact floor cells, including small muddy-bank gaps. Static headroom checks find no high supporting surfaces there. These cells now count as indoors at lift15. This intentionally brings normal native indoor weather/ambient, sextant, summoning and companion-follow behavior; it is not claimed to be behavior-free. Original Usecode has one `is_pc_inside` caller, the sextant, rather than a quest conditional. Dungeon lift, ice status and light classification remain unchanged in observed comparisons.

A separate59-cell exposed background behind a northern platform receives native snow ground. Exactly one mixed terrain instance changes using one appended template. Existing shared templates and original shape frames are preserved. Map01 resources are byte-identical and continue using the immutable original shared prefix. No production engine code, quest flags, original scripts or owner resources are changed.

## Evidence

[Sanitized validation receipt](../validation/wp8-mountain-top-proposal.json) records exact hashes and limits. The private proposal manifest is `6104c9b701dccecbf9a600bf8f4d94839ebd4d7015c5a59007209de599ba6b5e`; all296 payloads and its manifest reproduce byte-for-byte through the public composer with local original assets and the private audited plan.

- 70046 independent static assertions pass: original objects/graphics/metadata, exact selection, Map01, immutable templates, unchanged scripts/actors, and native resource encoding.
- 1500 focused native assertions pass against the baseline and proposal. Checks observe physical canopy/ceiling presence, collision and lighting metadata, actual cave walking, roof clipping, original native stair entry/exit, companion map ownership, same-mod continuation and save/load. Fixture parking is disclosed separately from actual walking/transition results. All2048 quest flags and original actor identities/maps/inventories/duties survive initial load; fixtures do not force quest progress.
- Full native roofed and roofless imagery contains144 pieces per layer. The raw-ground scan has zero wholly black exposed ground tiles. Thirty-two raw-ground cells still intersect partial black pixels at retained mountain/structure details; these are not blank tiles. All43 wholly black image tiles lie wholly within retained original mountain sprite coverage. Native cave masking and black artwork details are intentionally preserved.
- Existing-face pixel comparison is not a universal pixel-identity claim:3693 of35095460 guarded pixels differ on94 tiles.3680 are in an overlapping northern snow-top composition;13 are scattered native rendering differences. A baseline-to-baseline repeat itself differs by504 guarded pixels. The original objects and shape data are retained; the new exterior composition still needs visual approval.
-663 protected files retain both hash and timestamp, including the executable, installed candidate, settings,14 saves and20 reports. No installation or save conversion occurred.

Private native review imagery includes whole-map before/after views, the complete Furnace, northern mountains, actual cave interiors and original stair entry. Raw native graphics, saves, map imagery and extracted records stay private.

## Limits and approval

This qualifies the proposed mechanism through controlled disposable native fixtures, not a full campaign or final official-executable acceptance. The compatibility host contains CLI diagnostics without Restoration production runtime changes. Two affected magic-mirror camera destinations were checked; random mirror branches were not replayed. Crystal-ball source explicitly renders below lift4, excluding the added lift15 canopy. No completed script audit or map-separation qualification was reopened.

The owner must review the exterior composition and the disclosed478-cell native indoor change before installation. Current same-mod saves work in disposable copies; wider long-term play remains an owner playtest gate. The accepted installation, executable, saves and settings remain unchanged.

## Corrected outline proposal — owner review follow-up

The owner identified pink box outlines in the first proposal. These are native shape324 frame4:252 pink perimeter pixels with transparent interior, not diagnostic overlays. Treating that frame as protected mountain-face art punched its outline through the canopy. The composer now excludes this frame from visual face protection, retaining its original object records and graphics underneath. A whole-map inventory found38 instances; the native scan checks all9576 projected outline pixels across144 rendered pieces. An intermediate correction still left510 pixels outside the coverage mask. Fifty exact visual-only tiles close those gaps; the final native scan finds **zero remaining exterior outline pixels**. Legitimate pink/red scenery elsewhere is preserved.

The revised private proposal manifest is `2baa6d72292be83ef50bb1a0912488a21838be933a60e619c676d4815d072f50`, superseding the earlier6104c9b preview. It contains14974 visual canopy objects; ceilings, ground corrections, original objects, scripts, Map01 and physical metadata retain the previous design. All296 resources and the manifest reproduce byte-for-byte. **1500 final native and70146 static assertions pass.** The whole-map black-ground check still has zero wholly black raw-ground tiles.663 protected owner files retain hash and timestamp.

The existing private `review.html` now shows corrected whole-map, Furnace, northern and native interior comparisons. [Correction receipt](../validation/wp8-mountain-outline-correction.json). Nothing installed; owner visual approval and the previously disclosed478-cell indoor behavior review remain pending. Earlier counts describe the superseded first proposal, not this revision. WP7 stays closed; WP8 open.

## Complete room perimeter correction

Owner review found a remaining brown wall strip after the pink outlines were concealed. The prior pixel test was too narrow: it proved the outline disappeared, not that the complete dungeon projection was covered. The revised plan covers the full projected ceiling rectangles of all38 members of that family, rather than only perimeter pixels. This adds72 exact visual-only tiles; existing mountain-face guards and all underlying objects/geometry/collision remain intact.

The corrected native render checks161265 pixels over2659 projected tiles across144 native map pieces, excluding retained mountain faces. The test detects the brown/black room palette0..14 and pink20; the previous proposal had1436 matching exposed pixels, and the corrected render has **zero**. A native full-resolution close-up also confirms the wall strip is concealed. This is a targeted family test, not a claim to automatically classify every graphic on the map.

Current proposal manifest `f336f293acf1ca75f63dd9d5d4f232424dd2142273ce7a6b50ae489e6e2f06e9` supersedes2baa6d72. It contains14977 visual canopy objects.1493 final native assertions and70151 static assertions pass. The native count varies with the number of unique visual shapes; the same functional checks run. All663 protected owner files retain their hashes and timestamps. Map01 and the installed candidate remain unchanged.

The private `review.html` has current whole-map, Furnace, northern and actual interior imagery plus a new room-perimeter close-up. [Current receipt](../validation/wp8-mountain-room-perimeter.json). No installation. Owner visual approval and the existing478-cell native indoor review remain pending; WP7 closed, WP8 open.

## Owner-approved installation and registered-mod validation

The owner approves the corrected full room-perimeter proposal and directs installation while preserving saves/settings and keeping WP8 open. All296 installed payloads match the visually approved f336f293 proposal exactly. The promoted manifest records approval and playtest status; it does not claim a release or campaign qualification. A complete verified backup preserves the previous mod. Only67 payloads (including two new metadata resources) and the manifest are written. Among977 protected existing files,66 change as intended and the other911 retain hash and timestamp. All14 mod saves, other saves, settings, audio/display configuration, executable, reports and current gamedat remain unchanged.

The ordinary CLI compatibility host selected registered `sirnative01` with **no proposal patch override**. A fresh disposable same-mod owner-save copy passed1493 native assertions with zero failures and normal completion. Physical object presence, original stair entry/exit, cave walking and disappearance of the cover, companion map ownership, lighting/collision metadata and save/load were observed. Original quest flags and actor identities/inventories/duties are retained on load. Save compatibility is demonstrated for the current same-mod continuation; foreign save imports remain unsupported. No owner archive is rewritten.

The installed patch hashes match the70151-static-assertion approved candidate, including unchanged Map01 and original resource prefixes. Review imagery remains a valid record of the exact installed graphics. The private gallery now labels the proposal as approved and installed. [Installation receipt](../validation/wp8-mountain-tops-installed.json). Restart Exult to load the refreshed resources. WP7 remains accepted/closed and WP8 remains open; wider gameplay and final official-executable acceptance retain their stated limits.
