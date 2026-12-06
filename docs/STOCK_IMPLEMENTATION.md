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

## Remaining implementation and acceptance

Replace supplemental schedule ownership at original execution boundaries; preserve
future duty timing rather than moving actors eagerly when assigning later duties.
Implement and test native alternatives for mixed schedules, source-scene queries,
cameras, returns and static fixups. Standard mod identity/save isolation must be
evaluated with its weaker override protections documented for owner review.

Natural opening/storm/reunion, transitions, schedules, saves on both maps,
environment/collision, representative dungeon access, cameras, Silver Seed and
quest/control preservation all remain pending unmodified-engine execution.
Existing DWD receipts are auxiliary evidence only. No demonstrated stock blocker
has yet been established. Do not infer engine necessity from the earlier private
ABI architecture. Full campaigns, coastline refinement and sailing remain outside
this implementation scope.
