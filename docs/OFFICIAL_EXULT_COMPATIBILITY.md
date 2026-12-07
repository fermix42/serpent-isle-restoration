# Official Exult compatibility: permanent objective and focused audit

Owner decision, December 6, 2026: Serpent Isle Restoration is intended to be a
standalone mod for official Exult.
[Tracking issue12](https://github.com/fermix42/serpent-isle-restoration/issues/12). DWD Exult is a development/reference host,
not a required product dependency. The current working candidate is preserved.
This audit changes project requirements and the compatibility strategy; it does
not replace validated resources, weaken fidelity/save protection, alter geography
or claim a completed portable implementation.

## Present status and historical audit

The Fawn crash correction is now implemented through native mod resources and
Usecode, with no additional engine requirement. All required intrinsics exist in
official1.12.1; older CLI-baseline and installed-DWD checks are distinct from the
still-pending official-executable/manual acceptance gate. See
[native transport correction](NATIVE_TRANSPORT_CACHE_CORRECTION.md).

Native candidate K is now generated independently from official1.12.1 headers
and installed beside an unmodified official1.12.1 runtime. It contains293
conventional resources, no private metadata and no extra schedule/query arguments.
Pinned pre-Restoration CLI testing covers the documented native mechanisms; final
official-executable owner acceptance is pending. See `NATIVE_BUILD_AND_PROFILE.md`
and `validation/stock-native-candidate-i.json`.

The following initial audit describes the separately preserved DWD candidate,
not the native package. Its historical failures remain evidence, not current
native runtime dependencies.

Audited unmodified official upstream source at
[`2326d68dceb10839f2c63f01493736df2953e840`](https://github.com/exult/exult/commit/2326d68dceb10839f2c63f01493736df2953e840),
whose configure version is 1.13.1git. The currently published stable reference is
[official v1.12.1](https://github.com/exult/exult/releases/tag/v1.12.1).
The audit pins 21 upstream Git blob identities and passes 19 read-only source
checks. It also verifies all 296 preserved candidate resource hashes.
[Source receipt](../validation/official-exult-source-audit.json).

**The current candidate is DWD-validated, not certified for unmodified Exult.**
Unmodified upstream was not built or run in this audit. Source inspection is not
a runtime PASS. In particular, stock code can ignore extra intrinsic arguments
rather than reject them; successful loading is not evidence of equivalent play.

The current candidate uses `sirpart.dat`, `sirnpc.map`, `sirsch.map` and
`sirsched.dat`, the sixth schedule argument and fifth nearby-query argument.
Official source does not implement that protocol. Its existing mod descriptor
version is not a capability certificate. Keep this development package labelled
with its actual tested engine; do not advertise it as an official-compatible
release merely by changing its version string.

## Dependency classification

Categories: A = existing native functionality; B = ordinary mod data/Usecode;
C = genuinely missing generic engine capability/correction. A conditional C is
not permission to require or implement it without demonstrated gameplay need.

| Existing dependency | Classification and minimum-dependency strategy |
|---|---|
| DWD#2: save compatibility | B for implemented conventional mod/save identity and isolated directories. Native IDENTITY allows wildcard/"Open anyway"; same-base SI saves also match SILVER SEED identity and demonstrably load without a warning when manually copied. This is not equivalent to non-overridable partition/ABI validation before extraction. The owner accepts this conventional native limitation. Require a fresh game, keep foreign save imports unsupported and do not introduce a new engine guard. See `NATIVE_BUILD_AND_PROFILE.md` and the ten-check diagnostic receipt `stock-native-save-identity.json`; the native save-policy decision is accepted. |
| DWD#3: initial NPC maps | B. Generate a conventional Exult-format initial `npc.dat` inside mod `initgame.dat`, with native map fields and semantic identity/inventory reconciliation. Official patch-initgame startup is the ordinary mod path and does not apply original-game map0 forcing. Raw original records cannot simply have their map byte patched: original-only normalization and reserved/extended fields differ. This replaces the reason for `sirnpc.map` and original-byte special detection. It requires deterministic format-aware generation, not a played campaign save used as initial state. |
| DWD#4: schedules, local/one-map duties | A/B. Initialize the actor on its correct map; use ordinary schedule records and original four/five-argument calls. Explicit native movement at an existing authored transfer can make later ordinary schedules operate on the right map. Remove needless sixth arguments per proven call-site contract. |
| DWD#4: genuine mixed-map duties, delayed/restored targets | Native activation-boundary implementation remains the target. No original NPC has multiple map destinations within its initial schedule list; initial placement versus active duty mismatches are corrected through ordinary opening Usecode. Native shared captures/returns pass tests without sixth arguments. Hawk now selects Map00 at its original428:29E activation, preserving assignment timing and liveXYZ; five boundary/save checks pass. Other deferred fallback contexts still need coverage; do not infer an engine requirement from mapless records alone. |
| DWD#5: owning-map dungeon/ice/light metadata | Open native loading-context constraint. Inactive-map IFIX diagnostics fail four original dungeon comparisons; active destination-first loading passes. Evaluate native activation ordering/context selection in genuine scenes before classifying an unavoidable requirement. No production engine correction or proposal is authorized. |
| DWD#5: original hardcoded fixup relocation | B, implemented: preapply four original removals and the Silver Seed lever move in native IREG. Eighteen scoped environment/mechanism assertions pass, including native lever operation and save/load. No Map01 engine registrations or runtime patch-lookup dependency is required for these static fixes. |
| DWD#6: remote actor/object camera and return | A/B experimental native composition now passes the original Monitor vision's full live cycle, route/animation/timing, quest/control/party preservation, menu interruption and repeat after save/load. It uses an uninterrupted documented map-selection/Avatar-ownership restoration helper and retains original native camera/event behavior. `display_area` was also practically compared, not rejected solely on source internals. An original Map01 mirror now views authored Map00 and returns normally, including random repeat and save/load, after qualifying17 native target creations. Other sites and egg/action boundaries remain pending. See `NATIVE_CAMERA_EXPERIENCE.md`; no engine change or external-assistance recommendation is made. |
| DWD#6: extra four-element `view_tile` form | Not established as a minimum requirement. Existing authored camera dependencies use native actor/object targets; do not mandate an unused coordinate-view extension or introduce a new engine API. |
| Fifth `find_nearby` argument in 12 rewritten scene calls | B for calls whose original event/camera context guarantees the scene is the active map: retain ordinary native queries. Genuine foreign-map or unloaded-map searches would be C: a generic explicit context/load contract. The 17 API and 6 synthetic remote-handler checks establish that the extension works, not that every original call needs it. Do not make it an official minimum merely on that evidence. Complete the bounded 72B/7B2 context checks and original-scene tests before retaining a new API. |
| Type11, coordinate moves, creation, captured/packed returns and classifiers | A/B. Official Exult already supports multimap eggs, `[x,y,z,map]` movement/placement, `get_map_num`, native saved-position maps, ordinary extended Usecode and persisted function statics. Retain the authored mod rewrites and unique world identities; no parallel transport/return/classifier engine subsystem is required. |
| DWD CLI, portable installer, audio, calendar/quiz helpers | Development conveniences or independent features, not Restoration runtime requirements. Official acceptance cannot depend on the DWD CLI or its correct-default quiz helper. Do not copy unrelated fork features into the mod or make them prerequisites. |

### Why object-origin queries are not a complete replacement

The later bounded72B audit concerns the Sunrise Isle / Balance puzzle sequence
involving the Eye of Order, not Iolo's Fawn trial or the Avatar's Moonshade trial.
It passes six source-contract checks: all ten queries
take current itemref directly; all four literal self callbacks target Avatar;
there are no direct extern callers; the one original Map01 entry uses native
object-placement criterion. After the outbound move, callback itemref is Avatar
on its new map, rather than the original egg. Binding every callback to the
initial scene map would change the original behavior. Ordinary native queries
therefore remain the implemented strategy, with no demonstrated requirement for
the fifth argument. See `validation/stock-native-trial-context.json`.

Actual trial activation is still NOT TESTED. The proposed walking approach was
blocked, and walking is not its trigger. Native drop attempts retained legal UI
refusals; a dispatched source drop had no observed script/control transition.
The opening fixture does not establish a valid original puzzle state. Do not
force flags, fabricate items/progress, or describe these attempts as a trial PASS.
The six-check original7B2 native-context test is separate runtime evidence.

Official `find_nearby` extracts an object's outermost coordinates, but
`Game_object::find_nearby` ultimately binds its iterator to `gwin->get_map()`.
Merely replacing a coordinate origin with an object reference does **not** select
that object's foreign map. Native3/4/5-element origins also retain their existing
XYZ/click/quality/frame meanings; a map must not be smuggled into those arrays.
[Query implementation](https://github.com/exult/exult/blob/2326d68dceb10839f2c63f01493736df2953e840/usecode/ucinternal.cc),
[backend](https://github.com/exult/exult/blob/2326d68dceb10839f2c63f01493736df2953e840/objs/find_nearby.h).

The bounded original 72B review finds queries in event2 phases and an event3
scene-entry branch. Its explicit Avatar outbound move ends that branch with an
abort; later callbacks must be assessed in their actual item/view context.
7B2's reviewed body is event3/source-position driven. This supports reducing
locally executed calls; it is not a completed proof of every transitive callback.
Do not pre-cache arbitrary object references, switch the Avatar/camera just for a
query, or change when a search runs to conceal a missing remote operation.

## Companion schedules: native movement versus the sixth argument

Official `move_object(npc,[x,y,z,map])` works now, including map-aware placement.
Official `set_new_schedules` replaces a list; it neither captures a map nor moves
the actor. `run_schedule` later uses ordinary mapless duty data and native actor
ownership. The fifth schedule argument is the pre-existing 3D-position flag,
**not** a map. The sixth map argument is DWD-specific.
[Official intrinsic source](https://github.com/exult/exult/blob/2326d68dceb10839f2c63f01493736df2953e840/usecode/intrinsics.cc).

**Iolo:** the original 759 sequence assigns his patrol, explicitly moves him to
1064,2503,0, then runs his schedule. That move already carries Map00 in the mod.
On official Exult, retaining the original four-argument assignment, that existing
Map00 move and the original `run_schedule` order is a strong native replacement:
there is no captured Map01 duty to pull him back. No added/reordered move is
needed. On today's DWD opt-in, omission captures the actor's map at assignment,
so simply dropping the sixth argument in the working candidate would regress him.
The compatibility variant must be explicit, not silently mixed with that ABI.

**Shamino:** native Map00 movement followed by ordinary schedule assignment/run
can make his stand/reunion function without the sixth argument. That is a viable
porting candidate, not yet a fidelity-certified replacement. Original759 lets
native scheduling handle his departure/arrival; it does not issue that explicit
move. `move_object` clears an actor's action and changes placement immediately.
Official scheduling can first walk off-screen, retry or teleport later. Moving
him directly to607,2611,0 earlier, or rehoming him at the sameXYZ on Map00 ocean,
can change intermediate visibility, collision, load/callback order and timing.
Do not insert an arbitrary delay or reorder the storm to obtain a passing reunion.
[Native transition logic](https://github.com/exult/exult/blob/2326d68dceb10839f2c63f01493736df2953e840/actors.cc),
[walking scheduler](https://github.com/exult/exult/blob/2326d68dceb10839f2c63f01493736df2953e840/schedule.cc).

Prioritize a narrowly scoped native-move/ordinary-schedule prototype at the same
authored stage, comparing the original native walk/offscreen handoff and visible
storm sequence. Accept it only after the stock-engine A/B gate below. The current
validated sixth-argument correction stays intact meanwhile. No evidence establishes
that a sixth argument is intrinsically required for the companion sequence alone;
nor does the existing 8/8 DWD reunion result certify a new movement sequence.

**Dupre and later companion duties:** preserve original Wait/removal. Map00 Wait
at0,0 is metadata, not a playable landing. Do not move a removed Dupre to the
tavern when merely assigning his later fallback duty. Likewise, moving a party
member immediately to the authored2428,1124 fallback changes joining/dismissal
semantics. Ordinary schedule data works while ownership remains correct; a later
cross-map fallback must be handled at its real activation boundary or by a generic
map-aware scheduler, not by eager movement at assignment.

## Minimum official requirements

No official minimum **supported release** is certified yet. v1.12.1 is a concrete
stock release baseline for future testing, not a claim that the current package
runs faithfully on it. The pinned1.13.1git source also lacks the current private
protocol and has the cited multimap gaps. Do not state "1.7+" or "latest Exult"
as proof of compatibility.

The portable mod requires lawful SI/Silver Seed inputs, conventional mod/patch
and Exult-native initial-state loading, native Map00/Map01 save/load and Type11,
map-aware movement/creation, the actually emitted official intrinsic/opcode
features and native Usecode state persistence. No DWD binary, metadata protocol,
installer/audio feature or DWD-only intrinsic argument may be silently required.
The pinned1.12.1 API audit now passes26 source-contract checks, including native
map-aware placement and camera/event primitives. Six selected intrinsic bodies
match the CLI host after formatting/unused-warning normalization. Known later
host differences (gump closure, malformed schedule validation and optional
creation-frame argument) are documented and are not candidate requirements.
This source evidence does not replace official executable acceptance; set a
numerical supported release floor only after that gate. No engine correction
is currently an approved runtime requirement.

## Prioritized compatibility strategy

1. Preserve and hash-check the corrected working candidate, owner saves and
   accepted geographic selectors. Create a separately identified portable
   generation/profile when implementation is authorized; never mutate the only
   working candidate or reuse its saves across incompatible ABIs.
2. Replace initial actor supplemental metadata with deterministic conventional
   Exult-format initial data. Reduce schedule arguments at proven local/existing
   authored moves, starting with Iolo. Prototype Shamino with the timing gate;
   keep Wait, party, death, story guards and original event order.
3. Preapply only source-proven static original fixups in mod data. Reduce the12
   query rewrites by actual scene/view context and test their original sequences.
   Do not implement broad remote-query or schedule machinery to solve hypothetical
   cases.
4. Exhaust reasonable ordinary mod/Usecode alternatives for demonstrated residual
   cases. The owner now requires zero production engine changes and has not
   authorized upstream proposals. Record actual residual limitations for owner
   review; do not retain hypothetical engine requirements from the earlier audit.
5. Prefer one ordinary mod artifact usable on a sufficient official release and
   DWD with the same generic capabilities. Keep development instrumentation
   separate from the mod. No default-branch merge, upstream submission or release
   is performed by this audit.

## Automated compatibility development — owner clarification

Use the existing unified CLI in a separate worktree based on
`dcf7e4f9f1ffd7a6b02cfbf27235de155ddb3b62`, before Restoration production
engine modifications. CLI-only observations may be incorporated without adding
Restoration runtime behavior. Preserve the working executable/candidate/saves;
use the ordinary build workflow with isolated outputs. Verify all mod requirements
against official source and exclude unrelated DWD enhancements as dependencies.
Do not control the owner's desktop or create another testing framework.
This is the development/testing host. It does not claim to be an official binary;
the following final gate can be performed manually by the owner when ready.

## Mandatory future unmodified-upstream acceptance gate

This is a permanent acceptance gate, **NOT TESTED** in this audit:

- Record an official release binary and SHA-256, or an exact clean unmodified
  upstream commit/build provenance. Verify no DWD patches, CLI adapter, metadata
  parser or intrinsic extensions are present. An instrumented fork is useful
  auxiliary evidence, not the unmodified-upstream PASS.
- Install the portable mod using official conventions into fresh isolated
  configuration/gamedat/save paths. Audit generated calls/resources for private
  arguments and metadata. Reconcile semantic NPC fields/inventories and all
  canonical world identities; do not use a played save as new-game data.
- Play the same natural opening/storm, accepted original quiz input and southbound
  Shamino reunion. Compare equipment, dialogue/control, original event/callback
  order, departures/arrivals and visibility across supported view sizes. Verify
  native party reunion and save/load; never teleport actors or force quest flags.
- Check Dupre's removed Wait state, Iolo's relocation/reunion, representative
  original/replaced/reverted/mixed duties, native intermap return, equalXYZ maps,
  Silver Seed fixups, roofs/lights, remote camera/Avatar return, actual scene
  queries and conventional isolated saves; fresh game required and foreign imports unsupported under the accepted owner policy.
- Test current supported stable upstream and the designated upstream development
  baseline, then DWD as an additional host. Reuse unaffected evidence, but do not
  substitute DWD results for stock-engine qualification.
- Use upstream-supported testing facilities or explicitly authorized manual/native
  UI play when no stock automation adapter exists. Do not patch upstream merely
  to add the DWD CLI and label the result "unmodified." Preserve the ordinary
  build workflow; no alternate game rules or automation-specific engine build.

The resulting evidence determines the supported official version and any remaining
upstream blockers. Geography is already approved and is not reopened by this gate.

## Reproduce the read-only source checks

Export the21 pinned official source blobs listed in the public receipt without
newline conversion (for example from an official Git checkout using Git blob
export). The receipt is the source manifest; no proprietary game data is needed
for these source capability checks. Point `--candidate` at the preserved local
candidate solely to verify its296 output hashes:

```powershell
python tools/audit_upstream_compatibility.py --upstream-source local/upstream-compatibility-2326d68 --source-manifest validation/official-exult-source-audit.json --candidate ../../test-output/restoration-companion-correction-c
```

A PASS here means the19 pinned source facts and resource-preservation assertions
hold. It never means unmodified upstream gameplay was executed or qualified.

## Consolidated native handoff

[NATIVE_PORTABILITY_HANDOFF.md](NATIVE_PORTABILITY_HANDOFF.md) audits each
implementation/validation requirement and names the fresh isolated installation L
of Candidate K, byte-identical to the tested Candidate I resources. It distinguishes development PASS evidence, unqualified
story contexts, actual save-protection limits and the owner official-executable
gate. No additional production engine work or full campaign is authorized.

## Consolidated controlled mechanism evidence

The owner accepts conventional native save isolation: fresh game required, foreign imports unsupported, no extra engine protection. [Controlled Edrin/Ale and Balance/Eye tests](NATIVE_CONTROLLED_MECHANISMS.md) now use explicit disposable prerequisites rather than replaying progression. The official installation has normal native FMOpl music, digital SI SFX and speech enabled. These additions do not require a DWD runtime feature. Official gameplay/listening and full campaign fidelity remain separate unaccepted gates.
