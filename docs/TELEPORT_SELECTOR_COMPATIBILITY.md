# Teleporter selector compatibility — required implementation contract

The83 cross-map rows identify routing requirements, not permission for an
unconditional native type7-to11 byte replacement. This contract takes precedence
over the historical `CONVERT_TO_NATIVE_INTERMAP_TYPE11` treatment label. Keep that
label for provenance; materialize the compatibility backend explicitly at S0.

Native `Teleport_egg` in `objs/egg.cc` initializes type7 object quality from the
low byte of data1. Type11 instead reads that byte as mapnum and does not initialize
the same quality. Its hatch ignores quality and always uses coordinates. The
shared setter still modifies quality/data1. Thus changing the type alone does not
preserve get/set quality or a later coordinate-to-marker selector mutation.
The625 indexed quality calls and bounded initial6B6 separation do not prove all
future dynamic consumers harmless. No further original-game replay is required
to establish this native semantic difference.

## Conservative selected backend

Preserve original native type7 records, quality, frame, activation and data fields.
Add restoration-only map routing metadata keyed by stable original root identity
and native record locator, using the same versioned partition/identity facilities
as context metadata. Proposed `<PATCH>/siregg.map` contains source identity and
coordinate destination ownership; it contains no duplicated original usecode.
All83 rows use this backend unless a later bounded proof permits native11 without
observable change. This is proposed engine work, not an existing engine capability.

For quality255, calculate native destinationXYZ from original fields and supply
the declared destination map to existing party teleportation. For other qualities,
retain original frame6, quality, wrapped-radius256, ordering/ties and no-target
behavior; resolve original marker identity in its declared logical search domain,
then use that marker's canonical owner map. Do not use the coordinate destination
map for a selector that now denotes a marker. Apply this rule to unchanged marker
rows too; two original unmatched selectors remain no-ops.

Quality reads and writes remain native type7 behavior, including255-to-marker and
back. A save stores original mutable egg data and stable identity; routing metadata
is resolved against the matching partition digest after load, never by quality or
transient address. New/edited destinations require explicit ownership provenance;
unknown domains fail candidate qualification rather than guessingMap0. Existing
unmodified games and newly authored native11 eggs retain their native behavior.
Party eligibility and native action clearing remain unchanged: this facility is
not the actor-by-actor continuous seam mechanism.

## Required implementation and verification

WP4 emits/reads back exact identity/routing records; WP5 and the engine implement
the opt-in hatch/search map qualification and save identity binding. No new
Usecode intrinsic or original quality rewrite is needed. Gate candidate acceptance
on read/write255/non255 round trips, save/reload, marker ordering and wrapped search,
two unmatched no-ops, correct cross-map arrival and unchanged legacy-game behavior.
These are future candidate tests, currently NOT TESTED. Reject a converter that
merely writes type11 for these83 rows without satisfying this contract.
