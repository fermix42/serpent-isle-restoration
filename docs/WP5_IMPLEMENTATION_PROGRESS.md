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
