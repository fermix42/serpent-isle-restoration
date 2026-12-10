# WP8 native ship sailing

The owner accepts the raft milestone and current geography, including mountain
coverage and maritime cleanup. Phase2 replaces the broken ship south of Monitor
with a free native sailing vessel at Map00(996,2791,0). WP8 remains OPEN for owner
playtesting; WP7 remains accepted. No purchase, deed, new NPC, dialogue, quest or
story flag is introduced.

## Implementation and original behavior

Local SI Usecode already supplies the native sails(251), raised gangplank(781),
lowered gangplank(150), seating and sail animation routines. These correspond to
BG's original sailing functions. They are reused, including party seating,
quality255 helm seats, plank handling, sail timing and vessel control. Native
Exult Barge_object movement, rotation and collision do all navigation. The SI
prow uses shape248 where BG uses665; SI already has the required artwork and
shape metadata. No BG artwork import or replacement steering system is needed.

The existing wreck is completed at its original north-facing6x22 footprint:
X991..996,Y2770..2791. Two damaged hull/prow frames are repaired, exact authored
scorch/debris leaves are removed, three decorative chairs are replaced by eight
native boat seats, and a mast, two sail pieces and native barge are added. The
original dock, hull/deck/rails and hold405 remain. Saved hold contents are retained.
The bounded dependency screen found no eggs, active NPCs or authored schedule
destinations within the replaced hull, and no individual handlers on the removed
damage shapes. Nearby docks, eggs, objects and scripts are unchanged. This is a
focused dependency screen, not a repeated campaign audit.

A sail-quality250 marker grants free use only to this vessel by extending the
original ownership-failure predicate. All original conditions remain for other
ships. Original raft functions and all preexisting overlay functions are byte
identical. Original game function bodies are read from lawful local inputs at
build time; source control contains the conversion recipe, not extracted code.

New games receive the complete vessel in initgame.dat. Existing same-mod saves
complete the serialized wreck on its first original gangplank interaction.
Migration is restricted to the original berth and exact wreck leaves. It does
not relocate the Avatar, companions, cargo or a previously sailed vessel. A
persistent local check for the marked sails makes repeat interactions idempotent:
a lowered plank can extend outside get_barge's native footprint, so testing only
the plank's barge membership would incorrectly build duplicates. This defect was
caught by repeated plank testing and corrected before owner handoff. No global
quest flag is used as migration state.

## Native validation

The existing unified CLI runs the normal executable on the authorized clean
compatibility host ea83ebc364e63260b5eb34ff7168ec6bec33a302, descended from the
approved dcf7e4f9 baseline. It adds no Restoration runtime behavior. Source
inspection covers gamewin.cc native input conversion, objs/barge.cc movement,
rotation and swim collision, native actor following, and SI intrinsic definitions.
This evidence remains distinct from owner acceptance on an official binary.

Controlled fixtures copy the existing same-mod continuation and park the Avatar
at the dock entrance. One test food item is placed in the original hold to test
cargo persistence. BG comparison uses a disposable original southern ship and
its original matching deed as setup. These are disclosed prerequisites, not
natural acquisition/campaign progress claims. Boarding, sailing, rotation,
disembarkation and save/load are actual engine actions with observed outcomes.

Coverage includes a longer native open-ocean voyage, quarter and half turns,
all current living companions physically aboard and ashore, afloat and docked
save/load, all component frames/positions/qualities, original hold contents,
leaving/returning/reboarding, repeated plank raising/lowering and original hold
gump operation. Quest flags, party identities and inventories are compared.
Collision fixtures use native walkable ground, icy ground with native ice
scenery, a boulder and a real frost-serpent actor held stationary solely in the
disposable fixture. Actual steering stops before obstacles. Fixture helpers and
terrain are never installed. The raft regression is also repeated.

Early failed tests remain private failures. In particular, direct actor-path
controls omit native follower setup, and stopping within the normal following
distance can leave companions aboard until the Avatar continues up the dock.
The same complete test passes with unchanged SI companion routines; no proposed
crew schedule workaround is retained. A zero-height ice object alone without
its icy land floor is not a representative native iceberg assembly.

Exact totals, hashes, installation and remaining limits are in
[the validation receipt](../validation/wp8-native-ship.json).

## Playtest handoff and limits

Restart Exult and use the existing Restoration mod and compatible save. At the
ship south of Monitor, double-click a gangplank; older saves complete the wreck
through that interaction. Lower the dock-side plank if needed. Double-click the
furled sails and let companions finish boarding. Use normal right-mouse steering;
release to stop. Double-click the sails to furl, lower a plank if needed, and walk
onto the dock. Continue along the dock so companions have room to follow. Save
normally; the vessel and contents remain where left.

Sailing uses native Map00 swim collision with no added ocean bounds or gates.
Natural obstacles and the6x22 footprint still restrict narrow passages. Not every
ocean tile, dock, shoreline or party roster has been exercised. Full campaigns,
all storyline permutations, hostile sea combat and official-binary certification
are not newly claimed. No speculative progression barriers were added.

Only Usecode and initgame.dat differ from the accepted geographic baseline;
300 other initial archive members and294 other payloads remain unchanged.
Map01, terrain, graphic resources, NPC/schedule data, settings, F12 reporting,
executable and all original saves remain unchanged. No production engine edits
or mandatory DWD dependency were introduced. Private game assets, saves, images,
fixture helpers and traces remain local.
