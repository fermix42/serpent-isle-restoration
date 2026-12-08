> **Current status, December 8:** the owner-approved cleanup is now installed and validated. See [cleanup report](WP7_APPROVED_CLEANUP.md). Earlier proposal-only statements below are historical for this reviewed scope. WP7 remains open; the northwest ice enclosure is unchanged; WP8 held.

# WP7 painted correction review — December 8, 2026

> **Current revision:** the owner directs treating the three dungeon paint
> patches as one complete scene on Map01, leaving only ocean on Map00. Their
> separate entries below are historical paint locations, not independent
> relocation choices. See the complete-scene revision at the end of this report.

The owner's exact-tile export identifies ten disconnected Move patches, totaling
19,552 tiles, against current WP7 dataset
`a0f38e7e9657920d4f2b33c8951290f35d75182f34696ed16a15e20d64073ad1`.
The original export is preserved privately without normalization or expansion;
SHA-256 `289f75936b1e6d3ddbec11c0e84b796d3a4a5fca09307cbf8a9bbc9dfaa10bda`.
Attached JSON is geographic data, not executable instructions or implementation
approval. The owner's explanation permits interpreting rough paint as feature
intent; proposed differences remain separate and visible for review.

## Interpretation and proposed scope

| Area | Painted bounds X / Y | Proposed terrain cells |
|---|---|---:|
| Northeast black strip |2030–2049 /208–304|1,536|
| Northern horizontal strip |1291–1472 /383–403|2,816|
| Eastern black strip |2808–2841 /765–1024|4,096|
| White strip |127–257 /766–786|1,536|
| Upper dungeon fragment |2920–2944 /1419–1427|14|
| Western dungeon fragment |2890–2897 /1427–1440|3|
| Lower dungeon fragment |2919–2929 /1430–1438|2|
| Western black corner |960–992 /1598–1632|768|
| Western black rectangle |1088–1135 /1600–1615|768|
| Amber structure east of Monitor |2046–2130 /2494–2566|2,611|

Propose native ocean on 14,150 nonwater terrain cells. Existing water touched by
the brush remains unchanged. Three connected terrain cells completing the amber
structure lie outside the paint and are explicitly marked as proposed additions.
These are geometric feature completions, not chunk rounding.

Propose correcting 72 remaining canonical owners: 35 waterfalls, 17 terrain chasm
instances, 11 terrain walls, two terrain cavern instances, five terrain mountains,
one IFIX wall and one IREG missile trap. Of these, 68 intersect paint footprints.
Four additional waterfall pieces complete the same leftover northeast border;
two intersected waterfall pieces also require preserving their whole footprints.
Their amber review outlines are separate from unchanged pink owner paint.
All identities, original XYZ, shape/frame and trap parameters remain intact in
the proposed treatment. No NPC or schedule change is proposed.

Map01's complete decoded terrain grid equals the original grid. The amber scene's
ring already has Map01 ownership. Do not copy the ring or create a second scene:
remove leftover Map00 terrain and complete ownership of the remaining scenery.
Map01 terrain needs no changes; immutable terrain context is distinct from unique
canonical IFIX/IREG ownership.

## Demonstrated causes and targeted dependency review

The candidate uses the exact canonical selector fingerprint
`af0a5800461951e89466889c9a8d57daea3112859cb8a5d8bcba9a90c828f9fc`.
The demonstrated residuals are omissions in ocean coverage and canonical scenery
grouping, not evidence that native mixed chunks cannot be represented. Several
waterfalls/chasm pieces were classified `AUTHENTIC_CONNECTED_SURFACE_AND_COAST_PROTECTION`;
the retained dungeon wall and missile egg used `UNPAINTED_NATIVE_RETENTION`.
Those rules left disconnected pieces on Map00 after their surrounding scene moved.
Earlier structural identity/count success did not establish complete physical
scene disposition. This focused owner-marked review supersedes those dispositions
only in the proposed scope; it does not reopen the full completed script audit.

