# Stock Exult implementation under issue12

Owner authorization December6 changes the target to zero required engine changes.
No additional production engine changes or upstream proposals are authorized.
The corrected DWD candidate and owner saves remain separate and preserved.

## Owner clarification: compatibility testing host

Use the existing automated CLI in a separate worktree based on
`dcf7e4f9f1ffd7a6b02cfbf27235de155ddb3b62`. This revision contains the existing
CLI and precedes Restoration production changes. The baseline tree has no
`mod_partition`, `mod_actor_maps` or `mod_schedule` production files; subsequent
history introduces the map/dungeon fix, owner-specific fixups, camera changes,
map-aware schedules and extra query argument. Retain the ordinary build workflow
with separate baseline outputs to preserve the working executable.

Newer CLI-only observations are permitted. They must report native state without
adding restoration behavior; stock mapless schedule fields must remain mapless.
Do not use desktop gameplay control or build another testing framework. Check
intrinsics, formats and behavior against official source and exclude unrelated
DWD enhancements from requirements. CLI-assisted compatibility testing is the
development gate; final verification on an official executable remains a distinct
owner manual acceptance gate. The downloaded official binary is retained locally
for that later gate, not a prerequisite for automated development.

The first native-data prototype passed four actor-readback assertions and eight
natural opening/reunion/save assertions in the *current* auxiliary DWD host with
private metadata removed. These are preliminary auxiliary receipts, not results
from the clarified baseline. Requalify relevant behavior against the baseline.
Its ordinary generated DWD Usecode remains byte-identical to the preserved
candidate. The separate prototype has ordinary schedule/query argument counts,
Shamino's transfer at his original immediate schedule activation, and preapplied
native static fixes (three removals and the Silver Seed lever relocation).

Baseline build and requalification now pass: eight assertions in
`stock-baseline-native-handoff-a`, using the same CLI scenario, no desktop control,
teleports or forced party membership. The natural opening/storm places Shamino and
Iolo onMap0, removes Dupre normally, allows physical Shamino reunion through original
dialogue, and preserves the reunion through bow-area walking and save/load.
See `validation/stock-baseline-companion-reunion.json`. Host production code is
unchanged from the pinned baseline; `e74874694` adds CLI-only observations/build
registration. This is CLI-assisted compatibility evidence, not official acceptance.
`validation/stock-prototype-native-interface.json` records native argument counts
and provenance. Remaining scene/dungeon/schedule/environment/identity work is open.

The existing representative transition scenario also passes eight baseline
assertions (`stock-baseline-transitions-a`): T145 Map0-to-Map1 and T107 return
arrivals, native save/load on each map, all356 identities retained, and T067 within
the snowy Map1 allocation. Entrance teleportation is explicitly synthetic setup;
the subsequent movement and egg arrivals are real native actions, not a campaign
completion claim. See `validation/stock-baseline-transitions.json`.
The existing scenario now accepts a patch path and mod identity so the same tests
can run conventional prototypes without depending on an installed DWD candidate.

Schedule work must include the initial-map/later-duty differences already present
in the accepted inventory (notably Hawk, Ded_Automaton and Sabrina), in addition
to authored runtime replacements. No actor has multiple destination maps within
its original schedule list, but initial placement and a later duty can differ.
Native Wait placeholders are not physical arrival targets. Ordinary mapless
schedules alone do not establish faithful map handoff for these cases. Investigate
activation-time native scripting rather than declaring an engine requirement or
moving actors eagerly at future-duty assignment.

## Native startup handoffs and helper returns

Direct preserved-candidate versus baseline observations demonstrated two startup
map mismatches: Hawk and Ded_Automaton reached correct original duty XYZ on the
wrong map. Sabrina remained correctly in Wait. The stock initializer now invokes
a native helper once at the original opening egg's6CB entry. It preserves live
XYZ, changes only the two duty maps and activates their ordinary schedules.
A function-owned persisted static prevents reapplication; no new egg, original
quest flag, actor identity, dialogue branch or future-duty assignment is changed.
Both actors are far outside the visible opening allocation during initialization.
This is initialization of original offscreen duties, not a delayed-duty teleport
at assignment. It remains implemented entirely in conventional mod Usecode.

PrototypeC passes five startup/persistence checks, matching all356 actor identity,
map, active/unused, party, visibility, placement-validity, shape, inventory-count
and schedule-state fields against the preserved reference at initialization.
Opening Avatar XYZ/map and control state match as well. Native save/load is tested
after the original scene releases control; an earlier attempt was correctly
refused during owned context and is retained as FAIL, not reclassified as PASS.

