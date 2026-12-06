> **Implementation checkpoint:** the integrated native candidate is available for
> owner review. See [handoff](INTEGRATED_CANDIDATE_HANDOFF.md) for exact sources,
> local launch, validation and limits. Full WP6 campaigns, WP7/WP8 and release
> remain outside this completed implementation handoff.

> **M1 accepted; WP4/WP5 implementation authorized — December 6.** R1/R2/R4
> approved; O1 and R3 Option A remain binding. Implement demonstrated prerequisites,
> deterministic two-map generation, initial Map00 ocean and map-aware integration.
> Stop at isolated integrated-candidate handoff before full WP6 campaign qualification,
> WP7/WP8 or release. Earlier pending/unauthorized statements below are historical.
> Authority: [owner approval](../inventory/approved-m1-implementation.json).

# M1 owner review â€” simplified native two-map architecture

Status: ready for review, not accepted. No map conversion, ocean replacement,
production engine change or usecode migration is authorized. Approved Monitor O1, approved R3 Option A
and all explicit owner geographic corrections remain binding.

## Architecture for approval

Map00 is the authentic overworld: original mainland, islands, actual-site
structures, genuine mountains/caves/passages, complete Monitor, Fawn/boardwalks
and genuine opening shoreline. Remove approved displaced allocations and restore
native ocean in the initial WP4 candidate. Preserve authentic coastline at contacts.

Map01 keeps the complete original 3072 by 3072 terrain. Relocated dungeons,
detached caves/crypts, scripted environments, Dream World, both duplicate opening
shores, upper-left void/island and amber structure/ring keep original XYZ and full
native terrain surroundings. Terrain elsewhere is background, not a second campaign.
Canonical gameplay objects and NPCs occur exactly once. No player sailing on Map01.

[Implementation specification](OWNER_DIRECTED_IMPLEMENTATION_SPEC.md) and
[machine-readable architecture](../inventory/native-two-map-architecture.json)
control this revision. Earlier cropped-terrain policies and masks are historical
where inconsistent. Existing ownership/dependency matrices remain applicable.

## Exact ownership and ocean proposal

Preserve established whole-allocation selectors: 292,817 canonical source roots
(193,684 Map00 / 99,133 Map01), 3,331 world-contained descendants (2,476 / 855),
356 original actor records (249 / 107) and 581 schedule rows (504 / 77).
Actor inventories remain in the single original NPC resource. The explicitly
owner-discarded 21 corner surf roots are audited removals, not extra Map01 copies.
Runtime-created actors/objects preserve native identity and owning-map provenance.

Paint expresses approximate intent. Unpainted authentic geography stays Map00;
whole structures/subtrees and gameplay relationships stay together. Retain exact
proposed floor/whole-root extensions from the current tables, including Dream and
crypt fragments. No return to wholesale underground separation or brush-box cuts.

Initial Map00 ocean uses the existing exact 3,000,606-cell proposed stencil,
SHA-256 `14e6666aab735cd815810eb58eb1c6fcae1b76e53e2a2e4c56b2a12af012d7fd`.
The specification gives its expression, protected geography and source provenance.
It includes both duplicate opening shores, offshore relocated allocations and the
1,920 exact corner cleanup cells. Remove migrated scenery and obsolete surf by
whole identity. Native water/collision and localized shoreline joins require
candidate checks. Detailed coastline art refinement remains WP7 after acceptance.

Full original Map01 terrain supersedes prior corner-flat exclusions. No special
corner-scene preservation copies or duplicated canonical surf are introduced.
This follows the owner's complete-terrain instruction, rather than retaining
cropping exceptions from the superseded architecture.

## Native engine and correction scope

Keep all 322 transition dispositions: 88 native Type11 crossings, 62 Map00 and
162 Map01 native Type7 links, eight matched same-map marker queries and two original
no-ops. Preserve XYZ/lift, frames, criteria, activation, probability/reset and party
eligibility. No `siregg.map` or replacement routing subsystem.

Five existing DWD issues remain narrowly justified by source findings:

