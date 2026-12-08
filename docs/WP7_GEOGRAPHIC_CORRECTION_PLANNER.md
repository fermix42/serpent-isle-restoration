> **Current status, December 8:** the owner-approved cleanup is now installed and validated. See [cleanup report](WP7_APPROVED_CLEANUP.md). Earlier proposal-only statements below are historical for this reviewed scope. WP7 remains open; the northwest ice enclosure is unchanged; WP8 held.

# WP7 geographic correction planner â€” December 8, 2026

WP7 remains open. The owner is generally pleased with the restored map and requests
additional geographic corrections through precise painting. The existing planner
has been upgraded; no further relocation, enclosure removal or installed game
resource change has been implemented.

## Owner workflow

The private standalone bundle opens directly in Edge/Chrome, without a server.
Choose Original, Current Map00 or Current Map01, and roofs or cutaway. Current
imagery is tied to the installed WP7 manifest
`65ea77524678b7c52bc28e635c01bd0f0d3c934a2daab3bc7dfe26c9d36024b2`.
All864 native image pieces are checked against their capture manifests and native
dimensions. The six views share the same3072-square world coordinate system.

Move, Restore and Protect are direct painting tools. Brush size1 selects exactly
one game tile. Arbitrary integer brush widths, cursor-anchored zoom, Space/middle
pan, coordinate centering, stroke/import undo and redo, autosave and JSON backups
are available. Unpainted tiles retain the current WP7 baseline. No block alignment
or automatic selection expansion occurs.

Overlapping instructions are kept, marked amber and exported. Erase explicitly
clears unwanted directions. Structure/roof extents and people/story/transport
dependencies are advisory amber warnings. They never alter the paint. The owner
does not manipulate technical records; engineering handles complete structures,
contents, ownership, people, duties, eggs and affected spatial scripts afterward.

Proposed tile preview composites exact painted artwork. Map00 Move shows ocean,
Restore shows original landscape; Map01 Move shows original landscape. Original
Map01 background remains native under Restore, while departing structures require
the full proposed-result review. This live illustration is not a converted world,
runtime certification or approval. After receiving the JSON, engineering must
produce the complete proposed native result and visual alternatives for conflicts.
No implementation follows until the owner approves selections and proposed results.

The browser uses a new baseline-bound v2 autosave namespace. The old planner,
legacy draft files and old autosaves remain untouched. Legacy16-tile files are not
silently treated as precise current-map intent. The engineering reader retains
historical v1 support, while v2 readback preserves exact spans and overlapping
instructions without deriving final map assignments.

## Investigation of the earlier artifacts

| Factor | Demonstrated evidence and disposition |
|---|---|
| Selection granularity | Historical planner `core.js` stored16Ã—16 base cells; UI brushes were16/32/64/256 and aligned to the origin. A single game tile could not be expressed. New schema2 stores exact tile spans, with no16-tile rounding. |
| Mixed terrain chunks | The existing native converter already derives per-instance custom terrain and preserves shared source templates. A synthetic independent readback now proves that one painted tile inside a shared instance changes only that tile; the adjacent instance and Map01 pointers/source pool remain unchanged. Mixed storage is not a requirement to broaden the paint. |
| Object/structure grouping | Original floor groups, complete roots, containers, roof context and barge assemblies have indivisible dependencies. Previous tooling explicitly treated paint as coarse focus. Such grouping can require a different technical proposal, but does not justify silently extending an exact new owner selection. The new planner warns visually; the reconciliation tool preserves the input mask and leaves assignments unresolved. |
| Interpretation/baseline | The old planner showed the original map and used migration/retain/investigate. That could not express a precise Restore operation against the later installed two-map state. The new baseline and three map views make that direction explicit. This does not prove every historical difference was a misinterpretation. |
| Introduced ocean artifacts | WP7 evidence identifies uniform replacement-water seams and the4,540-cell unoccupied background strip outside the initial stencil. Those were terrain/context boundary treatments, not evidence that shared chunks forced corruption or that object records disappeared. The previously installed correction is retained unchanged. |
| Display scaling | A DPR-only browser scale change reproduced a backing-store/display mismatch during current testing. Rendering now checks the physical canvas size against CSS size and DPR. Actual high-DPI rendered-preview and coordinate tests pass. This is not proof that the owner encountered that state in earlier painting. |

No comprehensive geographic or original-script audit was restarted. Existing
ownership selectors, component/floor inventories, native roof context, actor/duty
observations, transitions and computed-destination inventories were reused.
Warnings remain preflight guidance, not an exhaustive later quest-state proof.

## Northwest raft enclosure decision

The [owner decision](../inventory/owner-northwest-raft-enclosure-decision.json)
directs opening the artificial rectangular ice enclosure so the original raft can
eventually reach the restored ocean. Preserve the complete raft assembly, original
story functionality and natural northern ice. This does not authorize WP8 sailing.

The existing research identifies the overworld ice-raft assembly at original
975,638,0. The planner's Raft area control locates it; its12Ã—12 assembly is visibly
protected. Paint crossing it is flagged without erasing the owner's instruction.
The exact barrier-removal footprint still needs the owner's selections and the
proposed-result review. No barrier or raft resource has been changed.

## Verification and preservation

* 14 geometry/format checks: one-tile and arbitrary brushes, former block boundaries,
  gap-free strokes, zoom transforms, exact roundtrip spans, overlap/structure/story
  warnings, raft protection and invalid/legacy/wrong-baseline refusal.
* 27 real headless-browser checks: actual pointer input, image/layer switching,
  pan/zoom, stroke/import undo/redo, reload persistence, downloaded JSON, high-DPI
  edge coordinates, raft warning and actual changed/restored preview pixels.
* Nine reconciliation/native-format tests, including the retained five legacy
  checks, exact v2 masks, Protect conflicts and shared mixed-terrain readback.
* Independent native pixel comparison at647,873 confirms Current Map00 differs
  from Original and Current Map01 matches the original relocated dungeon image.
* An actual browser JSON download reads back as exactly four game tiles through
  the full retained-inventory reconciliation path, with generation disabled.

The local browser tests use the existing isolated headless Edge harness and a
fresh profile; no owner desktop or personal browser profile is controlled. Tests
found and corrected Space-pan focus and dynamic-DPR rendering issues. The first
preview pixel probe used an unchanged static view tile; the final test uses a
retained-research location whose original/current imagery actually differs.

The current installed mod, executable, settings, saves and working world retain
their recorded bytes and timestamps. No production engine change, new engine
dependency or geographic conversion was introduced. The planner bundle contains
copyrighted native imagery and private inventories and stays local. Only app,
tooling, tests, source findings and sanitized receipts are published.

See [planner instructions](../planner/README.md) and the
[validation receipt](../validation/wp7-geographic-planner.json). WP7 is awaiting
owner painting and proposed-result approval; WP8 remains held.
