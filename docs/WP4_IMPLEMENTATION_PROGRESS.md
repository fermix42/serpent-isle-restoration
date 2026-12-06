# WP4 implementation progress

Owner-authorized execution is in progress. This first converter component writes
native terrain and IFIX resources into a fresh private staging directory. It is
explicitly **not an installable or integrated candidate**; the incomplete marker
remains until IREG, NPC/schedule, save manifest and usecode integration are ready.

`tools/convert_terrain_ifix.py` validates original source and approved selector
fingerprints before writing. It preserves all original Map01 terrain pointers and
the complete original terrain-template pool prefix. Only approved Map00 ocean
cells are changed. Original native ocean at XY64,2304 supplies shape8/frame8.
Complete-byte template deduplication appends75 variants to the original3072,
giving3147 templates within native unsigned16 capacity. No shared original template
is modified. Both independent runs produce291 byte-identical native resources.

All187762 original terrain-RLE instances have native class0 (terrain/scenery),
no container or door classification. Their independent Map01 terrain context is
distinct from canonical IFIX/IREG gameplay ownership; full terrain copying does
not copy either of those archives. The converter rejects non-terrain gameplay
classes instead of silently duplicating them. The only retained Map00 terrain
roots erased by the ocean mask are the21 owner-approved corner surf removals.

IFIX partition preserves original source member/record ordering, shape/frame,
XYZ and whole records:42949 roots on Map00 and29037 on Map01. Independent native
format readback compares all71986 records including duplicate multiplicities.
All3000606 selected terrain cells read back as native ocean; all6436578 unselected
cells retain their original values. No resource bytes or full extracted records
are committed or distributed.

Example component execution from the restoration checkout:

```text
python tools/convert_terrain_ifix.py --static ORIGINAL_STATIC --private-selectors PRIVATE_SELECTORS --fixtures PRIVATE_FIXTURES --output FRESH_WORKSPACE_TEST_OUTPUT
python tools/validate_terrain_ifix.py --static ORIGINAL_STATIC --private-selectors PRIVATE_SELECTORS --fixtures PRIVATE_FIXTURES --first FIRST_FRESH_STAGE --second SECOND_FRESH_STAGE
```

The structural result does not establish water collision, rendered scenery,
coastline joins, actual opening progression, canonical IREG/NPC completeness or
campaign fidelity. The next converter component partitions complete IREG subtrees,
barge assemblies and authored eggs and generates native initgame/opt-in metadata.
Engine save/NPC/schedule/camera prerequisites and WP5 integration continue under
their existing issues. No WP7 detailed coast refinement or WP8 sailing work begins.

## Initial-world IREG component

`convert_initial_world.py` extends the same guarded stage with native nested-map
initgame archives. Each complete IREG root/subtree retains its original bytes,
ordering, contained objects and metadata; nested barge attachments serialize once
with their owning assembly. All36400 records (33069 world roots including27 barge
attachments,3331 contained records) have one source identity and one owner.
Map00 holds24860 records and Map01 holds11540. Native-format readback verifies
shape/frame/XYZ, contained coordinates and parent/barge relationships.

The88 approved coordinate transitions change only the original egg type nibble
and destination-map byte, retaining XYZ. The other234 coordinate/marker records
remain byte-preserved. Original global NPC and schedule resources remain single,
opaque and unchanged. Separate versioned `sirnpc.map` and `sirsch.map` tables
provide356 actor assignments and581 duty assignments, bound to `sirpart.dat`.
The marker records source, partition, generator and Usecode ABI identities.

Two fresh runs produced295 byte-identical native/metadata outputs. The independent
validator has20 passing structural checks. This stage remains marked incomplete:
it lacks the integrated engine/usecode prerequisites and must not be launched as
an installable restoration candidate. Neither this check nor unchanged original
NPC/schedule bytes establishes runtime actor/schedule behavior.

```text
python tools/convert_initial_world.py --static ORIGINAL_STATIC --private-selectors PRIVATE_SELECTORS --fixtures PRIVATE_FIXTURES --output FRESH_WORKSPACE_TEST_OUTPUT
python tools/validate_initial_world.py --static ORIGINAL_STATIC --private-selectors PRIVATE_SELECTORS --fixtures PRIVATE_FIXTURES --first FIRST_FRESH_STAGE --second SECOND_FRESH_STAGE
```