| Issue | Necessary scope |
| --- | --- |
| [DWD #2](https://github.com/fermix42/dwd-exult/issues/2) | Reject incompatible saves before destructive extraction; preserve native multi-map persistence. |
| [DWD #3](https://github.com/fermix42/dwd-exult/issues/3) | Apply initial NPC owner map before native new-game map0 forcing/placement. |
| [DWD #4](https://github.com/fermix42/dwd-exult/issues/4) | Map-aware duty targets, runtime replacement/reversion and persistence; no automatic cross-map walks. |
| [DWD #5](https://github.com/fermix42/dwd-exult/issues/5) | Use chunk owner for remote IFIX dungeon metadata; bind ordinary fixups to their one owner map. |
| [DWD #6](https://github.com/fermix42/dwd-exult/issues/6) | Cross-map authored remote view/return, concretely Moon's Eye; reuse native rendering and map selection. |

Normal native viewport rendering needs no restoration abstraction. Prefer existing
map-aware intrinsics, object-origin queries and ordinary usecode changes. Add an
explicit-map query or saved-position enhancement only for a demonstrated gap.
Keep original classifiers, dynamic returns, script creation, schedules and Silver
Seed semantics; use the existing dependency matrices, not a fresh census.

The opening retains initial Avatar/companions, stationary ship/scenery, storm,
equipment exchanges, disappearances, intermediate movements, timing/guards and
final genuine Map00 shore arrival. No sailing implementation for the opening.
Preserve original isolation and actual ingress/egress; test demonstrated unintended
Map01 access without speculative walls or invisible restrictions.

## Complexity removed and remaining risks

| Previous obligation | Revised treatment |
| --- | --- |
| Cropped Map01 with artificial void | Complete original terrain; native renderer. |
| 64-tile envelopes and 174,537 orange contacts | Retired as design prerequisites; targeted candidate comparisons. |
| Viewport-dependent preservation masks and exclusions | No terrain crop or display restrictions. |
| Full ocean delayed until after campaign | Initial native ocean in WP4; detailed coast refinement later. |
| Seams, pursuit/combat across maps, mutable projections | Outside architecture. |
| Parallel teleport routing | Existing Type7/Type11. |

Concrete candidate risks are missing decorative context after unique-object
partition, localized coast joins/water collision, original isolation in complete
terrain, natural opening timing, map-qualified schedules/fixups/queries and remote
camera return. No design check can certify these. Recompute serialized terrain
capacity in WP4; the old 4,250-template dry run belongs to the cropped proposal.

## R3 owner approval — December 6

The owner approved Option A after reviewing actual native roofed/roofless imagery
and original-data links. Preserve the complete turret, snowy mountain setting and
associated dungeon on Map01 at original XYZ; restore ocean in their vacated Map00
allocation as part of the first authorized WP4 candidate. This is design approval
only. No converter, ocean edit, engine change or usecode migration may begin.

The existing proposed selectors already implement this ownership, so their
fingerprints and the 88 native intermap links stay unchanged. T-061 and T-067
remain same-map Type7 links on Map01; no additional two intermap links or turret
walking seam. Option B's old16x16 retained volume is not selected.

“Claw-side” was a provisional project label, not a confirmed original-game name.
The original location classifier/spell reports generic wilderness. The native
scene includes a corpse-to-skeleton trap; retain that original gameplay and its
complete snowy visual setting. The seven review images and11 provenance checks
remain local. The ocean comparison was a raster preview, not a converted render.
See [recorded owner decision](../inventory/approved-r3-option-a.json).

## Remaining consequential owner decisions

| Decision | Recommendation |
| --- | --- |
| R1 | Approve complete selected Sunrise/Balance and detached special/storage allocations on Map01; no reopening Fawn, Monitor, amber or upper-left decisions. |
| R2 | Approve existing exact whole-floor/root/opening extensions and the stated initial ocean stencil/protection rules. |
| R4 | Accept/amend M1. Implementation authorization is separate and is not assumed. |

The sequence after authorization is: demonstrated engine prerequisites; WP4 full
terrain derivation, canonical partition and initial ocean; WP5 native eggs and
map-aware corrections; structural readback; systematic native gameplay/visual
comparisons; fixes; full SI/Silver Seed campaigns; owner gameplay acceptance;
WP7 detailed coastline refinement; WP8 Map00 sailing.

## Validation and local evidence

The execution receipt records exact tested commit/tree and actual structural and
provenance check totals. Existing private selectors are verified by fingerprint;
original imagery/resources remain local. Existing native roofed/roofless atlases
remain useful for geographic review. Their pink/blue/orange overlays describe the
historical cropped proposal and are not current Map01 extents or candidate renders.
No new visualization is needed to explain complete terrain retention.

Converted rendering/collision, natural opening, access, saves, campaign fidelity
and owner gameplay acceptance are NOT TESTED. Successful design checks never
substitute for native gameplay qualification. Stop here for M1 owner review.
