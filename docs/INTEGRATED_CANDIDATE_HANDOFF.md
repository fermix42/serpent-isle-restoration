> **Current milestone, December 8:** owner formally accepts map separation.
> WP6 is complete. The [WP7 native coastline candidate](WP7_COASTLINE_CANDIDATE.md)
> is installed for owner review:100 focused runtime and15 structural checks pass.
> Existing transport-upgraded saves remain compatible; no new game required.
> WP7 acceptance is pending and WP8 sailing remains held. This supersedes older
> pending-WP6/coastline status below.

> **Current WP6 gate (December 7):** bounded map-separation qualification is complete;
> [68 additional runtime assertions and retained evidence](WP6_MAP_SEPARATION_QUALIFICATION.md)
> support explicit owner acceptance, which remains pending. Full campaign automation
> is a later release objective. Official-executable certification remains separate;
> coastline and sailing remain held. This supersedes older campaign-gate/status text below.

> **Superseded installation:** owner playtesting found a companion reunion defect
> in the initial candidate described below. The [focused correction and current
> candidate](COMPANION_REUNION_REGRESSION.md) replace its launch/source/artifact
> references. The earlier results remain historical evidence for their stated
> scope; the earlier opening check did not qualify the later Shamino reunion.

# Native two-map development candidate handoff

WP4 and WP5 have an integrated, isolated local development candidate for owner
review before WP6. M1 is accepted; O1 and R3 Option A remain binding. This is not
full campaign qualification, release readiness or owner gameplay acceptance.
WP6 campaign execution, WP7 coast artwork and WP8 sailing have not started.

Engine build source: `0d00ad3973165b49983bad3a0464445b4e07d4ab` on
`fermix42/dwd-exult`, branch `codex/si-restoration-cli`. The latest engine behavior
unit is `29ad51b89d8dacfb0fcc375d7128fe645752912e`; subsequent changes are native
test/installation tools and receipts. Restoration conversion source:
`6461ad868aa0f821e4a39a948bbcbf7c8f35bae4`, branch
`codex/restoration-baseline`. Later documentation commits do not change these
source/artifact identities.

The exact clean-source ordinary Release/x64 build produced Exult.exe SHA-256
`aa77323bd578a19e599699e78a235e371f8cebaa84121fc217f88977a030b4a3`.
The 296-file candidate manifest SHA-256 is
`f32456a8e36ed7b51db6f92248840f1ca2f558ce9561073648bf0dc596f3e4c5`.
No release tag, default-branch merge or binary publication was performed.

## Local installation and launch

From the DWD checkout, the final isolated application is
`test-output/restoration-installed-candidate-c`. Run its
`Launch-Restoration.cmd` to open the normal Exult.exe with the conventional
`sirdev` mod. It contains the same ordinary executable/build, nine normal DLLs,
three required engine data bundles and the native patch under
`mods/serpentisle/sirdev/patch`. This is not a second engine build.

The installation uses the owner's lawful original SI directory only as a
read-only asset input. Its portable configuration, gamedat and saves belong under
the isolated application root. It starts a fresh campaign; no player save or
configuration was imported. Do not copy original, SI Fixes or older-partition
saves into it. Native preflight rejects incompatible saves before extraction.
Audio is disabled in this disposable review configuration; no audio/listening
acceptance is implied. The normal visible launcher has not been operated by
desktop automation. Installed mod loading and native gameplay were exercised
through explicitly activated CLI mode in fresh disposable run directories.

## Reproduce conversion and validation

Keep the existing lawful original resources, approved private selector bundle
and read-only inventory fixtures local. Their hashes are checked against the
accepted inventories; the repository deliberately does not distribute original
resources, extracted Usecode or raw fixtures. The existing owner environment uses
`test-output/si-visible-surroundings-final-20261206` and
`test-output/si-readonly-inventory-20261204` beneath the DWD checkout.

From `restoration/serpent-isle-restoration`, with `EXULT_TEST_SI_PATH` pointing to
the lawful installation, use a fresh output name each time:

