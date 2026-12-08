> **Current milestone, December 8:** owner formally accepted WP6 map separation.
> WP7 native coastline implementation is authorized; WP8 sailing remains gated
> by explicit WP7 acceptance. See [WP7 candidate](WP7_COASTLINE_CANDIDATE.md).

> **Current owner direction (December 7):** WP6 is bounded targeted
> map-separation qualification, not automated end-to-end campaign completion.
> Initial owner playtest successes are recorded separately from CLI fixtures.
> Full SI/Silver Seed fidelity remains a later release objective. Only explicit
> owner acceptance of map separation unlocks coastline and sailing work.
> See [current policy](../inventory/approved-wp6-targeted-qualification.json).
> Earlier M1/implementation stops and campaign prerequisites below are historical.

> **Permanent owner objective:** deliver a standalone official Exult mod.
> [Compatibility strategy](OFFICIAL_EXULT_COMPATIBILITY.md) prioritizes native
> APIs and ordinary mod data before generic upstream engine proposals. Preserve
> the working DWD candidate; unmodified-upstream runtime acceptance is a separate
> required gate and remains NOT TESTED. This does not reopen accepted geography.

> **M1 accepted; WP4/WP5 implementation authorized — December 6.** R1/R2/R4
> approved; O1 and R3 Option A remain binding. Implement demonstrated prerequisites,
> deterministic two-map generation, initial Map00 ocean and map-aware integration.
> Stop at isolated integrated-candidate handoff before full WP6 campaign qualification,
> WP7/WP8 or release. Earlier pending/unauthorized statements below are historical.
> Authority: [owner approval](../inventory/approved-m1-implementation.json).

> **R3 Option A approved — December 6:** complete turret, snowy setting and
> associated dungeon belong on Map01; restore native ocean on Map00 in WP4.
> Existing selectors and88 native Type11 links unchanged; T-061/T-067 stay Type7
> on Map01. R1/R2/R4 remain pending. M1 not accepted; implementation not authorized.

# Engineering plan

**Current status:** [Simplified native two-map M1 ready for owner review](M1_OWNER_REVIEW.md).
Earlier research snapshots below remain historical context. Full M1 acceptance is
pending; no conversion or game implementation is authorized.

Current architecture: complete original terrain on Map01, unique canonical gameplay ownership and initial native Map00 ocean in WP4. No viewport-mask prerequisite. The current implementation specification supersedes older terrain/cut hypotheses below.

## WP1 — Research consolidation and project baseline

