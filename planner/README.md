# Owner-directed geographic planner

This standalone local browser application records geographic intent, not final
migration cuts. Unselected geography remains unclassified. M1 is awaiting owner
selections; no conversion is authorized by using this tool.

## Prepare and open

From the restoration checkout, using the retained local research:

```powershell
python tools/prepare_geographic_planner.py --exports ../../test-output/si-readonly-inventory-20261204/runs --inventory ../../test-output/si-readonly-inventory-20261204/inventory-v2.json --game-static "D:/Games/Ultima 7 - Serpent Isle/static" --output ../../test-output/si-geographic-planner
```

Open the generated `index.html` in Edge. No server, installation, network service
or game process is needed. The bundle contains copyrighted imagery and private
research selectors: keep the entire generated bundle local. Only original
application source, tests and documentation belong in this repository.

## Operate

- Wheel to zoom around the cursor; drag with Pan. Hold Space to pan while selecting.
- Toggle Roofed/Roofless without moving the viewport. World and Monitor buttons
  provide useful starting views.
- Choose a category, editing grid and Square, Rectangle or Paint tool. Eraser
  returns cells to unclassified. Undo/redo operate on whole strokes and imports.
- Create a region to attach a name and notes. Painting replaces prior intent in
  the painted cells; use separate named regions where their meaning differs.
- Reference overlays show components, previous proposed ownership and original
  teleport locations. Previous proposals are evidence, never owner approval.
- Approved Monitor O1 remains a separate exact, immutable retention footprint.
  Conflicting new intent is flagged rather than silently overriding that decision.
- Progress autosaves in this browser for this local dataset. Export JSON regularly
  as a portable backup and supply that file when your geographic review is ready.
  Import validates the dataset and replaces the draft; Undo restores the prior one.

## Coordinate and persistence contract

The original world is 3072 by 3072 tiles, origin at the upper left; X increases
right and Y down. Each native 2048-square export represents 256 world tiles at
8 pixels per tile. Native section index is `12 * sectionY + sectionX` in hexadecimal.
Preparation verifies all 288 native tile hashes and dimensions against retained
Exult export manifests. Overview imagery is used only at distant zoom.

Editing grids are 16, 32, 64 and 256 world tiles, aligned to world origin. Exported
intent is a sparse array of 16-tile base cells `[column,row,regionId]`; changing
editing granularity never resamples existing intent. Canvas display pixels and
device pixel ratio do not change world coordinates. Exact Monitor floor spans
remain independent of this coarse owner intent grid.

The version-1 JSON includes dataset identity, regions/categories/notes, sparse
cells, standing directives and approved decision references. Missing cells mean
unclassified. Imports reject unknown datasets, malformed categories, duplicate or
out-of-world cells and files over 8 MiB. Approved references come from the trusted
local seed, not imported claims. Local storage can be cleared by browser settings;
JSON exports are the durable interchange format. No imagery is exported.

## Reconciliation after owner review

`tools/reconcile_geographic_intent.py` validates owner JSON and produces a fresh
private read-only reconciliation report against retained component/root data.
Run `python tools/reconcile_geographic_intent.py --help` for inputs. It flags
crossing components, conflicting categories, partial selections and O1 conflicts;
it never assigns final maps or edits game resources. Whole objects, contents,
terrain, roof context, NPCs, schedules, transitions and usecode dependencies must
be reconciled before exact migration selectors are approved. A rectangle alone
cannot authorize cutting a component, and no selection authorizes conversion.

## Verification

```powershell
node planner/tests/core.test.js
python planner/tests/test_intent_reconciliation.py
node planner/tests/browser.test.js ../../test-output/si-geographic-planner ../../test-output/si-planner-browser-NEW
```

Browser tests use installed Edge headlessly with a fresh disposable profile,
actual canvas/DOM input, isolated storage and downloads. Supply a new output
directory each time. Screenshots, exports and browser profiles remain private.

## Interpretation of the received December 5 export

The application default remains unclassified for general planning. For the received
owner export, subsequent explicit chat direction establishes retention on Map0 for
unpainted geography. Record that clarification separately; do not rewrite the
original JSON or infer that all future exports have this override. Use
`tools/reconcile_owner_geography.py` with its explicit owner-confirmed retention
option for this inventory join. Paint remains approximate and cannot move authentic
mainland. See [current reconciliation](../docs/OWNER_GEOGRAPHIC_RECONCILIATION.md).
