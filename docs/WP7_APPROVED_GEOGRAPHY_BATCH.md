# WP7 approved geographic batch — December 8, 2026

The owner approved all three queued corrections and requested the mod update. The implementation hold is released for this batch. The registered conventional mod is updated; WP7 remains OPEN and WP8 remains HELD.

- Southern cliff cap near (1983,2557): native cap at (1987,2559,0).
- Ice cliff near (1999,1014): selected upper/middle preserved, lower bank connected to the existing cliff without the rejected water gap.
- Dock boundary near (2110,1247): native end caps close both tips within their existing physical footprints.

The deterministic composer applies 781 disjoint exact tile edits over the verified installed baseline and appends seven custom terrain templates. Existing shared templates are byte-identical. Only u7map, u7chunks and shapes.vga change; 291 other payloads remain identical. Six flat bank frames are appended while original frames, approved iceberg frames and reflection behavior are preserved. NPCs, schedules, eggs, Usecode, Map01 ownership and stateful objects are unchanged.

Independent composition reproduced all 294 payload hashes. Combined native qualification passed 1,277 assertions. The registered installed mod, without a patch override, passed another 897 assertions, including physical actor/object presence, terrain and collision, six bank frames, save/load persistence, dock/platform/egg guards, raft-sized approach clearance and unchanged quest flags. Native roofed and roofless Map00 exports completed (288 images). The planner contains 864 verified images; unchanged original/Map01 imagery is reused with resource/prefix/frame proof. Exact painted selections and application behavior are preserved. Historical scene-edge advisories are retained conservatively, including the separate unreviewed dock-adjacent corner.

All 294 installed payload hashes match. After testing, 622 protected existing files retain their exact bytes and timestamps; only the three authorized payloads and candidate manifest changed among the 626 recorded files. A complete pre-update mod backup is retained locally. Owner saves, current gamedat, configuration, audio and executable were untouched. A disposable copy of the existing same-mod save loaded, saved and reloaded successfully. Restart Exult before loading an existing save so cached graphics refresh. No new game or conversion is required; this does not certify importing vanilla or unrelated-mod saves.

No production engine changes, full campaign replay or sailing qualification were performed. CLI checks used the established stock compatibility host and disposable fixtures. Final owner visual/gameplay acceptance remains pending. No other geographic changes were authorized by this batch.

The public [validation receipt](../validation/wp7-approved-geography-batch.json) records counts and provenance. Native graphics, saves, raw fixtures and full mod payloads remain private. Reproduce composition with tools/compose_reviewed_geography.py and the three reviewed private candidate inputs; the composer refuses baseline drift or overlapping tile edits.
