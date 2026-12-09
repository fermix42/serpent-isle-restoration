> December 8 update: owner approved implementation. This review is now installed and validated in the [combined batch](WP7_APPROVED_GEOGRAPHY_BATCH.md). Earlier hold/proposal statements below are historical. WP7 OPEN; WP8 HELD.

> **Owner decision:** visual correction accepted; installation explicitly held while further areas are reviewed. See the [held correction queue](../inventory/wp7-held-geographic-corrections.json). Nothing restored yet. Earlier review-pending wording below is historical.

# Missing coastal cliff cap — review proposal, December 8, 2026

The owner correctly identifies a missing cliff profile near Map00 (1983,2557).
The previous water fill removed black/void pixels but left the original coastline
visibly cut away. Passing black-pixel and collision checks did not establish that
the cliff assembly looked complete. **The further correction is prepared for owner
review, not installed. WP7 stays OPEN; WP8 stays HELD.**

The missing original graphic is the native mountain cap195/frame2 at
(1987,2559,0). Its canonical terrain instance was allocated to Map01. Adjacent
Map00 mountain pieces remain, so removing that cap opened the profile. This is a
scene-boundary composition problem rather than a missing frame or engine bug.

The proposal adds one ordinary native static coast cap on Map00 at the original
XYZ, using unchanged original artwork and native 4×4-tile, height 5 blocking. The
complete canonical Map01 scene, including its cap, remains untouched. The Map00
cap is new coastline scenery, not a copied NPC/scripted actor or an ownership
change to Map01. It restores the original visible coastal assembly without
returning the displaced scene to the ocean. Only one Map00 terrain anchor changes;
one custom template is appended and the whole existing shared prefix is retained.
The other 292 payloads are byte-identical, including graphics, objects, Usecode,
NPCs, schedules, eggs and Map01 resources.

The private comparison shows the currently installed water-fill profile beside
the proposed complete original cap using actual live native renderer captures.
A fresh roofed native atlas contains 144 pieces. 25 CLI assertions pass: physical
cap presence on Map00, all 16 cap cells block swimming and walking, the six prior
cliff-floor cells remain blocked, the cap persists after disposable save/load and
quest flags do not change. No preceding quest chain was automated or flags assigned.

The installed manifest and all 294 payload hashes remain unchanged while preparing
this review. 622 other protected existing files still retain bytes and timestamps,
including owner saves, active gamedat, settings, audio and executable. No new
engine behavior, installation, save conversion or sailing work is involved.

See the [review receipt](../validation/wp7-cliff-profile-review.json). Native art,
raw world records, candidate resources, save fixtures and comparison PNGs stay
private. Owner visual/geographic review is the remaining gate before implementation.
