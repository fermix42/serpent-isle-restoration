# WP5 implementation progress

M1/WP4/WP5 are owner-authorized. This document records implementation components;
no partial stage is an installed candidate or campaign certification.

## Native bytecode movement component

`native_usecode.py` reads native function records and relocates selected instruction
blocks without decompiling/rebuilding the original story scripts. Original data,
strings, external tables, argument counts, event/caller identities and all original
jump destinations remain intact. Scratch/paired-map locals append after original
locals. Branches widen through native opcodes only if required. Unknown syntax or
noninstruction targets fail before output. The identity pass reproduced all1237
original functions and21576 original branch edges byte for byte.

`convert_movement_component.py` applies257 of263 movement contracts:158 literal
bindings,34 complete authored domain/allocation bindings, four exact mixed authored
branch tables, four authored NPC placement-table consumers, the existing Map00 sea
route and56 movement consumers of paired live/destination-base captures.54 unique
original capture sites record the outermost owner's map separately from nativeXYZ.
Native move_object receives its existing fourth coordinate map only at the selected
consumer; captured arrays keep their original length and values. Pure technical
lookup helpers preserve original table return shapes and source branch guards.

Six sites remain explicitly unresolved in this component:85D:057,8F2:075,8F2:09F,
8FA:164,9AC:0A3,9B6:0B6. Shared helper signatures/callers, saved returns, schedule/
query/creation/classifier integration and original opening validation must close
before final candidate generation. The output carries `.incomplete` and cannot be
represented as installable. No engine query API or path extension is assumed here.

`inventory/wp5-implementation-bindings.json` reconciles the omitted computed
71D:06A binding. Both Sunrise staging points1678,256,0 and1678,285,0 are selected
by the exact accepted ocean mask and complete detached allocation. R1 supersedes
the earlier Map00 aboveground-policy hypothesis. The converter rechecks the exact
approved stencil fingerprint/cells. This changes no ownership/ocean selectors and
requires no new geographic decision.

Two independent fresh movement stages have identical resource bytes and reports.
The existing independent original-format auditor reads the output.14 checks verify
all original function identities/data/externs/argument counts, unchanged unselected
functions, declared local additions, unchanged original intrinsic counts/arities
except pure owner-map getters, all263 move calls once, original external calls,
valid branch targets, exact coverage and incomplete status. The stage has1242
functions and21802 emitted branches; its full resource remains private.

Eight native synthetic checks execute contained-owner capture, real Map01 movement,
original XYZ length3, literal movement, a false branch over an expanded call, both
Map00/Map01 authored table selections and unique global NPC registry. They use
original native actor records with no-op campaign overrides and native item
activation. They are not original quest/opening progression. An earlier fixture
incorrectly used find_item's unsupported any-shape request and tried to store a
result in an instrument without quality; the corrected fixture uses native
get_cont_items and a physical lift observation. Failed evidence remains local.

```text
python tools/convert_movement_component.py --engine-source ENGINE_SOURCE --usecode ORIGINAL_USECODE --private-selectors PRIVATE_SELECTORS --output FRESH_WORKSPACE_TEST_OUTPUT
python tools/validate_movement_component.py --engine-source ENGINE_SOURCE --usecode ORIGINAL_USECODE --first FIRST_FRESH_STAGE --second SECOND_FRESH_STAGE
```

Engine-side focused fixture:

```text
python tools/test_cli/usecode_relocation_checks.py --run FRESH_RUN --base-patch PRIVATE_INITIAL_ACTOR_FIXTURE_PATCH --restoration-source RESTORATION_CHECKOUT --movement-stage PRIVATE_MOVEMENT_STAGE
```

The complete original resource and native imagery stay local. Source/tooling,
technical bindings and curated execution receipts may be public under the standing
engineering authorization. WP6 campaign qualification, WP7 and WP8 remain unstarted.

## Shared helper and packed-return closure

`--include-shared-helpers` extends the same relocation pass to261 applied movement
sites plus two preserved dormant8F2 sites; zero movement sites remain unresolved.
The existing entry review found no original direct/literal/NPC/egg entry for8F2.
Its native body and unusual loop remain byte-identical; arbitrary computed entry
remains unproven and no new restoration caller is invented.

9AC gains one highest native argument slot for destination map. Its original four
arguments retain their indices, its two original locals shift by one, and all113
reviewed direct callers push their bound map after original argument evaluation.
Nine captured-base caller domains retain their paired owner maps; complete
literal/random domains use approved bindings. Negative-X calls still capture the
actor's live map inside9AC and skip the original immediate-move arm. The original
2428,1124 fallback is explicitly Map00; source binding is checked against the
accepted authored replacement inventory. Both schedule calls carry their intended
map rather than an unrelated current/initial actor map.

