# Native transport correction — December 6, 2026

The owner-observed north-road crash followed Fawn tower travel. The preserved
dump identifies an invalid egg pointer in `Chunk_cache::activate_eggs`. When a
party transfer selects another map before evicting source regions, stock cache
removal uses the selected map rather than the egg's owning map. Older DWD CLI
baseline reproduction excludes the recent inventory/music fixes as its cause.
Official 1.12.1 source has the same ownership defect; an official executable
runtime crash reproduction is not claimed. See Restoration issue13 and DWD issue9.

The owner chose a conventional mod solution. No engine source, executable,
personal configuration, audio selection or accepted geography is changed here.
The existing DWD executable remains the separately authorized inventory/music build.

## Implemented native behavior

The 88 cross-map coordinate links retain their original locations, lift and full
square activation footprints. Native Avatar footpads cover the 2,048 original
activation cells and dispatch ordinary Usecode. Type7 marker links, including
T-061/T-067, retain their original native implementation. The 267 patched
`move_object` call sites share a conditional wrapper: same-map, non-party and
unqualified calls pass through to the original intrinsic. No original delays or
surrounding story scripts are rewritten by this stage.

An uninterrupted party transfer first moves to destination XY on the source map,
so source eviction occurs with the correct map selected. Before the final native
transfer, the helper temporarily holds remaining loaded source regions with
ordinary no-op scripts on inert markers. It restores the Avatar's original
departure coordinates through native remove/re-add operations, then transfers
the party to the authored destination map. This retains the native destination
activation from-X/Y and ordinary companion eligibility/placement logic. There
is no intermediate yield or presented frame.

The 288 inert path markers have external criteria and zero probability. Quality
255 is reserved for coordinate teleport destinations, and generation rejects an
existing marker collision. Four bounded, ordinary four-argument `find_nearby`
queries find loaded source markers; no map-aware extension is required. Native
`dont_halt`/`nop1` scripts expire on the next queue tick. They do not replace story
scripts or remain as background loops. Static preflight checks all 88 opposite-map
staging positions for activating eggs. This is not 88 runtime traversal results.

There is one explicit timing difference: a native Usecode egg queues its callback
for the next animation frame, unlike an immediate Type11 hatch. The synchronous
transfer adds no further waits. Tested arrivals, control, flags, inventory,
companion state and script retirement match the controls. This bounded evidence
does not certify every story, transition interaction or full campaign.

All intrinsics and formats used are native in official Exult 1.12.1. No new
`create_new_egg`, extra schedule argument, map-aware query extension, save guard
or custom engine hook is required. Generation from the pinned official headers
reproduces all 293 resources exactly; only `initgame.dat` and `usecode` differ
from Candidate L. The existing official-executable/manual acceptance gate remains.

## Save handling and installed playtest

New games include the correction. Existing saves serialize their old transport
eggs, so changing the mod patch alone does not repair those saves. The one-time
`migrate_native_transport_gamedat.py` prepares a private copy of the diagnosed
same-mod candidate state, requires all 88 expected links, checks corrected Usecode
identity and permits only IREG changes. NPCs, flags, schedules, inventory and
other opaque game files remain byte-identical before native serialization.
The ordinary engine then saves and reloads that copy. This is a scoped candidate
upgrade, not general save import support.

The installed current-world IREG records received that same transport-only
upgrade. All other current-world files remain unchanged. The complete previous
mod and current world are backed up in
`backups/restoration-transport-20261206` beneath the existing DWD installation.
Original save slots00–04 are untouched. A separately validated **slot05,
Transport fix - resume Monitor**, resumes the last normal saved position before
the crash. Unsaved travel after that save is not recovered. Loading an original
older slot would restore its older transport records; use the corrected copy or
a new game with this candidate. Foreign saves remain unsupported.

## Evidence and limits

[Curated receipt](../validation/native-transport-cache-correction.json) records
51 focused assertions: Fawn repeated native travel/save-load/road passage on the
older baseline and installed host, the harder T-138 case, control-versus-corrected
party/flags/inventory checks, native scripted wrapper/fallback calls and native
mod discovery/save restoration. Cache checks examine all allocated caches, not
just the crash chunk, and distinguish live native fringe entries from stale
pointers. Every counted case verifies state and exits with normal cleanup.

Rejected direct-transfer and unprotected two-stage prototypes remain local. The
latter fails T-138 with 173 invalid references despite correct arrival. Failed
setup attempts are retained, including Balance object-visibility refusals and an
initial load attempted during owned opening input; these are not successful
mechanism tests. Earlier accepted camera/Balance/Eye receipts retain their
original scope. No new Balance completion claim is made by this correction.
Full campaign/Silver Seed fidelity and owner map-separation acceptance remain
pending; coast refinement and sailing remain gated.
