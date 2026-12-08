# Tile-accurate geographic planner

This is the existing local planner updated for WP7 corrections. It starts from the
installed WP7 candidate, with Original / Current Map00 / Current Map01 views and
roofs/cutaway layers. It changes only a local draft, never the game.

## Paint and review

Open the prepared private `index.html` in Edge or Chrome. Choose Move (pink),
Restore (green) or Protect (blue), set a brush width and paint. Width1 means one
game tile. Unpainted areas keep the current baseline. Overlapping instructions are
kept and marked amber; explicitly Erase before replacing an unwanted instruction.

Wheel zooms around the cursor. Space/middle-drag pans with any brush. Pan is also
a separate tool. Go X/Y centers precisely on a tile. Undo/redo applies to strokes
and imported paint. Use roofs/cutaway and map selection without losing the view.

Enable Proposed tile preview to inspect exact painted artwork. Turn Show paint off
to see its imagery clearly. Review ambiguous areas focuses marked structure/story
conflicts. Amber bounds are advisory extents, never automatically added selections.
Map01 retains original background terrain: Restore cannot pretend that removing a
building/story object is already solved by a flat image. Those cases are flagged
for the later complete-scene proposed-result review.

Export selections saves a JSON backup for review. Browser autosave is convenient,
but keep an exported copy. Imports require the same current WP7 baseline and are
undoable. Old version1 drafts remain untouched; their16-tile format cannot recover
one-tile intent and is not silently reinterpreted as a current-baseline draft.

## Approval gate

The live preview is an exact-tile illustration, not a converted world or approval.
After receiving the export, engineering must reconcile complete structures and
contents, people/duties, transport and spatial scripts, and provide a native
proposed result plus visual alternatives for conflicts. The owner must approve the
selections and proposed results before implementation. Painting never authorizes
silent boundary expansion, structure slicing or automatic resource changes.

The northwest raft decision is recorded: open its artificial rectangular ice
barrier while preserving the complete raft/story and natural northern ice. The
Raft area button locates it, with its protected assembly marked. No removal has
been implemented; exact barrier tiles still require review. WP7 is open; WP8 held.

## Coordinates and preservation

The world is3072 by3072 game tiles; X east, Y south. Native images are2048 pixels
per256 world tiles (8 pixels/tile). Brush footprints are integer game tiles, with
no alignment to larger blocks. Exports store sorted exact row spans and overlapping
intent bits; they never resample the draft. Dataset identity binds original inputs
and the full current-candidate resource fingerprints. Independent original/current
native imagery is verified before bundling. High-DPI backing-store dimensions are
checked on rendering so scale changes cannot misalign the picture and paint.

Mixed terrain templates are handled by the existing deterministic converter:
append custom per-instance terrain, preserve shared originals and other-map
pointers. The read-only reconciliation tool supports v2 exact spans alongside its
historical v1 analysis, keeps the exact mask, flags conflicts and never authorizes
generation or assigns ownership on the owner's behalf.

## Prepare and verify

`python tools/prepare_geographic_planner.py --help` describes retained inventory,
current candidate, original atlas and four current native export inputs. Every
current export needs its private capture manifest (candidate/map/layer/piece
hashes). Outputs must be a fresh ignored test-output bundle. Native pixels and
private selectors stay local; only app/tooling/docs/tests are public.

```text
node planner/tests/core.test.js
python -m unittest discover -s planner/tests -p "test_*.py"
node planner/tests/browser.test.js PRIVATE_BUNDLE FRESH_PRIVATE_TEST_OUTPUT
```

The browser harness reuses isolated installed Edge headless with a fresh profile;
it does not manipulate the owner's desktop or normal browser. The source includes
no general-purpose object/chunk editor, game-writing service or engine dependency.