[Issue](https://github.com/fermix42/serpent-isle-restoration/issues/2) · Milestone: M0 — Research baseline

Consolidate the existing investigation without restarting it; separate publishable technical facts from private evidence and track the existing CLI enhancement in DWD Exult.

Dependencies: none.

Completed research:

- Existing findings, failed explorations and accepted observations retained locally.
- 45 review areas,322 teleport eggs,263 movement sites,581 schedules and1391 larger architectural candidates inventoried.
- CLI native teleport implemented and validated before formal tracking; no map conversion implemented.

Deliverables:

- README, engineering plan, baseline, decision/research ledger, validation plan and machine-readable curated inventories.
- Private evidence manifest with hashes but no raw records; project/engine issues and development commits linked.

Acceptance:

- All existing findings have an authoritative baseline and explicit uncertainty labels.
- Restricted data excluded; inventories and links validated.
- Baseline commit and issues pushed, remote visibility and access verified.

Validation:

- Validate inventory coverage/counts and source/evidence hashes.
- Audit staged paths and contents; verify remote commit and all issue URLs.

## WP2 — World geography and transition inventory

[Issue](https://github.com/fermix42/serpent-isle-restoration/issues/3) · Milestone: M1 — Classified geography and spatial design

Continue the geography/entrance inventory; define source/destination, mechanism, directionality and candidate map treatment for within-map and between-map transitions.

Dependencies: WP1.

Completed research:

- All322 teleport eggs and263 scripted movement sites catalogued;45 geographic review units indexed.
- 43 selected stairs/returns and adjacent coordinate eggT-021 have observed arrivals; two marker eggs observed as no-ops in original baseline.
- Cache quality98 door and six Tower cells crossed with real keys; Kosric chamber identified and northern access traced both directions.
- Both forest-detour routes and all9 initially placed crypt-maze triggers observed.
- All197 residuals now have [proposed scope ownership](RESIDUAL_OWNERSHIP_PROPOSAL.md),146 Map1/51 Map0, and all34 off-envelope rows have [proposed directed treatments](OFF_ENVELOPE_DISPOSITIONS.md). Exact selectors/lifts and owner approval remain pending. Three additional native arrivals observed; two elevated approaches failed and remain unverified.

Deliverables:

- Machine-readable regions, transitions, movement sites, computed player paths and ambiguity register.
- Final reviewed polygons/lift ranges, ownership and entrance/return pair assertions; retain specials and Silver Seed separately.

Acceptance:

- Every relevant transition has an explicit mechanism, source, destination or bounded unresolved expression, directionality and evidence status.
- All residual components and off-envelope links have approved scope dispositions.
- Exact cuts/map allocation approved before conversion; candidate boxes never treated as migration polygons.

Validation:

- Native walk/interaction after teleport setup; verify actual arrival and input owner.
- Static branch/formula analysis for quest/NPC paths; no authentic full playthrough required for baseline entrance checks.
- Companions, gates and future map crossings remain separate certification.

## WP3 — Spatial dependency audit

[Issue](https://github.com/fermix42/serpent-isle-restoration/issues/4) · Milestone: M1 — Classified geography and spatial design

Audit coordinates, classifiers, eggs, searches/creation/movement, NPC placement/identity/persistence/schedules, party behavior, environment, scenes/quests, save/load and Silver Seed. Distinguish data/usecode fixes from engine gaps.

Dependencies: WP1, WP2.

Completed research:

- 263 movement sites across136 functions;105 computed/variable sites retained.
- Specific destination semantics reviewed for21 explicit computed Avatar/party sites.
- XY-only993/994 classifiers and56 direct callers identified.
- Initial NPC map0 forcing, global NPC identity,581 mapless schedule records and map-sensitive saved returns identified.
- Native get_object_position returnsXYZ only; move_object accepts a fourth map element.
- [Engine contract audit](M1_ENGINE_CONTRACTS.md) distinguishes existing movement/party support from initial-map, schedule and query limitations. All312 coordinate arrivals checked against original teleport activation areas: no same-lift overlap; ten marker records require separate treatment.
- [Spatial integration proposal](M1_SPATIAL_DESIGN.md) records correction/validation contracts and NPC/schedule/save strategy. The broader intrinsic index reconciles all1237 functions and263 movement IDs; per-site domains and exact ownership remain open.
- [Movement correction matrix](MOVEMENT_DISPOSITIONS.md) assigns rules to all263 sites, including105 computed domains.56 runtime map rules need no geographic lookup, two actual-site Map0 bindings are proposed, and205 region/caller bindings remain. Source-corrected quality212 ends at an abort before the general party move.

Deliverables:

- Dependency finding→candidate correction→validation traceability matrix.
- Map ownership policy for classifiers, markers, remote references, NPC/schedule/party and saved positions.
- Small engine issues only where data/usecode cannot satisfy semantics.

Acceptance:

- Every affected category has an auditable disposition; unresolved dynamic targets are explicit.
- No unnecessary global engine changes; original semantics preserved.
- Save compatibility and unique-NPC strategy reviewed before implementation.

Validation:

- Original bytecode/source inspection and targeted engine observations.
- Exercise map-sensitive identity, load/save and schedule paths in disposable generated candidates later.

## WP4 — Reproducible map separation tooling

[Issue](https://github.com/fermix42/serpent-isle-restoration/issues/5) · Milestone: M2 — Reproducible separated-world candidate

Build deterministic two-map conversion using immutable inputs and approved ownership. Preserve complete original Map01 terrain and XYZ; partition IFIX/IREG/gameplay and NPCs once. Include initial native Map00 ocean replacement, obsolete shoreline/scenery removal and exact corner cleanup in the first candidate. Preserve authentic geography and record localized coast joins.

Dependencies: WP2, WP3, M1 approval and demonstrated engine prerequisites. Production work still requires explicit implementation authorization.

Completed research:

- Not started.

Deliverables:

- Deterministic generator, input/output manifests, selection rules and structural reconciliation reports.
- Exult Studio inspection procedure; no undocumented manual conversion dependency.

Acceptance:

- Identical inputs/rules produce identical outputs.
- No missing/duplicate/unassigned selected content; unique NPC relationships retained.
- Original directories unchanged and no proprietary assets committed or distributed.

Validation:

- Repeatability, partition/coverage/identity checks and intentional-output-diff review.
- Verify all original files AND directories remain unchanged.

## WP5 — Usecode, NPC and engine integration

[Issue](https://github.com/fermix42/serpent-isle-restoration/issues/6) · Milestone: M2 — Reproducible separated-world candidate

Implement only reviewed map-awareness corrections with coordinate+map spatial references. Keep engine enhancements in DWD Exult and game corrections in restoration tooling/source.

Dependencies: WP3, WP4.

Completed research:

- Not started.

Deliverables:

- Per-finding correction with issue/commit/test links.
- NPC/schedule/party, marker/search, dynamic return and quest-sequence corrections.

Acceptance:

- Every change traces to an accepted dependency finding and validation result.
- No duplicated identities, accidental cross-map searches or altered story semantics.
- Engine changes remain isolated and normal gameplay automation stays inactive.

Validation:

- Smallest relevant structural/native regression checks plus bidirectional transition and save/load tests.

## WP6 - Targeted map-separation qualification and owner acceptance

[Issue](https://github.com/fermix42/serpent-isle-restoration/issues/7) | M3 - Map-separation qualification

Qualify risks introduced by map separation using retained source/structural/runtime
and owner evidence plus bounded new mechanism tests. Dependencies: WP4/WP5.
Automated end-to-end SI or Silver Seed playthrough is not an acceptance prerequisite.
Full campaign/expansion fidelity is a later release objective.

Deliver one consolidated report covering existing evidence, substantive gaps and
dispositions, actual additional tests, corrected regressions, severity/practical
risk, dependency audit, exact candidate/save compatibility and a justified readiness
recommendation. Every transition needs a disposition; shared contracts may use
representative runtime coverage. Physical actor presence, actual arrival, original
timing/control and persistence must be observed rather than inferred from dialogue.

Controlled disposable flags, actor states, inventory and positions are authorized;
record preparation separately from outcomes. Do not automate unrelated prerequisite
chains. Reuse still-valid evidence and retain nonpassing attempts. A corrected
conventional candidate may be installed only when necessary, preserving the owner's
saves, settings and executable. No mandatory fork behavior or production engine work.

Acceptance requires a complete bounded report and **explicit owner map-separation
acceptance**. Agent readiness recommendation does not unlock WP7/WP8. Official
executable/release and full-campaign certification remain separately recorded.

## WP7 — Detailed coastline refinement

[Issue](https://github.com/fermix42/serpent-isle-restoration/issues/8) · Milestone: M4 — Ocean and coastline restoration

Refine localized coastline details only after WP6 and explicit owner map-separation acceptance. Initial native ocean replacement is mandatory in WP4, not deferred here. Preserve original landmasses; no new land or major redesign without owner approval.

Dependencies: WP4, WP5, WP6.

Completed research:

- Not started.

Deliverables:

- Reviewed terrain/coastline rules and reproducible output; world-map representation updates as necessary.

Acceptance:

- Terrain continuity, collision, map edges and environment are coherent.
- Original land preserved and substantial redesign approved.

Validation:

- Structural terrain/edge checks and visual inspection; practical coastline traversal.

## WP8 — Sailing and maritime exploration

[Issue](https://github.com/fermix42/serpent-isle-restoration/issues/9) · Milestone: M5 — Sailing acceptance

Use existing Exult/Black Gate transport where suitable for ships, boarding/disembarkation, navigation/collision/docking, companions and persistence. Investigate sequence-breaking consequences.

Dependencies: WP6, WP7.

Completed research:

- Not started.

Deliverables:

- Transport feasibility/design, targeted implementation and maritime/progression validation.

Acceptance:

- Core fidelity and ocean milestones accepted before sailing integration.
- Native ship lifecycle, persistence and progression safeguards validated and accepted by owner.
- No unrelated new content.

Validation:

- Board/sail/dock/disembark/save/load with companions and representative islands.
- Story restrictions and exploration evaluated explicitly, then owner acceptance.

## Architectural gates and implementation boundaries

Before WP4: approve region/lift ownership, exact cuts, marker/search policy,
unique NPC/schedule identity and save compatibility. Use Map00 for authentic overworld and Map01 for complete original terrain with relocated canonical gameplay. Generator output is not hand-edited without a
recorded reproducible rule. Preserve XYZ wherever possible.

Prefer data/usecode map qualification. Add a narrowly scoped engine enhancement
only when engine behavior prevents correct semantics; track it in DWD Exult.
Do not reimplement normal movement, story rules or transport for tests.

M0 baseline → M1 approved simplified design → demonstrated engine prerequisites → M2 two-map candidate with initial ocean and map-aware corrections → M3 targeted map-separation qualification and explicit owner acceptance → M4 detailed coastline refinement → M5 Map00 sailing. Milestone readiness requires its work-package
acceptance criteria, not merely an implementation commit. No dates are promised.

Do not restart accepted research just to populate this plan. Reopen a finding
only for missing/contradictory evidence or a concrete implementation need.
