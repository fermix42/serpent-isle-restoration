# WP8 Ded_Automaton Map01 staging

**Installed and validated:**62 registered-mod native assertions pass (38 staging/persistence/boundaries plus24 practical raft checks), with zero failures. The same62 pre-install checks passed. Installed manifest `8a2a0ab6a2d67723f8df544eed34a4946515c8043ea71fc5abcc7baf4b0de6a5`. Of979 protected files, only Usecode and its manifest change; the other977 retain hash and timestamp. A complete verified mod backup is retained.

The owner directs moving NPC185 from Map00 to Map01 at the same XYZ and keeping its schedule on Map01. This is an explicit offscreen actor staging exception, not a new world allocation or removal of a possible original actor. WP8 remains open.

## Conventional native correction

The existing startup helper A102 changes only its two Ded_Automaton map literals from0 to1; Hawk and all other initialization behavior remain unchanged. The original NPC initial record already belongs to Map01. All three original duties retain their times, activities and XYZ. Their native map-1 schedule fields mean current actor ownership, so after the map-only transfer they remain on Map01 without new schedule formats or engine behavior.

Existing saves have already executed startup. A small native helper A1F0 therefore checks whether NPC185 currently owns Map00, captures its current position and changes only the fourth position element (map) to1 before native move_object. It is idempotent on Map01 and skips map-1 removed/unplaced actors. It neither revives the actor nor changes flags, identity, inventory or activity. Original actor handler4B9 calls this helper before its unchanged original body. This supplies automatic correction through normal actor callbacks.

Sleeping actors need not promptly execute proximity Usecode. The original raft handler1F8 therefore calls the same helper before its unchanged original boarding code, ensuring an existing save is corrected before sailing. This is not a new quest prerequisite or boarding replacement. Both original handlers remain byte-identical after their five-byte call prefixes, including data, externs, arguments, locals and original branches.

Old saves are not rewritten at installation or magically migrated at load. The correction executes at the next native actor callback or raft interaction and is then saved normally. Native observations demonstrate the current continuation repairing outside viewing range, and independently repairing on distant raft boarding before actual vessel movement. New games begin with the actor on Map01.

## Qualification

The private candidate reproduces all296 payloads and its manifest byte-for-byte. Only the Usecode payload changes from the accepted mountain-top baseline; the other295 resources, including all Map01 resources, terrain, artwork, initial NPC data and schedule data, are unchanged. Native fixtures preserve exact live XYZ during map transfer, original duties, flags and inventory; observe physical Map01 chunk presence; and save/load the corrected state. Copied calendar prerequisites place disposable fixtures just before00:00,09:00 and21:00, after which normal clock events activate duties. Original preaching may fall back to loiter because its original parking location has no podium; this is native existing behavior, not a return to Map00.

Fixture Avatar parking and copied calendar prerequisites are setup, not campaign progress. No direct scripted invocation substitutes for callback/boarding observations. Original owner save archives, current gamedat, settings, executable and unrelated experiments are preserved. No production engine changes, mandatory DWD feature, new NPC, asset replacement or arbitrary barrier is introduced.

Current installation and registered-mod results are recorded in [the validation receipt](../validation/wp8-ded-automaton-map01.json). Restart Exult and load the existing same-mod save; no new game or save conversion is required. WP7 remains accepted/closed; WP8 remains open.
