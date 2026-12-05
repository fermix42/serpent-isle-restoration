# Native coverage and authored allocation crosswalk

The [proposal](../inventory/native-coverage-crosswalk-proposal.json) reconciles
all9285 historical component identities with9295 nonwrapping source-derived
native roof-coverage components. It does not rename rooms or replace original
geometry. Native roof metadata and authored allocation ownership are different
layers: loss of a roof flag is not permission to delete an original floor.

All1027 historical cells without matching native roof coverage remain in their
proposed authored allocations:1024 in Map1 C-020-370 and three one-cell Map0
fragments. Of28 additional native-coverage cells, five inherit the unambiguous
connected Map1 context C-0C1-5B1;23 have no authored component context and are
conservatively retained on Map0. No native component combines contrary proposed
map owners. Existing conditional aboveground recommendations remain conditional.

The resulting proposed ground-floor ownership mask has1007612 Map1 cells. Its
complete binary and label crosswalk remain local; only the recipe, hashes and
small curated delta are public. This floor mask is not the entire world-owner
resolver: upper layers, indivisible roots, explicit special allocations, terrain
and structural context retain their separate rules. In particular, zero outside
the floor mask does not prove an unmodeled special room belongs on Map0.

Two native XY world-edge adjacency groups connect opposite X edges: y1063..1279
and1398..1503. Both sides are proposed Map1 Dream World context, so retain native
wrapping rather than creating an intermap transfer. These are model adjacency
facts, not new native traversal certificates or an exhaustive3D perimeter audit.

Reproduce with the original private component index, the source-derived native
stencil and current original-record contact audit:

```powershell
python -B tools/audit_native_crosswalk.py --inventory '<private>/inventory-v2.json' --native-stencil '<private>/native-roof-xy-barge-aware.bin' --ownership inventory/component-ownership-proposal.json --root-contacts '<private>/global-partition-root-contacts-barge-aware.json' --output '<private>/crosswalk-report.json' --private-output '<private>/labels.json' --private-mask '<private>/ownership.bin'
```

The component index is derived from original inputs by the public historical
stencil recipe and nonwrapping four-neighbor flood. Keep its proprietary spans
local. Preserve all original terrain/collision values; this metadata reconciliation
does not convert maps, clear oceans, certify collision or approve migration cuts.
