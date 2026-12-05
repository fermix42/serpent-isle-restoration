# Original world records and recovered room stencil

Read-only WP2 foundation, not a converter or approved partition.
[read_world_records.py](../tools/read_world_records.py) reads original IFIX,
initial IREG and optional terrain RLE instances. Contained descendants retain
their root identities; their gump coordinates are never world coordinates.
NPC.DAT identities and special barge dimensions remain separate inputs.

Original inputs yield108386 IFIX/IREG records and105055 roots:71986 IFIX,
36400 IREG, including3331 true contained descendants. Terrain adds187762 RLE instances:
296148 total records and292817 roots. All322 indexed type7 source identities,
XYZ and qualities reconcile; all93 keys are present. Complete decoded records
remain local. IREG byte offsets exclude the13-byte INITGAME member name. Terrain
IDs identify unique world tile instances, separately from shared template offsets.
A partition must assign root closures and distinguish shared terrain instances.

These root/descendant totals correct the earlier292790/3358 report:27 listed
barge members were incorrectly treated as contained items. Native barge insertion
keeps them in world chunks; the reader now records world XYZ and a separate
barge attachment relation. See the [bounded correction audit](../validation/barge-member-correction-20261205.json).
Original record IDs/counts, accepted floor/Monitor selector evidence and prior
fixtures/history are preserved. Barge ownership needs assembly closure as well as
ordinary container closure; barge dimensions come from their dedicated records.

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

## Native load-time corrections

The thirteen-row load-time section of the [native-fixup manifest](../inventory/native-map-fixups.json)
adds a dependency outside the original usecode census. Twelve map patches are
registered by `gamemgr/sigame.cc` on the initially active map's collection.
`get_superchunk_objects` applies that map's collection after loading scenery,
IFIX and IREG. `Map_patch::find` searches the active map rather than receiving
the owning map. Three Skullcrusher corrections target detached dungeon space;
their approved owners must determine where those corrections run after migration.
Other patches retain their existing geographic owners and behavior.

The thirteenth correction runs directly in IREG loading for superchunk131:
the Silver Seed lever moves from2936,2726 to2937,2727,2. It is SI-specific but
has no map-number guard, and its search also uses the active map. Offscreen loads
must not modify an unrelated same-XYZ object or miss the intended lever.

Radius-zero native searches filter XY, not Z. Consequently the Skullcrusher
instrument at35,1954,2 is a candidate for the patch whose query specifies Z0.
Monitor carpet queries share XY and find candidates at several lifts; preserve
native registration/search order and remove-one versus remove-all semantics.
Do not replace these with assumed exact-XYZ deletion. Candidate bindings omit
quality/mask filtering deliberately; they are not a claim of native match order.
The Neyobi-fur fix has no matching initial root in this installed fixture. Keep
that absence explicit; do not synthesize an object or remove the upstream fix.

WP4/WP5 should opt in to routing these correction specs to approved root owners,
with searches and modifications explicitly using that map. Preserve unmodified
SI behavior when the restoration partition is inactive. Do not merely duplicate
the patch collection onto every map. Preapplying removals to original data is
not assumed equivalent to the native repeated-loading contract. This is a source
dependency specification, not implemented engine support or a separated-map PASS.

The same manifest now separately records eight hatch-time coordinate rules from
`objs/egg.cc`: the Serpent Staff repeated-hatch workaround and seven Silver Seed
auto-reset stair workarounds. All eight original egg identities reconcile. The
stair workaround tests native type7; converting an affected stair to type11 would
lose that automatic flag correction. Prefer retaining type7 for same-map stairs;
if a real intermap exception emerges, preserve effective auto_reset explicitly.
There is no need for a new teleport implementation. These are additional hatch
rules, not extra load-time patches or a claim that all native SI behavior has now
been exhaustively audited.

## Local reproduction commands

From the repository, with legally installed original inputs:

```powershell
python -B tools/read_world_records.py --static '<SI>/static' --include-terrain --output '<private>/records.json'
python -B tools/reproduce_floor_model.py --static '<SI>/static' --output '<private>/floor.bin' --compare-inventory '<private>/inventory-v2.json' --report '<private>/comparison.json'
```

Full records/stencils are refused in public repository paths except ignored
`local/`. Publish original tools, fingerprints, aggregate results and curated
findings only. These tools do not write resources, saves, configs or implementation.
