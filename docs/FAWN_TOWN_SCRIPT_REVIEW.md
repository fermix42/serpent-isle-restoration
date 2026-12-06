# Bounded Fawn town source-script review

Scope: the nine initial type5 eggs selected by the actual-town retention volume:
one6B1, three6B2, one6B8 and four734. This is static source review of the original
usecode, SHA256 `87a86e47767630f6dddb94dd28982a628553b65e4d5cf8014b78ed38607026c4`.
Their complete initial roots remain Map0. This does not establish that these shared
functions have no other dynamic callers, and does not certify quest execution.

| Function/sites | Original spatial behavior | Required map contract |
| --- | --- | --- |
| 6B1:015/026/04A/054/07D/089 | Resolve NPC identity from egg quality, compare distance, capture egg/NPC positions, possibly relocate NPC to egg and kill it, then remove egg under original flag/actor guards. | Preserve the deliberate global identity/death behavior. A differing-map NPC must not take the mapless near-distance shortcut; use the original remote branch with explicit egg-owner map on its relocation. Preserve guards and removal order; do not suppress the whole script merely because NPC is remote. |
| 6B2:01C/068 | Item-relative nearby shape275 search, frame0/4 filtering, original random condition, execute the original script on selected objects. | Query the egg's owning map with the same radius10/mask16, order and filters. Keep script content and guards unchanged. Do not search an equal-XY egg on another map or switch Avatar/view to perform the search. |
| 6B8:009/05B/092/0B8/0DF/19E plus external8EE at19A | Capture egg position, create/place objects at original relative offsets, invoke the original relative scene helper, remove source. | Carry egg-owner map with the captured position through placement and helper use. Existing update_last_created supports map-qualified placement; no redundant creation intrinsic is required. Retain quality/flag branches, random choices, source Z and original ordering. Remote/delayed entry cannot infer owner map from current Avatar map. |
| 734:017/024 and schedule sites105/119/12D/141/155/169/17D/191 | Create actor at source egg position under original event/flag condition, populate inventory and assign quality-selected schedule type. | Create on egg-owner map using existing map-qualified creation/placement support. Keep one created identity and original inventory/random branches. Schedule calls change type only; do not fabricate a cross-map duty location or duplicate the actor on Map1. |

These24 indexed spatial sites are covered by the existing position/query/creation/
identity/schedule mechanism contracts. Town retention does not add new intrinsic
calls or change the158 literal/468 computed destination map totals. It corrects
two stair root assignments, not these nine script-root maps. The individual
contracts above remain relevant if the Avatar changes maps before a shared source
script executes. No quest flags were forced and no original handler was modified.

Candidate checks: compare original guards and random-domain behavior; same-XY
objects on opposite maps; remote NPC death/relocation branch; source-map creation,
search and removal with Avatar elsewhere; one actor inventory/schedule identity;
and save/load/unload between capture and any deferred use where actually supported
by the original script. Full quest playthroughs are not a prerequisite for this
static disposition; these candidate runtime checks remain NOT TESTED.
