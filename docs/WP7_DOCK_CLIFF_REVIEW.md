> December 8 update: owner approved implementation. This review is now installed and validated in the [combined batch](WP7_APPROVED_GEOGRAPHY_BATCH.md). Earlier hold/proposal statements below are historical. WP7 OPEN; WP8 HELD.

# Dock-side cliff end caps — held review proposal, December 8, 2026

The two blunt cliff tips near Map00 (2110,1247) have been researched and capped in
a private native candidate. **Nothing is installed. All queued geographic changes
remain held. WP7 stays OPEN; WP8 stays HELD.**

## Original assembly and correction

Both original and installed maps have the same unfinished ends. The native
mountain-top objects at lift 5 continue to Y1247, with vertical side pieces but no
closing southern front. Transparent floor48/frame4 is exposed beneath the tops.
This is inherited unfinished exterior scenery, rather than a cap relocated to
Map01. Existing intact native corners and front faces provide the matching forms.

The proposal closes the two ends at X2063–2083 and 2111–2131,Y1247,Z0. It replaces
four ordinary static end segments in place with matching native corner forms and
adds eight front-face pieces at blank terrain anchors. The forms are the original
southwest corner195/frame7, alternating front395/frames4–5, and southeast
corner195/frame4. Native TFA for both families is identical: solid 4×4 footprint,
height 5, class0. Existing XYZ and the original cliff footprints are retained; no
coastal footprint grows toward the dock. No original sprite or metadata is edited.

Only 12 exact terrain anchors change. Five custom templates are appended while the
complete previous shared pool remains byte-identical. u7map and u7chunks change;
the other 292 payloads, including graphics, Usecode, IFIX/IREG, NPCs, schedules,
eggs and Map01 resources, are unchanged. The existing mountain tops and the
cavern walls/contents behind the front remain at their original coordinates.

## Runtime, dock and scene guards

The nearby original teleport/platform assembly is identified in the retained
transition inventory as T-094, source (2071,1237,1), original coordinate destination
(813,526,0). The current compiled mechanism and its IREG are not altered. The cap
footprints begin at Y1244, outside the platform and egg's activation neighbourhood.
Their physical presence is checked. The original teleport sequence is not replayed
solely for this scenery correction; no new transition or quest behaviour is added.

The existing unified CLI uses disposable copies of the current same-mod save,
native teleports with eggs disabled, normal elapsed time and actual engine
observations. 16 before and 237 proposed assertions pass with zero failures:

- All 192 cap-footprint cells retain native ground swimming/walking collision and
  dungeon-lift, ice-dungeon and light-count metadata on active Map00.
- All 12 native cap pieces are physically present once, without stale duplicated
  mountain objects. They persist through disposable save/load.
- The egg, platform, seven dock floor sections and two dock posts remain present.
- Four 12×12, height 4 native swimming footprints on the dock approaches are clear
  before, after and after save/load. Observers are parked outside the tested area.
- Quest flags remain unchanged. No flags or campaign progress are assigned.

The 144-piece native roofed atlas and live/post-load renderer captures show both
complete fronts. The cap footprints contained 70 entirely black tiles and 5908
black pixels before; afterward they contain zero black pixels. There are also
zero exposed cycling-palette pixels under the caps, guarding against the earlier
flashing-placeholder failure. Static clearance does not qualify a raft voyage or
activate WP8.

## Review and preservation

Two independent conversions reproduce all 294 payload hashes. The installed
manifest/all 294 payloads and 622 other protected existing files retain bytes and
timestamps, including owner saves, current gamedat, settings, audio and executable.
The private before/after view includes both tips and the original dock; no current
planner baseline or painted intent is replaced.

See the [receipt](../validation/wp7-dock-cliff-review.json) and the
[held correction queue](../inventory/wp7-held-geographic-corrections.json).
This layer is independent of the accepted-but-held southern cap and the revised
icy-bank proposal. It must be composed with accepted layers over one verified
baseline after the owner explicitly releases the installation hold. Native art,
resources, extracted records and raw save fixtures remain private. No production
engine code or new graphics are required.