The existing shared-helper scenario passes eight checks with native four-argument
schedules: actual9AC positive/negative-X capture behavior on both maps, equal-XYZ
map changes, and persisted return maps in both directions while Avatar remains
on the other map. This synthetic mechanism fixture is not campaign progress.
The natural opening/storm/physical Shamino reunion scenario was revalidated onC
and passes eight checks. See `validation/stock-native-startup-and-returns.json`.
Future duties and remote scene contexts still require their own validation.

## Static fix correction and native environment evidence

PrototypeD corrects the earlier second-instrument omission. The original692/frame0
record is at35,1954,lift2 (`u7ireg54:000A76`), although the native fixup's query
uses lift0: its XY search ignores Z. The previous strict XYZ match incorrectly
reported absence. Earlier receipts are preserved as history, superseded by this
correction. No terrain change is needed. Static preapplication now removes four
original IREG records and moves the original Silver Seed lever, preserving quality3.

Baseline environment comparison against original-game resources passes eighteen
assertions with native active-map destination loading: five terrain/dungeon sample
pairs, four removals, corrected lever placement, actual lever activation matching
the original5-to-4 frame change at lift2/quality3, and lever/dungeon persistence
through save/load. Setup teleports are synthetic entrance setup; this is native
mechanism validation, not campaign progress. Native startup checks onD also pass.

The separate inactive-load probe fails four dungeon metadata comparisons
(original lift5 versus missing0), plus the now-corrected instrument omission inC.
It is retained as FAIL. This identifies an active-owner loading constraint, not
yet a demonstrated unavoidable mod blocker. Native destination-first loading
works without engine changes; remote query/camera execution contexts still need
their own tests and native alternatives. Do not hide the inactive-loading failure
or conclude active-map tests establish all remote scenes.
See `validation/stock-native-environment.json` for both passing and failing scopes.

## Actual original camera path and native viewer alternative

Original Monitor crystal-ball use now reproduces a genuine cross-map failure:
the original script creates its Map1 target while the native camera continues
viewingMap0 with Avatar unchanged. A separate `display_area` prototype can select
Map1 without moving Avatar, but restoresMap0 at modal dismissal and does not yet
preserve original live scene behavior. It is not integrated into PrototypeD.
See `docs/NATIVE_CAMERA_REMAINING_CASE.md` and
`validation/stock-native-camera-case.json` for exact scope and failed assertions.
`tools/prototype_native_viewer.py` reproduces the isolated native alternative.
This is not a production-engine proposal or a claim all native alternatives are
exhausted. Continue independent compatibility implementation; do not move Avatar
or duplicate the canonical scene to silently weaken fidelity.

## Owner-directed practical camera continuation

The native alternatives were not exhausted. A live original/candidate comparison
now passes ten checks for the Monitor starfield vision using an explicitly
experimental native context composition. It preserves the original route, animated
scene/event progression, timed return, visible Avatar position/map, original flags,
party state and repeat after save/load. The helper's transient internal map selection
is documented, not hidden; additional site/egg/interruption coverage is pending.
See `docs/NATIVE_CAMERA_EXPERIENCE.md` and `validation/stock-native-camera-experience.json`.

Native generation now works from original assets plus official1.12.1 opcode and
intrinsic headers without a DWD candidate/source dependency. Its293 resources match
the earlier tested conventional prototype byte-for-byte before the experimental
camera addition. The camera profile's function bodies match the tested prototype.
An isolated official runtime/mod installation exists without launching the desktop.
See `docs/NATIVE_BUILD_AND_PROFILE.md` for reproduction and the explicitly weaker
native save-isolation guarantee requiring owner review.

## First implementation checkpoint

The official Windows 1.12.1-1 installer was obtained through the official download
site and extracted without executing its installer. Its x64 executable reports:

- Exult 1.12.1, tag `v1.12.1`.
- Source revision `cacb4f584901dab59ff288c750d3622d3378435b`.
- Build March27,2026, GCC15.2.0.
- Installer SHA256 `90f5495e7810d1ef847191779420f2abb93e56ebb99bd198ad3a374dd74c56db`.

`tools/prepare_stock_runtime.py` reproduces selection of the extracted official
x64 files into a fresh directory and records their hashes and actual version
output. It does not copy saves/configuration or install into an original game.
Version execution passes; gameplay remains **NOT TESTED**.

`tools/stock_initial_actors.py` implements format-aware conversion of original
SI actor headers to ordinary Exult patch-initgame semantics. It normalizes the
reserved extension fields which original first-load code ignores, sets the native
map byte, preserves original identity/position/attributes and copies inventories
byte-for-byte. Initial local parsing covers356 actors,45292 bytes and3636 unchanged
inventory bytes. This is a structural prototype, pending native runtime readback;
it is not yet the integrated stock gameplay candidate.

