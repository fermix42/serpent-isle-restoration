# Northern-ocean continuity proposal — December 8, 2026

Prepared for owner visual review. **Not approved for implementation and not
installed. WP7 remains open; WP8 sailing remains held.** The installed approved
raft opening remains the baseline, manifest
`2adc4775898a7daaf42804b03639839c23b768524b5935ace114fb48faf1a127`.

The owner observed that original northern water starts at an obvious boundary,
while restored parallel ocean lacks ice and uses a different blue background.
The owner also corrected the suggestion of nonblocking icebergs: the proposal
must preserve ordinary native iceberg obstacles and route around them.

## Proposed result

Extend native icy-water texture across restored northern ocean, using actual
original water patches and their reflection bits. A frame-number contact sheet
is not a spatial water template; an early private render using that arrangement
was rejected internally as too regular. Use original blue-water ripple frames
for a broader, curved transition toward ordinary ocean water. No new artwork,
palette edit, shared-shape change or production engine modification.

Scatter **29 complete native iceberg assemblies /196 terrain ice pieces** in
the far north, with all new iceberg terrain above Y488 (hard placement limit
Y512). Copy the assemblies' original ice/void underlays as well as their visible
terrain objects. These are obstacles under native movement rules, not iceberg
art assigned water movement properties. Surface flecks in the original water
art retain the game's original water behavior.

Leave wide separation between new groups rather than recreating a fence.
Placement excludes retained Map00 objects/triggers with conservative margins,
preserves broad placement-free crossing bands, and checks surrounding baseline
open water. These geometric guards are **not native raft navigation proof**.

The complete proposed Map00 treatment changes1,130,331 exact tiles. Water texture
tapers south of the iceberg placements; it does not add icebergs at the southern
edge of the cold-water band. All preexisting nonwater terrain, natural ice,
both retained shore junctions and the raft/story locality remain unchanged.
All original IFIX/IREG, actors, schedules, eggs and spatial Usecode resources
remain byte-identical. Original boarding1F8/party-approach90D fallback is retained.

The existing conversion grid/append-only terrain method is reused.971 templates
are appended to the current3,475-template pool; no shared template is edited.
Map01's complete grid and the other291 resource payloads remain identical.
The two private fixtures reproduce the same manifest and all293 resource hashes.
The fixture manifest is explicitly noninstallable and carries a DO NOT INSTALL
marker. The installed planner baseline is not advanced.

## Demonstrated evidence and limits

The retained authorized CLI-only compatibility baseline b7d1b71f7 supplies the
existing ordinary executable and Driver. No engine source or binary is changed.
The controlled fixture copies the current same-mod continuation archive, with
party teleports/egg suppression disclosed as setup. No quest flag is forced,
campaign chain automated or owner desktop controlled.

**216 native assertions PASS**, zero failures and normal native shutdown:

- All196 proposed iceberg pieces physically exist on active Map00 at their
  proposed XYZ/frame and owning map.
- All nine original raft sections and the original barge root remain present.
- Quest flags remain unchanged during observations and after native save/load.
- Eight distributed iceberg samples persist after native save/load.

**Ten independent structural checks PASS**, covering the exact two-resource
scope, unchanged template prefix and Map01, preexisting nonwater terrain and
shore junctions, raft locality, complete native iceberg underlays, far-northern
placement, noninstallable status and all nonterrain/Usecode resources.

One final native Map00 roofed export produces144 verified2048-square PNG pieces
with clean exit. Whole-map before/after, aligned comparison with optional
iceberg-location highlighting, and four coordinate-labelled close-ups are
provided privately. Close-ups cover new northeast ice, the western water join,
the southern water fade and the unchanged raft locality. Original/current
Map00/Map01 remain available in the existing planner. No new map editor is built.

**NOT TESTED:** actual raft swimming/barge footprint collision, full-height and
dynamic obstacles, world-wrap routes, boarding/story-chain replay or an actual
voyage. Source review confirms the original raft uses MOVE_SWIM and the native
four-high barge collision path; complete original nonwater/solid underlays are
retained in each new assembly. Physical object presence alone is not accepted
as proof of collision. A successful render is not sailing qualification.

All293 installed payloads still match the accepted installed candidate;
616 other protected existing files retain bytes and timestamps. The owner's
current continuation archive retains its hash. Saves, active gamedat, settings,
audio, installation and executable are untouched. Current saves retain their
existing compatibility; no new game, conversion or replacement archive is
introduced by preparing this proposal. Future installation is not claimed.

Recommendation: review the whole northern-water treatment and complete iceberg
distribution together. Await owner approval or revision before implementation;
then qualify the approved obstacles and native clearance without broadening
WP8. This is not WP7 acceptance. Copyrighted imagery, complete native resources
and raw save fixtures remain private.

Curated evidence: [validation receipt](../validation/wp7-northern-continuity-proposal.json).
Generator: [existing-infrastructure proposal adapter](../tools/preview_northern_continuity.py).