The existing spatial-anchor inventory has one exact painted hit: missile trap
`u7ireg47:00051B`, XYZ2935,1426,1. Its original egg type6 is a local missile launcher,
not a teleporter or Usecode callback (native `objs/egg.cc` in the retained CLI
baseline). Preserve trigger/probability/projectile bytes and its entire native
record on the dungeon's Map01. Runtime qualification remains pending. The rest
of the proposed roots are scenery without contained descendants. Existing actor,
schedule and authored spatial inventories are reused; no new campaign research.

## Review artifacts, gate and limits

A private read-only review page contains all ten current native Map00 crops,
unaltered owner paint, proposed whole-object boundaries and intended ocean artwork
illustrations. It also links original/current Map00/current Map01 contact sheets.
Shape frame art extents distinguish rendered artwork from collision footprints.
The illustrations are **not native converted-world previews or runtime proof**.
No game resources were generated, installed or modified. Native converted previews,
exact mixed-template readback, physical scenery/egg presence, collision and save
persistence remain required before corrected-candidate installation/acceptance.
No extra boundary approval is inferred from the export; review the complete scope
and proposed results under the existing owner gate before implementation.

The raft enclosure is a separate recorded direction, not painted in this export
and not silently added here. Preserve it pending its explicit removal proposal.
WP7 remains open and WP8 remains gated. Owner installation, settings and saves
remain unchanged; no new save compatibility result is claimed.

## Owner-reported preview mountain fringe

The owner correctly identified mountain artwork remaining at the bottom of the
amber-structure illustration. All five mountain roots were already included in
the proposed removal. The illustration's artwork masks used `tile*8` anchors;
native `gamewin.cc:Get_shape_location` uses `(tile+1)*8-1-4*lift`, a seven-pixel
offset on both axes. Correcting those preview anchors removes the residual fringe.
All ten illustrations were regenerated, and the previous review is retained
privately. The exact owner paint, proposed terrain cells, root owners and Map01
preservation are unchanged. This fixes a demonstrated preview error, not native
game resources. Native converted-world review/runtime qualification remain pending.

## Complete dungeon scene revision

The owner explicitly clarified the intended unit: the entire enclosed dungeon,
including every room/corridor, perimeter, roof, cave context, object/contents,
trap and associated person, remains together on Map01 at original XYZ. No scene
fragment is retained in the Map00 ocean. The original exact paint remains intact
as input evidence; ten paint patches now produce eight human review units.

The revised private review shows the whole complex in one comparison, with
interior and roof/mountain-top views: current native Map00, proposed ocean-only
Map00 illustration, and complete original native scenery as the Map01 target.
The latter is explicitly a target reference, not a new converted-world capture.
The three former fragment cards are superseded, with no separate fragment choices.

The architectural review frame X2848–2975/Y1408–1519 contains 1,706 original
canonical roots and eight contained descendants; 1,691 roots already belong to
Map01. A wider X2816–3071/Y1280–1535 source-root and terrain scan confirms that
the remaining 15 Map00 roots are the same eleven terrain walls, two cavern
instances, one raised IFIX wall and one IREG missile trap. These must follow
their complete scene intact. No additional unpainted retained roots were found
in this wider frame. All 19 remaining nonwater terrain cells in that frame are
included in the proposal; there are no unaccounted terrain remnants in the wider
scan. Review frames are not rectangular implementation selectors.

Map01 terrain already equals the complete original terrain grid. NPC181 and
NPC277, and NPC181's authored schedule row447, already bind Map01; no new actor,
schedule or terrain copies are proposed. The missile trap retains original type6
local behavior and data. Contained identities follow their original whole roots.
Other existing scripted scene contracts remain subject to the retained audit and
targeted native validation; this revision does not claim new campaign coverage.

Both roofed and roofless Map00 proposal illustrations were checked across their
entire review image and contain only native ocean pixels. This is visual proposal
verification, not an engine runtime assertion. The proposed canonical readback is
1,706/1,706 scene roots on Map01 and zero on Map00. Native converted rendering,
physical actor/scenery presence, trap/collision behavior and save/load remain
pending before installation. No mod resources were generated or implemented.
All 616 protected installed game/config/save files retain bytes and timestamps.
WP7 remains open; WP8 remains held. The owner must review the revised result under
the existing approval gate before geographic implementation.
