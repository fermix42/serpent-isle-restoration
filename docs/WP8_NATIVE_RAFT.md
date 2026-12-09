# WP8 phase1 - original native raft

WP7 is formally owner accepted and closed. Its installed geographic manifest
`8102f6f2876b1434f22b23c699ee4a1b23df2e5fda8696d12e9674a283e78ace`
is the accepted baseline. WP8 phase1 qualifies the original raft against that
baseline. No new game resource or Usecode override is needed: opening the approved
geography already enables the existing native vessel. The installed candidate is
retained byte for byte. WP8 remains open; owner maritime playtesting and phase2
ships follow this milestone.

## Original mechanics retained

The original shape 961 barge anchor is at Map00 XYZ(975,638,0), with its native
12x12 footprint and nine shape 504 ice sections at X967/971/975, Y630/634/638,
frames0-8. Acquisition location, assembly, original eggs, NPCs and story resources
are unchanged. Functions01F8 (raft double-click) and090D (native approach/callback)
are absent from the patch Usecode; Exult executes the original game functions.
Their targeted review finds no coordinate fence or new quest prerequisite. A
literal504 in function 07E0 is a teleport destination Y coordinate, not a second
raft handler; it was excluded after contextual review.

Original double-click approaches the raft and activates native barge/sailor
control. A second double-click releases it. Native movement uses the existing
barge swim collision at lift0, 12x12 and height4. Icebergs, shore and creatures
remain obstacles. The ice raft retains its original nonrotating behavior; no
ship sail animation, substituted vessel or new acquisition system is introduced.
No forced quest completion, new global flags, combat suppression or replacement
geographic barriers are used.

## Compatibility and test controls

Tests use the authorized pre-Restoration compatibility worktree, descendant of
`dcf7e4f9f1ffd7a6b02cfbf27235de155ddb3b62`. Restoration runtime behavior commit
`29ad51b89d8dacfb0fcc375d7128fe645752912e` is not its ancestor. CLI-only adapter
[ea83ebc36](https://github.com/fermix42/dwd-exult/commit/ea83ebc364e63260b5eb34ff7168ec6bec33a302)
wraps ordinary `Game_window::start_actor`/`stop_actor` and reports native barge
state and logical viewport dimensions. The same ordinary executable is built
through the existing Release workflow into the existing isolated output.
The production executable is untouched.

`objs/barge.cc`, `objs/barge.h` and the complete native mouse start/release movement
methods match official upstream 97984e9e0cbb4ccacaab0249da9c51b533818f74. No new
intrinsic or DWD gameplay enhancement is used. Frontend and fixture test source:
[4cdbe0fed](https://github.com/fermix42/dwd-exult/commit/4cdbe0fed4e81f258b4079bdf73efc18044f4a28).
This is CLI-assisted conventional-mod compatibility evidence, distinct from final
owner manual acceptance on an official executable.

The current same-mod continuation is copied read-only into fresh disposable runs.
Only entrance setup teleports the party inland to(990,632,0), with entrance eggs
disabled. Original interaction then performs boarding. All voyage movement,
collision, shore walking and persistence use real native actions. No teleport or
actor/quest edit substitutes for arrival. The party under test is the Avatar and
two living companions in that continuation.

The reusable `stock_native_raft_checks.py` uses the existing Driver and accepts a
private route of short native center waypoints. It asserts physical passenger
translation at every waypoint, rather than merely accepting dispatch or dialogue.
Private terrain planning suggests waypoints; actual engine movement remains the
authority. Static placement queries overlapping the raft include its own objects
and must not be mistaken for a voyage blockage.

## Demonstrated behavior

The final registered run passes 675 native assertions with zero failures and normal
cleanup. It verifies original boarding, all cardinal steering,
travel across the approved removed-perimeter mask, connected northern and
restored temperate ocean travel, native ice collision/stop/recovery, and actual
return to the original berth. Intermediate ocean saves at(100,960) and(100,1200)
retain active raft dimensions/map/position and physical passenger positions.

At the berth all nine original frames and XYZ offsets are verified. Original
second-click release and normal mouse walking bring the Avatar and both companions
to dry shore. Native shore save/load, reboarding and resumed steering pass.
The full 2048-entry quest flag array and current party identity/inventory counts
are compared with the source continuation. Exact totals and evidence hashes are
in the [qualification receipt](../validation/wp8-native-raft.json).

Earlier investigative attempts are preserved privately and excluded from final
PASS totals. These exposed test-control distinctions: a shore-edge entrance could
strand a companion; direct `move_to` omits normal mouse follower setup/release;
scaled display coordinates are not logical viewport coordinates. Proper inland
approach and native mouse controls resolve these without changing original scripts.
Unregistered exploratory probes did not increment Driver assertion counters and
are not represented as registered PASS runs.

A narrow return route met a physical frost serpent after an afloat reload.
`inspect_tile` identified its native object reference; object inspection showed
shape 832, hostile actor, height 7, with its 4x4 body on the raft's leading edge.
This is ordinary creature collision, not a hidden sailing fence or metadata
failure. The creature was preserved; a wider route was used. Failed exact-route
attempts remain failures in their private receipts, not folded into PASS counts.

## Story scope and remaining limits

No acquisition/story handler, NPC schedule, egg, entrance, quest flag, Map01
resource or installed payload changes. Early access to additional Map00 coastline
is intended exploration freedom; sailing does not grant story completion, move
actors to another map, disable native encounters or create sea entrances to Map01.
Original narrative transitions and existing quest checks remain authoritative.
No newly demonstrated critical quest break requires a compensating gate.

Natural acquisition and full SI/Silver Seed campaigns were not replayed. Tests
cover the current continuation party, representative ocean routes and normal
shore, not every party roster, shore landing or ocean tile. Continuous world-wrap
voyages and later critical-sequence variations are not newly certified. These are
explicit practical playtest limits, not a reason to rewrite unchanged mechanics
or reopen accepted geography. Minor later coastline findings can be handled locally.
Ship sailing/acquisition design has not begun and remains phase2; significant
creative acquisition/NPC/quest/dialogue/economic decisions require consultation.

## Installed handoff

Use the existing Restoration mod and compatible save; no executable update,
conversion, new game or replacement owner save is required. Reach the original
northwest raft through the original story/location. Double-click an ice-raft
section and allow the party to finish boarding. Hold the ordinary right mouse
button to steer and release it to stop. Keep the full raft clear of natural ice,
land and creatures. At an adjacent walkable shore, double-click the raft again
and walk onto land, allowing companions to follow. Save normally.

All294 installed payloads still match the accepted manifest. Protected existing
mod files, 14 save archives, current gamedat, settings and executable retain their
bytes/timestamps. Raw original resources, saves, graphics, disassembly, fixtures
and full traces remain private. WP7 stays CLOSED_ACCEPTED; WP8 stays open at the
raft playtest-ready milestone, with phase2 ship proposal pending.
