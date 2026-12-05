# Spatial helper caller domains

The [direct-call index](../inventory/spatial-helper-callers.json) covers117 original
calls across42 functions to85D,9AC and9B6. No direct call to8F2 was found. Arguments
are recorded in callee-local order, matching `Usecode_internal::call_function`:
popped arguments are stored into `locals[num_args-i-1]`. Intrinsic argument order
must not be substituted for this user-function convention.

Origin atoms are conservative unions, not evaluated array values. Fifteen caller
functions have analysis diagnostics. The classifier retains those diagnostics;
absence of a diagnostic is not a full branch/alias/quest proof.

## Finite caller destinations

85D has two original direct callers,4B5:208/263. Its two arguments are Y then X;
the helper constructs X,Y,0 from local1,local0. The destinations2918,1479,0 and
2874,1428,0 both currently bind proposedMap1. Preserve NPC181 identity, effects,
movement and its installed schedule together. The source verifier reproduces the
two scalar argument pairs; it does not certify subsequent duty execution.

9B6 has two direct callers,207:186 and9B5:154. Each supplies a three-entry authored
XYZ assignment domain. The six records retain caller/assignment provenance,
including repeated2967,32,0. Preserve the coupled actor/shape specifier, guards,
creation, movement, schedule and scene effects. A numeric map assignment is not
evidence of a safe native landing or permission to repair an authored position.

## Shared schedule helper9AC

The [113-call classification](../inventory/spatial-helper-caller-dispositions.json)
retains the native local convention:0=schedule,1=Y,2=X,3=actor.

| Direct-call class | Count | Treatment |
| --- | ---: | --- |
|Single-literal nonnegativeX/Y without diagnostics|71|Explicit authoredXYZ atZ0; proposed map lookup still subject to final ownership.|
|NegativeX without diagnostics|7|No immediate movement; captured-position/special fallback schedule behavior still needs map treatment.|
|Unresolved caller value domain|10|Trace caller tables/arguments before binding.|
|Function analysis diagnostics|25|Manual original-source review; do not use apparent constants to clear the diagnostic.|

For nonnegativeX, local4 remains false and the helper constructs the caller's
X,Y,0 for movement, installs the associated schedule and runs it. Carry the same
selected map through all three operations, rather than qualifying only the move.

For negativeX, the helper captures actorXYZ. At groundZ it uses capturedXY for the
schedule and skips immediate movement. For raisedZ it sets frame0/Wait; actors in
helper98D's authored roster receive an authored2428,1124 schedule with activity26.
The non-roster raised case does not acquire that fallback. Preserve these distinct
branches and original current-map/target-map semantics; do not globally map every
negative-X call to the captured location or the Monk Isle fallback.

The71 literal caller points are a subdomain of one movement site, not71 additional
movement sites or113 closed schedule paths. Thirty-five caller records still need
value/diagnostic review. The seven negative-X records need their capture/control
and schedule semantics checked even though they do not invoke the immediate move.

## Formation helper8F2: bounded absence of static entry

The [entry review](../inventory/spatial-helper-entry-reviews.json) found no original
direct call, literal8F2 function-reference candidate, initial type5 egg or initial
NPC usecode function assigned to8F2. Preserve its dormant body; no new restoration
rewrite is proposed solely because it contains spatial instructions. Computed or
dynamic entry has not been exhaustively disproved.

If a real entry is demonstrated or intentionally added later, argument0 is its
destinationXYZ base. The body first subtracts3 from Y, then constructs two
formation arms and applies actor schedules/IDs. Its counter starts0 and loops
while<7, indexing an eight-element NPC list. Native AIDX is1-based: index0 returns
scalar0, which `get_item` resolves to null. Do not silently start at1, extend the
loop, invent missing actors or otherwise repair this body as map qualification.
Carry a separate base map through a specifically reviewed restoration caller.

The only extra literal candidate in this helper scan,9B5:10E value9AC, is the
authored coordinateX2476 in an already reviewed XYZ assignment, not a callback.

## Coverage and remaining engineering work

All47 computed authored/caller movement sites now have explicit finite/subdomain,
shared-table or bounded entry-review records:41 numeric-domain sites, four84E
consumers and two8F2 sites. This closes the inventory's *missing domain-record*
category, not WP3 dependency closure. The numeric computed inventory contains259
records (169Map0,82Map1,8unresolved), including71 of9AC's113 direct callers.

Resolve the outstanding caller reviews, dynamic entry risks where material,
schedule/control effects, final structural ownership and required native tests.
Preserve legacy helper contracts and original array/index behavior. Restoration
map parameters/wrappers are proposed WP5 work after M1 decisions; none are
implemented here. No engine, usecode distribution, save or config was changed.
