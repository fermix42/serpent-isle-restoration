# Proposed map-qualified geographic classifier contract

This is a WP5 design contract, not a classifier implementation or approval of
region ownership. The original SI function993 is the compatibility reference.
The readable SI Fixes replacement has intentional differences and cannot be
substituted silently. The [bounded reference audit](../inventory/geographic-classifier-reference-probes.json)
evaluates nine probes against original instructions using reviewed native stack,
comparison and jump semantics. It publishes findings, not original instructions.
These probes are static evidence, not engine execution or exhaustive equivalence.

## Required behavior

Resolve the captured tuple `(map,x,y,z)` against the approved playable ownership
volume before applying original geographic predicates. An ownership volume is
the selected room or geographic allocation including its declared collars and
layer interval; it is not a rectangle inferred from a teleporter destination.
An original upper floor and a migrated lower room can therefore both retain the
same city return code at the same XY on different maps. Neither is a false copy.

Within an original owning volume, preserve993's ordered comparisons and return
codes, including strict edges, unreachable branches and fallback behavior.
Do not use inclusive rectangle helpers, reorder overlapping classes, rename
region codes or opportunistically fix original behavior in the separation patch.
No height term existed in993; Z selects the owning allocation, not a new set of
geographic codes. Context-only roofs/walls do not create playable region labels.

A vacated storage location is not an owning volume. It must not inherit the
original stored room's identity merely because its XY still matches993. Candidate
exterior is inaccessible by design; an accidental classifier invocation there
returns the original unknown code(-1) and is a validation failure if reached in
ordinary campaign progression. This explicit exterior treatment does not replace
the original northern fallback inside valid original geography. Future restored
ocean geography requires its own later semantic-region design.

Ambiguous overlapping ownership volumes are conversion/design errors. Do not
select a nearest room, prefer Map0 globally or infer a city from a nearby actor.
The common partition manifest must supply disjoint map/layer ownership selectors
and provenance. Exact selectors remain blocked on the outstanding room/context
decisions; numeric point ownership alone cannot satisfy this contract.

## Captures and callers

Keep the [94-site map-origin matrix](../inventory/geographic-classifier-dispositions-proposal.json):
994 captures Avatar XYZ and map together;6AF retains the map at its original
Avatar capture;8F9/8FA consume the map persisted alongside8F7's saved XYZ.
Do not replace a saved/captured map with the Avatar's current map at evaluation.
Pass map separately in restoration helpers without changing legacy XYZ arrays.
Keep caller comparisons, quest flags and return-code handling unchanged unless a
specific separately documented defect requires a correction. Classifier map
origins alone do not prove all caller branch behavior.

## Verified original distinctions

| Probe | Original result | Design consequence |
| --- | --- | --- |
| XY1392,496 | Logic21 | SI Fixes assigns its corresponding northern rectangle to Tolerance; do not import that change. |
| XY1536,512 | Tolerance22 | Preserve the distinct original northern classification. |
| Castle interior versus exact left/top edges | Interior0; both tested edges unknown-1 | Original comparisons are strict, not inclusive rectangle bounds. |
| XY384,1920 | Programmers Island30 | Original has this return; the SI Fixes replacement comments it out. |
| XY2384,2640 | Silver Seed32 | Preserve ordering; do not make the shadowed Maze branch reachable as an incidental refactor. |
| Northern/southern fallback probes | Ice Plains8 / unknown-1 | Do not turn every Map1 region into wilderness or every unknown northern exterior into valid Ice Plains. |

## Candidate validation obligation

For each final owning allocation, compare original993 results at interior anchors,
all predicate intersections and their immediate neighbors. Preserve original
ordering at overlaps. Exercise both same-XY maps and relevant lift intervals,
including actual-site upper structures retained above migrated rooms. Verify
vacated copies and context overhangs do not impersonate valid rooms. Test the
saved-map paths across transfer and save/load, and the live capture paths before
and after an entrance. Retain diagnostics and explicitly untested dynamic entry
paths. Nine reference probes are a regression seed, not this completed suite.
