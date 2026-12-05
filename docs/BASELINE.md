# Engineering baseline —2026-12-05

## Actual state before formalization

The research and disposable experiments are retained, not replaced. Original game
resources were read-only. Six changed DWD CLI files implement native teleport setup;
this is the only implementation from this investigation. Engine base commit:
`80175c4b3917b0bcbc7ab3602d9bb254aecacbb0`. No map separation/game conversion exists.
Built executable SHA256:
`0c520ab089a26b1a0035ce4dd81074316c1e7a79af0ad3f54c019431fcd36e6d`.
The ordinary Release/x64 build and same executable serve normal and CLI modes.

| Inventory | Coverage | Limit |
|---|---:|---|
| Original functions inspected |1237|Not a claim of full decompilation/dataflow proof|
| Teleport eggs |322:312 coordinate,10 marker|43 selected sources plusT-021 have observed arrivals; two marker no-ops checked|
| Move sites/functions |263/136|158 direct literals,105 variable/computed|
| Computed player sites |21|Specific formulas/assignments reviewed; not all quest branches played|
| Review regions |45|Envelopes, not final polygons|
| Larger model components |1391|1194 referenced by envelopes;197 lack full ownership;9 overlaps|
| Small geometry fragments |7894|Retained privately, not counted as rooms|
| Doors/portcullises |1064|All-map static placements; not all key crossings tested|
| NPC records / schedules |356/581|Unique identities and mapless schedules; complete extracts stay local|
| Script-created Silver Seed actors |7|Static creation ledger retained|
| Model seams / edges |102/6899|Not all are physical transition boundaries|

## Confirmed observations

- Six Bull/Monitor cells: real quality79 key, unlock, interior and return.
- Cache quality98 door: original world key pickup, unlock(frame2→0), opening and
  inward/return walks. Lucilla's separate scripted key source traced statically.
- Kosric memorial: plaque80 identity, native room walk and northern access via
  door785,2634 in both directions.105 sampled southern tiles blocked. Full network
  is not the cache's ownership merely because visible nearby.
- Selected43 stairs/returns and adjacentT-021 coordinate transfer;T-022/T-188
  exact-lift hatches find no destination in baseline. Their intended purpose remains open.
- Hawk released; boarding, actual storm voyage and disembarkation observed.
- Generic Fawn arrest acceptance, bribe/refusal and locked exit observed separately;
  story trial statically traced. Trial Avatar position is not the removed prisoner's.
- Forest outbound2598,26,0; return stages1288,1583,0 then walks1288,1590,0.
- All9 initial6DB maze sources arrive at the statically selected1..5 destinations.
  Quality6..10 branches were not artificially enabled.
- CLI suite18 assertions PASS, normal shutdown; startup isolation checked.
-2148 protected entries and protected directory membership unchanged.

## Partial and unresolved

197 full-component ownership decisions,34 off-envelope teleport records, exact
3D cuts, lift allocation, special-location scope, NPC/schedule map policy, dynamic
returns/remote references and save migration remain open. Companion variants,
all quest states and future multi-map behavior are not certified.

## Evidence quality

Raw failed exploration runs remain retained. Dispatch or clean exit alone is not
PASS. Some early harnesses counted records rather than arrivals; later observation
audits compare actual states. A late seam scan exceeded the32-tile query radius
after eight successful walks; its raw run remains FAIL, while individual arrivals
remain valid. The final memorial return run passed3 actual-arrival assertions.
The first teleport test incorrectly expected native teleport-egg chaining and
had flawed exception accounting; it is retained as FAIL. The corrected fresh
18-assertion suite is the accepted CLI evidence. No full campaign claim follows.

## Current gates

WP1 baseline content exists; remote verification completes formalization.
WP2/WP3 continue research. WP4–WP8 implementation has not started. Public DWD
issue/push is pending exact-disclosure approval; private tracking is unaffected.

## Engine candidate provenance

Local candidate `bb74cbd4fb691b22a7e354737d425f8930b40429` records the tested working changes and validation documentation. The retained executable was built before this commit, against base80175c4 plus those working changes; its embedded revision is the older base. This is not a clean tagged release build or release certification. Public issue/push remains pending exact-disclosure approval.
