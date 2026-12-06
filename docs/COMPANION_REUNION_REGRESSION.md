# Companion storm and reunion correction

Owner playtesting found the first gameplay regression after the initial candidate
handoff. The earlier opening check stopped at the Avatar's genuine-shore arrival;
it did not qualify the subsequent companion reunion. That coverage gap allowed
incorrect companion schedule maps into the handed-off candidate.

Issue: [#11](https://github.com/fermix42/serpent-isle-restoration/issues/11).
The original candidate and all owner saves remain untouched. A private,
hash-verified snapshot preserves 309 save/gamedat/configuration files. Diagnosis
loads disposable copies only; the original files still match their captured hashes.

Correction source: `4c1299970131a7921d96b21f07fbf363bdba7167`.
Native diagnostics/test source: `4a2c7abc8c02f215c80116f88f25de3e22c0b015`.
Installed Exult.exe SHA-256:
`6ceafea14ed70fed6d422416f8ce22ee55729833d507b046fe2ca7e6bdfbc284`.

## Actual owner-save state

The Avatar is on Map00 at (644, 2678, 0). Native global actor inspection reports:

| NPC | Map / XYZ | Party / visibility / placement | Schedule |
|---|---|---|---|
| 2 Shamino | Map01 / 607,2611,0 | Not in party; invisible flag 0; valid placement; alive; unused 0; dont_move 0 | Talk 3; live duty607,2611,0 Map01; pending map-1 |
| 3 Iolo | Map01 / 1064,2503,0 | Not in party; visible flag state; valid placement; alive | Patrol 29; live duty1064,2503,0 Map01 |
| 1 Dupre | Map-1 / 4080,4080,0 (native invalid sentinel) | Not in party; intentionally unplaced; alive | Wait 15; original 0,0 placeholder incorrectly assigned Map01 |

Shamino is not missing from the global registry or hidden by his invisible flag.
He is physically in the wrong world, so native Map00 rendering cannot show him.
The original bear-area script can address him by global NPC identity and produce
his bark even though his Talk schedule cannot reach the Avatar on the other map.

## Cause and correction

Original storm function 759 removes all three companions from the party, puts
Dupre into Wait and removes him, assigns Shamino a Stand 10 duty at607,2611,0 and
assigns Iolo a Patrol 29 duty at1064,2503,0. It moves Iolo there and runs the duties,
then transfers the Avatar to the genuine shore. Initial companion staging on
Map01 is intentional; these later destinations are authentic Map00 locations.

759:287 and759:2A4 omitted the native destination-map argument. The engine retains
`actor->get_map_num()` when that argument is omitted, so these replacements were
bound while the companions still owned Map01. Iolo's already-qualified Map00 move
was subsequently undone by running his Map01 duty. Shamino reached the sameXYZ
on Map01 instead of his Map00 reunion location. This is a restoration call-site
defect; the ordinary native default is unchanged.

Both calls now supply explicit Map00 through the existing optional sixth schedule
argument. Original arguments, coordinates, lifts, type/time, guards, callbacks,
random draws, script ordering and timing remain intact. The bear-area 7AE script
and original 402 conversation/Talk logic remain original, except for qualifying
Shamino's later authored replacement schedule.

The equivalent companion reunion/dismissal assignments are also audited:
401:22E (Dupre),402:290 (Shamino) and already-qualified403:341 (Iolo) all assign the
original 2428,1124 tavern duty to Map00. No global map inference or party workaround
is introduced. Dupre's intentional removal remains unchanged; Iolo's original
Map00 placement and patrol are restored. This audit does not claim complete
later-campaign Dupre/Iolo reunion qualification.

The earlier schedule design was right about Shamino's Map00 Wait anchor. The
owner-directed inventory had incorrectly treated the original 0,0 Wait placeholder
as a geographic point in a Map01 allocation. Dupre had the same error. Original
rows 0 and 1 now retain Map00, reducing Map01 original-duty rows from 77 to 75 and
increasing Map00 rows from 504 to 506. Initial companion actor maps remain Map01.
Wait is non-operative; this metadata does not place an actor at0,0 or authorize
travel. Correcting Wait alone would not fix the storm: runtime replacement uses
the actor's current map, independently of that original placeholder. The explicit
runtime Map00 assignments are the direct gameplay correction.

## Validation and corrected candidate

Original lawful SI resources and the corrected restoration use the same ordinary
DWD Exult executable and identical natural southbound route. Both complete the
initial opening, real walking to the storm trigger, storm/equipment sequence,
genuine-shore arrival, original wizard scene and quiz, then walk toward the bear
skeleton/magic-bow area. The accepted quiz helper's correct defaults are confirmed
through its native checkmark. Quiz code is unchanged. Dialogue uses legal native
acknowledgements/answers; the actual reunion uses original NPC conversation/party
logic. No checkpoint, teleport, fabricated inventory, forced flag or party setter
substitutes for this progression.

**Original 8/8 and corrected 8/8 native assertions PASS.** Shamino physically reaches
the Avatar, joins, remains present at the owner-reported bow area and stays joined
and visible through native save/load. Both runs end with Shamino on Map00 near the
Avatar at (644, 2675, 0), Follow_avatar 31, in-party 1, invisible 0 and valid placement.
Dupre's original removed Wait state and Iolo's Map00 placement/duty match the
original. A transient Walk_to_schedule 32 before Shamino reaches his authored
stand point is permitted native behavior, not a requirement to teleport him.

Two fresh final conversions match. **59/59 structural checks PASS**, including
all original world identities, native schedule arity/argument accounting, branch
targets and sparse-patch preservation of accepted native overrides. The final
manifest SHA-256 is
`f31e949a7ad8262d24430885f175fbfc75757f1496bd7447c3866d32bf294f5f`.
The native-tested and final conversion gameplay resources are byte-identical;
only partition marker metadata differs after the summary inventory was reconciled.
See [curated receipt](../validation/companion-reunion-correction.json).

The corrected isolated local application is
`test-output/restoration-companion-fixed-candidate-a` under the DWD checkout.
Use its `Launch-Restoration.cmd`. It contains the new patch and the ordinary
executable with read-only NPC diagnostic fields. The earlier owner installation
is preserved separately. **Start a fresh game:** older candidate saves contain
the incorrect live schedule maps and have a different partition fingerprint.
Three installed-package checks also pass: correct initial actor/Wait metadata,
atomic rejection of the older owner partition, and preservation of Avatar/input
state after refusal. No save migration or one-off actor repair has been applied. The preserved owner
save remains available for diagnosis with the original candidate.

Full campaign fidelity, later companion quest arcs, WP7/WP8 and release acceptance
remain outside this focused correction. Earlier failed harness attempts are
retained locally and are not counted as successful validation.
