# Native original-world atlas evidence

The owner supplied a roofless world-map example and suggested generating the
image directly from Exult. Two fresh isolated exports now provide that evidence:
native Map0 with roofs hidden and native Map0 at full height. Each export produced
all144 expected2048x2048 sections. Local3072x3072 atlases and1536x1536 previews
were assembled from those sections. See the
[curated manifest](../validation/native-atlas-20261205.json).

The images and original extracted IREG inputs remain private/local because they
contain copyrighted game artwork/resources. The public record contains commands,
dimensions, provenance hashes, results and limitations rather than raster assets.
Original assets/configurations/saves and all2148 protected entries, file hashes,
timestamps and directory membership remain unchanged.

## Native export mechanism

The ordinary executable already supports `--buildmap`; no engine/CLI change or
second build was necessary. Source: `exult.cc`, `BuildGameMap`, and `gamerend.cc`,
`Game_window::paint_map_at_tile`.

Use a new marked disposable run for each pass, an isolated configuration with
all generated/save/config paths inside that run, original SI as read-only asset
input, and runtime data from the ordinary accepted installation. Seed only the
144 initial IREG members from the owner's original INITGAME archive into that
run's gamedat directory; do not use player saves or change original resources.
The native batch arguments used were:

```text
Exult.exe --test-cli --test-run-dir RUN -p --si --nomenu -c RUN/exult.cfg --buildmap 2 --mapnum 0
Exult.exe --test-cli --test-run-dir OTHER_FRESH_RUN -p --si --nomenu -c OTHER_FRESH_RUN/exult.cfg --buildmap 0 --mapnum 0
```

The explicitly isolated CLI activation selects the dummy video driver and owned
run root; buildmap is a batch render, not an interactive gameplay session. No
desktop control or normal player configuration was used. Each native process
exited0 and emitted144 valid PNG sections. Section filenames encode superchunk
index `12*y+x`; composing their256-pixel reductions gives the3072-pixel atlas.
The composite has one raster sample per world tile, but elevated object artwork
can be projected away from its logical ground anchor.

## Interpretation limits

- Mode2 sets skip_lift5: it hides raised floors/objects as well as roofs.
- Mode0 sets skip_lift16 and provides the height-context companion.
- Buildmap reads initial terrain/IFIX/IREG resources; it is not an active NPC,
  quest, schedule, party or collision simulation.
- The native atlases are stronger evidence of stored world layout than the
  decorative paper map. Neither the paper map's generalized coastline/legend nor
  a logical name such as an upstairs room establishes migration eligibility.
- Aboveground actual-site structures remain Map0. Detached stored footprints
  still need their semantic connection and overworld/ocean conflict established;
  visual separation alone does not approve moving them.
- Exact3D cuts, door/actor ownership and portal assertions still require the
  machine-readable spatial definition and source/native checks. A rendered image
  is not a completed entrance test or M1 acceptance.

No map conversion, ocean restoration, sailing, game implementation or save
migration was performed to generate these atlases.