85D's two complete reviewed caller domains bind Map01.9B6 derives its map from its
six approved authored destinations and applies it to native creation, movement and
duties, preserving original creation selection, flags, effects, fade/camera sequence
and caller interface. Its camera uses the already implemented native owner view.

Packed return capture8F6:03F stores the same Avatar capture's map in a new helper's
native persisted Usecode static, encoded map+1. Original quality slots, guards and
8F7's legacyXYZ decoder remain unchanged. Only the original8FA saved arm at0130
reads that companion map; original fallback arms remain Map00. Native save/load
restores the stored map even after it was overwritten on the other map before
loading, then real movement returns the selected actor independently of Avatar.

Two fresh shared-stage outputs and reports match byte for byte.15 structural
checks PASS, including declared9AC signature change, schedule arity changes,
original external call identities, all original data/externs, native branch targets,
and byte-identical8F2/8F7. Eight native checks exercise the original transformed9AC
positive/negative arms on both maps, sameXYZ cross-map arrival, and saved companion
map restoration in both directions after deliberately changing live stored state.
No original quest flags are forced. Original packed-return branches, the complete
Moon Eye sequence and campaign timing remain integration/qualification work.

The output still has `.incomplete`: remaining schedule replacement sites,
classifier/query/creation integration, original opening and candidate installation/
validation are not supplied by movement closure. Add `--include-shared-helpers` to
the earlier component conversion command to reproduce this shared stage.

## Map-qualified original geographic classifier

`--include-classifiers` qualifies the32 specific original993 returns using the
approved ownership stencil. Original predicate order, strict bounds, return codes
and northern/southern fallback results remain intact. A foreign allocation falls
through to the next original clause. Four direct993 callers carry their paired
map;90 callers of the unchanged994 interface remain unchanged.

An ordinary native extended Usecode function implements the immutable geographic
policy with a bounded decision tree. Independent native bytecode readback checks
all9,437,184 cells against the approved stencil, including3,000,606 selected cells.
Sixteen structural checks and20 focused native classifier checks PASS. The latter
are reused because993,994 and the policy function remain byte-identical between
the tested and final reconciled component outputs. See
`validation/wp5-classifier-component-execution.json`.

The converter also emits a sparse `usecode-patch` containing only changed/new
functions. The final patch must use that file as `usecode`, preserving accepted
DWD native built-ins950/98C. The complete local resource is readback evidence only.
The explicit759:2F1 opening transfer binds Map00 under the already approved shore
contract; original computedXYZ and guards remain unchanged. Natural opening
integration is underway; this component remains incomplete and uninstalled.

## Natural opening and remaining authored duty replacements

The fresh converted opening passes four native assertions: original Map01 initial
staging, original dialogue acknowledgements, genuine Map00 arrival with player
control, and arrival persistence through save/load. The Avatar starts478,2483,0,
observably moves398,2483,1, walks through normal pathfinding to the original shore
trigger416,2527, then original759 transfers to592,2527,0 onMap00. Eight native
acknowledgements advance the original dialogue. No checkpoint, teleport, forced
quest state or visible desktop interaction is used. The first harness stopped too
early; a weather-egg route and an overlong navigation query were corrected in the
harness. Those attempts remain local failures, not successful qualification.
See `validation/wp5-natural-opening-execution.json`; this does not certify every
equipment/timing/artwork detail or full campaign fidelity.

`--include-runtime-schedules` qualifies the four remaining explicitly reviewed
authored replacement sites403:341,428:179,428:297 and490:160. Every destination in
these four domains is Map00 under the approved stencil. Original four evaluated
arguments are preserved; native optional lift0 and destination map0 follow them.
Two fresh outputs match;16 structural checks pass with all eight shared/authored
schedule arity changes reconciled. Existing native schedule ABI validation is
retained; original quest branches remain for campaign qualification. See
`validation/wp5-runtime-duties-execution.json`.

## Reviewed detached-scene queries and creation

`--include-scene-queries` qualifies12 reviewed72B/shared7B2 nearby searches with
the source scene's outermost owner map. The new native optional map argument
selects/loads the query map without changing the active view. Original query
origin arrays, filters, radius and ordering remain native. Shared7B2 captures map
alongside its original position; it has no hardcoded secondary-map assignment.

Three original `update_last_created` placements receive that destination map.
72B:5E5 captures the replacement map before the original5EF source removal.
Scalar/empty/one-element original update arguments retain their native behavior;
the converter does not invent a landing when a query has no result. Original
creation operations, randomness, scheduled events, guards and callbacks remain.

Two fresh outputs match and16 structural checks PASS. The native engine API has
17 focused checks PASS (`29ad51b89`). Six further native checks execute original
transformed7B2 through scheduled event3 on a remote source: first-arm creation and
its duplicate-prevention search work in both map directions while Avatar/view
remain unchanged. Synthetic source/event setup is explicit; these are not original
quest progression or every-quality-arm qualification. See
`validation/wp5-scene-queries-execution.json`.