```powershell
python tools/build_candidate.py --static "$env:EXULT_TEST_SI_PATH/static" --private-selectors ../../test-output/si-visible-surroundings-final-20261206 --fixtures ../../test-output/si-readonly-inventory-20261204 --engine-source ../.. --output ../../test-output/my-fresh-candidate-a
python tools/build_candidate.py --static "$env:EXULT_TEST_SI_PATH/static" --private-selectors ../../test-output/si-visible-surroundings-final-20261206 --fixtures ../../test-output/si-readonly-inventory-20261204 --engine-source ../.. --output ../../test-output/my-fresh-candidate-b
python tools/validate_candidate.py --static "$env:EXULT_TEST_SI_PATH/static" --private-selectors ../../test-output/si-visible-surroundings-final-20261206 --fixtures ../../test-output/si-readonly-inventory-20261204 --engine-source ../.. --first ../../test-output/my-fresh-candidate-a --second ../../test-output/my-fresh-candidate-b
```

The final checked outputs are `restoration-integrated-candidate-c` and `-d` under
`test-output`. They have identical 296-file patches and manifests. The manifest
includes actual output hashes, native world summaries, generator files,18 input
inventories, engine code-generation inputs and ABI2 partition identity. Component
reports retain detailed original input and identity reconciliation. The installed
Usecode is the sparse patch; accepted DWD calendar/light and copy-protection
overrides950/98C remain active.

To create another isolated installation from the DWD checkout:

```powershell
python tools/test_cli/install_restoration_candidate.py --candidate test-output/my-fresh-candidate-a --output test-output/my-fresh-isolated-install --game-path "$env:EXULT_TEST_SI_PATH"
```

## Implemented engine dependencies

| DWD issue | Implemented behavior | Focused native evidence |
|---|---|---|
| 2 | Partition compatibility preflight before extraction; native persistence |47 checks, plus3 installed real-save refusal checks |
| 3 | Validated original NPC map assignment before first placement; unique global IDs |20 checks; integrated356-ID observations |
| 4 | Map-aware original/replaced/reverted duties, pending routes and save sidecar |36 checks including actual arrival/persistence |
| 5 | Owning-map dungeon/ice/light metadata and native fixups |11 metadata and10 fixup checks; actual converted Silver Seed lever observed |
| 6 | Native remote target-map view and Avatar return without Avatar movement |13 checks, including equalXYZ/different-map return |

The demonstrated detached-scene requirement also has a narrowly opt-in fifth
`find_nearby` map argument. Seventeen native checks pass; six further checks
execute original shared7B2 scene creation and duplicate prevention remotely in
both directions. No optional nearest/find_object API, replacement renderer,
continuous walking seam, pursuit/combat system or parallel egg routing was added.

## Structural and native results

[Integrated structural receipt](../validation/integrated-candidate-structural.json):
**59/59 PASS** (13 terrain/IFIX,19 initial-world, 16 Usecode and 11 composition).
Map01 retains all 9,437,184 original terrain cells and the original terrain pool
prefix. Map00 changes exactly 3,000,606 approved cells; 6,436,578 other cells remain
unchanged. The native pool has 3,147 templates, within 65,536 capacity.
All 71,986 IFIX and 36,400 IREG records reconcile uniquely, including containers
and 27 nested barge attachments. Native opaque actor/global resources remain once.
There are 356 NPC map assignments and 581 original duty assignments.

Transition accounting is88 native Type11, 62 ordinary Type7 onMap00, 162 ordinary
Type7 onMap01, eight original matched markers and two original unmatched no-ops.
Only the reviewed native egg type/map bytes change. T-061/T-067 remain original
same-map Type7 onMap01. All263 movement sites are accounted: 261 qualified and two
reviewed dormant8F2 sites preserved byte-identically. 113 direct9AC callers carry
map provenance. Original predicates, strict geographic boundaries, return codes
and fallbacks remain; independent readback checks all 9,437,184 policy cells.

[Integrated native receipt](../validation/wp4-wp5-integrated-execution.json):
**23/23 PASS**. Four opening assertions cover initial Map01 staging, original
dialogue acknowledgements, genuine Map00 arrival and save/load. The original
478,2483,0 start and398,2483,1 intermediate stage precede real walking to the
original 759 trigger and final592,2527,0 arrival. No checkpoint, teleport or forced
quest state substitutes for this opening.

Eight travel/identity checks cover actual native T-145/T-107 bidirectional travel,
save/load on both maps, 356 unique actors and T-067 snowy allocation return.
Entrance proximity setup is explicitly synthetic; native walking/egg activation
and arrival assertions are real. Eight environmental checks cover original shore
terrain, ocean collision, unique T-067 ownership, native Silver Seed lever fixup,
view preservation and original lift prerequisite guard. Three checks reject a
real ordinary SI save before any gamedat file/directory replacement while retaining
Avatar state. Two bounded void endpoints also have blocked destinations and no
native route; these are observations, not a global access proof.