The official-hosted U6 Remake1.3 package has been obtained locally. It contains
conventional initgame, Usecode and multiple native map resources. No `.uc` source
files are bundled. Inspect native resource/compiled behavior examples without
publishing extracted game resources or claiming unexamined techniques work here.

## Current development evidence and remaining acceptance

The pinned CLI baseline now has passing natural opening/reunion, native initial
actor state, shared returns, transitions, both-map saves, environment/static fixes,
Silver Seed lever and Monitor live-camera evidence. See the individual validation
receipts for exact bounds; these do not certify full campaigns or official binary
acceptance. The static removal count is four (the native query for shape692 uses
XY and finds its original Z2 object); the earlier three-removal description above
records an incomplete initial analysis, corrected by the environment receipt.

The native camera context helper additionally passes26 synthetic boundary checks.
Original7B2 passes six native-context checks, including duplicate prevention on
both maps without a fifth query argument. All eight placed ball/mirror origins
pass the bounded opposite-owner egg audit. See `NATIVE_CAMERA_EXPERIENCE.md`.

Remaining work includes future duty timing, complete72B/7B2 callback contexts,
representative additional original camera sequences and interruption boundaries.
Standard mod identity/save isolation has weaker protections than the private ABI;
retain that difference for owner review. No demonstrated unavoidable stock blocker
has been established. Full campaigns, coastline refinement and sailing remain
outside this implementation scope. Official executable acceptance remains a
separate owner gate after CLI-assisted development.

## Hawk's authored activation boundary

A focused execution of the original428:285..2A2 assignment/activation block,
using Hawk's naturally initialized Map01 state, demonstrated a stock-only defect.
The ordinary four-argument assignment correctly leaves current XYZ/map and duty
unchanged. Its later29E run_schedule reached1283,2247,0 onMap01 instead ofMap00.
This branch has no preceding original placement (the other Hawk branch does).

The native profile now selects the actor's Map00 at428:29E, preserving liveXYZ,
immediately before the original run_schedule. It skips the move if already on
the target map. It does not move at assignment or alter story guards/duty timing.
The production emitter passes five focused boundary/save assertions. The fixture
executes the original block with an authored acknowledgement between assignment
and activation for observation; it does not claim the full Hawk quest was played
or force original quest flags. Failed fixture/prototype attempts and the actual
unfixed failure are retained separately.

Candidate I includes this correction plus17 native mirror target placements.
OnlyUsecode changes; official generation/installation and API source receipts are
in `validation/stock-native-candidate-i.json` and
`validation/stock-official-1.12.1-api-contracts.json`.

## Deferred holding and real dismissal/rejoin

Native daily scheduling already excludes Wait actors; native duty lookup also
excludes party members and dead actors. Do not create a new scheduler based on
the assumption that assigning a future duty activates it on the next clock tick.
The stable1.12.1 Wait-clock body matches the CLI baseline after formatting/comment
normalization; the expanded API receipt now passes26 source-contract checks.

`native-deferred-wait-d` passes six focused assertions. With explicitly synthetic
registered-actor placement, original9AC parks an eligible potential companion in
Wait onMap01 and retains the later2428,1124 Map00 fallback without moving early.
The state survives a real three-hour `advance_time` intrinsic and native save/load.
An actor outside the original98D eligibility list retains its existing duty list.
The list is a fixed set of potential companions, not current party membership.
No party or quest flags are forced. This uses ordinary native time progression,
not the DWD Native Wait gameplay feature.

`native-companion-dismissal-c` passes13 checks using retained naturally reunited
Shamino saves. After a synthetic approach transfer, actual original leave/Yes/bye
dialogue dismisses him locally. Source chooses loiter12 and captured currentXYZ,
not Wait15 or an immediate inn relocation. Candidate matches onMap01. Native
save/load preserves dismissal and duties; original join dialogue restores his
physical party presence onMap01. Original quest-flag changes match in both phases.
No reunion, party membership or quest state is fabricated for this scenario.

The sanitized receipt retains incorrect fixture assumptions and UI handling
attempts separately: `validation/stock-native-deferred-and-dismissal.json`.
These mechanisms do not certify every later story release or resurrection branch.
Candidate I itself is unchanged by this added coverage.

## Handoff audit follow-up

A focused native collision comparison adds72 static samples across three selected
relocated dungeon areas:32 blocked and40 clear, with three actor-occupied centers
explicitly excluded. All source/candidate ground and collision results match.
The save-isolation test demonstrates a separate limitation: manually copied base
SI saves share this candidate's `SILVER SEED` identity and load without warning.
Changing identity reaches a cancellable native prompt, but does not create mod ABI
protection. These are ten diagnostic assertions, not acceptance of foreign saves.
See [the requirement-by-requirement handoff](NATIVE_PORTABILITY_HANDOFF.md).
