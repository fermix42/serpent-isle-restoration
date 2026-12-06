# Stock Exult implementation under issue12

Owner authorization December6 changes the target to zero required engine changes.
No additional production engine changes or upstream proposals are authorized.
The corrected DWD candidate and owner saves remain separate and preserved.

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
