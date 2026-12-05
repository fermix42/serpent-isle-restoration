# Original world records and recovered room stencil

Read-only WP2 foundation, not a converter or approved partition.
[read_world_records.py](../tools/read_world_records.py) reads original IFIX,
initial IREG and optional terrain RLE instances. Contained descendants retain
their root identities; their gump coordinates are never world coordinates.
NPC.DAT identities and special barge dimensions remain separate inputs.

Original inputs yield108386 IFIX/IREG records and105028 roots:71986 IFIX,
36400 IREG, including3358 contained descendants. Terrain adds187762 RLE instances:
296148 total records and292790 roots. All322 indexed type7 source identities,
XYZ and qualities reconcile; all93 keys are present. Complete decoded records
remain local. IREG byte offsets exclude the13-byte INITGAME member name. Terrain
IDs identify unique world tile instances, separately from shared template offsets.
A partition must assign root closures and distinguish shared terrain instances.

## Exact historical stencil reproduction

[reproduce_floor_model.py](../tools/reproduce_floor_model.py) recovers the previous
XY stencil from original resources. The
[report](../validation/world-record-floor-reproduction-20261205.json) proves
1139856 candidate cells, **zero missing and zero extra** against the9285-component
historical model. The3072-square row-major byte stencil SHA-256 is
`9e0abc030a746762d5df05fc17a78cb450e06632e51e971c5d72a495bd910eb1`.
Non-wrapping four-neighbor reconstruction also reproduces all9285 component IDs,
bounds and cell counts in the original order. Proximity associations remain
heuristic and need separate ownership reconciliation.

Recovered recipe:

1. Add raw-TFA class14 mountain footprints for the14 known shapes. Shape941
   frame0 uses a16x16 rectangle ending at its anchor; others use raw-TFA footprint.
   Clip at world bounds.
2. Subtract solid root footprints below lift3 when height is at least3, or the
   exact lowercase name is `wall`, `fence` or `portcullis`.
3. Subtract non-RLE terrain cells with raw-TFA solid/water bits.

Substring wall matching removes30 additional accepted cells. Adding every
door-name footprint below lift3 removes48. Neither is the recovered recipe.

**This is a research heuristic, not native dungeon geometry.** Native
`objs/chunks.cc:setup_dungeon_levels` uses the containing16x16 chunk for translucent
frame0 normal mountain tops, rather than this anchored rectangle. Snow coverage
and SI ceiling lifts also have native rules. Keep the stencil for reproducible
component correspondence; it cannot certify native walkability, lift ownership or
roof coverage. Native rules and bounded observations govern final cuts.

## Barrier register qualification

The old1064-entry door register is a broad name-based candidate list.819 match
root records with the raw-TFA door flag;245 do not:225 IREG candidates (frames,
broken doors, sliding gates, portcullises and shields), plus20 terrain cave doors.
An additional flagged root, `u7ireg5d:000625`, shape376 frame18 at2304,1829,0,
is absent from the old list. There are820 flagged roots overall.

Neither count alone is a traversable-barrier census. Gates may lack a door flag;
frames and shields are not equivalent to doors. The boundary manifest must type
these candidates and preserve scripts, key quality, mutable state and root identity.
This finding preserves the old register as evidence rather than deleting it.

## Local reproduction

From the repository, with legally installed original inputs:

```powershell
python -B tools/read_world_records.py --static '<SI>/static' --include-terrain --output '<private>/records.json'
python -B tools/reproduce_floor_model.py --static '<SI>/static' --output '<private>/floor.bin' --compare-inventory '<private>/inventory-v2.json' --report '<private>/comparison.json'
```

Full records/stencils are refused in public repository paths except ignored
`local/`. Publish original tools, fingerprints, aggregate results and curated
findings only. These tools do not write resources, saves, configs or implementation.