Ordinary regression checkpoint: **BG8/8 and SI10/10 PASS**. These and earlier
focused subsystem evidence are retained; there is no broad regression after each
edit. [Exact clean-build receipt](../validation/clean-build-execution.json) adds
eight native travel/identity/save checks on the exact final executable. Its new
binary hash follows the clean-source link; C++/headers/build-project sources are
unchanged from the earlier integrated engine. This is source-based evidence
reuse, not a claim that both executable files are byte-identical.

## Actual local native visuals

`test-output/restoration-candidate-visual-review-20261206-a/index.html` contains
four 6144-pixel-wide full-world maps and six detailed paired roofed/roofless
comparisons: snowy turret/dungeon, opening shores and Sunrise/Balance. Detailed
Map00/Map01 panels have identical geographic extents and native 8-pixel tile scale.
All derive from 576 actual 2048×2048 native `--buildmap` exports, not concept art.
The export resource content is identical to the final candidate except partition
marker metadata; initgame IREG members and every rendering resource are identical.
Raw exports and provenance remain under `test-output/restoration-cli/exports`.
All copyrighted imagery stays local. Static exports omit actors; they do not
certify every lighting/roof/time-of-day situation.

## Corrected defects and remaining limits

Implemented corrections address active-map dungeon writes, wrong-owner native
fixup searches/moves, original new-game NPC map0 forcing, mapless duty comparisons
and persistence, cross-map camera selection/return, authored movement destination
selection, captured/packed return maps and classifier allocation ambiguity.
The759 shore transfer and Sunrise implementation binding follow the already
approved geography; no new owner geography choice was made. Sparse patch output
prevents shadowing accepted DWD native overrides. Installed mod compatibility
metadata was corrected before launch passed. Test-harness errors (premature opening
completion, navigation bounds, entrance lift 0 versus 1 and legacy frame masking)
are retained as failed attempts; they are not hidden or counted as PASS.

No unresolved failure remains in the stated focused/integrated checks. This does
not mean every original branch is qualified. Full Moon Eye sequences, all packed
return/quest arms, every NPC story/schedule interaction, original Silver Seed
unlock/lift ride and full expansion progression, campaign-wide access isolation,
all viewport/roof/weather combinations and human gameplay/listening remain
unqualified. The original arbitrary computed entry into dormant 8F2 remains
unproven. No quest flags or prerequisites were forced to certify these behaviors.

Initial native ocean is functional and follows the exact approved stencil. It
has visibly plain fill and texture/edge discontinuities; detailed artistic coast
refinement remains WP7. All five native barge assemblies remain onMap00; the
opening ship remains a stationary set piece. No Map01 player-sailing or WP8 system
was implemented. Normal configurations, installed mods/audio and player saves are
outside the isolated candidate; original source hashes remain unchanged.

## Proposed WP6 qualification, not started

1. Owner review of this installation and actual geography; retain the exact
   engine, patch, input manifests and baseline receipts. Decide whether to
   authorize WP6; no additional geographic/architectural decision is requested.
2. Fresh ordinary SI reference and restoration campaigns, with saves isolated
   by game/mod/partition. Compare original story/control/equipment/timing through
   the full opening and Monitor/Fawn/mainland routes. Never exchange incompatible
   saves or force quest/control flags.
3. Follow original quest access through relocated dungeons/special environments,
   T-061/T-067, native marker/no-op cases, party transitions and original barriers.
   Use structured native identities, pathfinding and legal input ownership;
   capture native visuals for art, roofs, lighting, weather and UI comparisons.
4. Qualify Moon Eye/remote cameras, shared helper callers and packed/dynamic
   returns through original branches; qualify NPC original/replaced/reverted
   schedules with Wait, party, dead, combat and story guards intact.
5. Qualify the complete Silver Seed route through original prerequisites,
   ring/iron-maiden/lift mechanisms and save/load, then remaining campaign arcs
   and ending. Record PASS/FAIL/NOT_TESTED per original branch and actual arrival.
6. Run relevant save/collision/access regressions at meaningful chapter or
   subsystem checkpoints. Fix demonstrated defects, rerun affected checks and
   reuse unaffected evidence. Do not restart M1 or start WP7/WP8 during this work.
7. Present the campaign evidence and remaining human gameplay/listening gates
   for separate owner acceptance. No release or public-default merge follows
   automatically from qualification.
