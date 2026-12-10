# WP8 Map00 mountain-top proposal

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
