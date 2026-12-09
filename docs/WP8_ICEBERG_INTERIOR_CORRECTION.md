# WP8 iceberg interiors and cliff corner correction

The owner-requested repairs were installed and qualified on December 9, 2026.
WP7 remains accepted and closed. This is a local correction to the accepted
geography, with no geographic reallocation or sailing design change.

## Demonstrated cause and coverage

The exposed-floor cleanup protected individual iceberg sprite bounds but omitted
the enclosed flat snow and ice floors belonging to complete assemblies. It
therefore replaced valid interior artwork with ocean. Checking sprite anchors
and blocking footprints alone had missed this visual defect.

The whole Map00 scan covered terrain and IFIX: 10,685 ice pieces, 514 connected
footprint assemblies, and 209,152 interior tiles in 138 enclosed assemblies.
Comparison against the pre-cleanup reference and donor layouts identified ten
affected assemblies containing 136 lost floor tiles. All 136 were restored;
there are no remaining losses from this demonstrated cleanup pattern.
The 514 assemblies include connected icefields, not just individual icebergs.

The cleanup now protects enclosed assembly cores. Replaying the actual cleanup
retains exactly the 136 valid floors while preserving all 1,941 intended exterior
removals. It does not bring back the rectangular enclosure or exterior remnants.
The repaired flat graphics contain no palette indices 224 through 255, avoiding
the earlier flashing artifacts. Original native artwork and geometry are retained.

## Reported scenes and cliff repair

Full-resolution screenshot inspection and native scene reproduction corrected
the earlier manually transcribed coordinates. The reported Avatar positions are
(795,1168,1), (660,791,1), (400,533,1), and (320,501,1), all on Map00.
The earlier issue-capture receipt is explicitly superseded; it is retained as
history rather than treated as verified location evidence.

The missing northeast cliff cap is at (835,1183,0). An ordinary IFIX shape
195/frame 2 completes the junction between the original cliff faces, supported
by 29 native reference corners. The original low ice at that anchor remains.

Only three conventional resources change: `u7chunks`, `u7map`, and `u7ifix33`.
One terrain template is appended, and only 13 edited chunk pointers change.
Existing shared templates and static records are preserved. The other 291
payloads, including Map01, graphics, Usecode, IREG, NPCs and schedules, are
identical. There are no production engine changes or mandatory DWD dependencies.

## Native qualification

All 3,456 registered native assertions passed with zero failures: 3,154
before/reference/after checks, 24 actual raft lifecycle checks, and 278 checks
against the installed registered mod. All sessions completed normally.

Checks cover all repaired coordinates, map ownership, original-reference
collision, unchanged surrounding raft clearance at all ten assemblies, physical
cap presence, original low ice, and native save/load persistence. Actor state
for 356 actors and all 2,048 quest flags were retained. The original raft was
boarded, steered with physical companions, disembarked and reboarded, including
afloat and shore persistence. Native imagery of all ten repaired assemblies
and the cliff junction was reviewed.

These are disposable copies of a same-mod continuation, with disclosed
egg-disabled entry/parking teleports. They do not claim a full campaign or a
voyage to each location. Untouched geometry received an exhaustive comparison
for this specific pattern, not a new visual playthrough of every world tile.
Original resources, screenshots, saves and raw fixtures remain private.

## Installed candidate and preservation

Current manifest SHA-256:
`3be341f7c1543548b0ff98ef340bcc0ad22b57423303585a71c221be41f7a809`.
The formal WP7 accepted manifest `8102f6f2...` remains in the acceptance history
and in the verified full previous-mod backup.

All 294 installed payloads were verified. Among 643 protected existing files,
only the three intended payloads and the candidate manifest changed; the other
639 retain their bytes and timestamps. All 14 save archives, current gamedat,
settings, audio, executable and optional F12 workflow are preserved.

Restart Exult to refresh terrain, then load an existing save. No new game or
save conversion is required. Machine-readable evidence and bounded limitations
are recorded in [the validation receipt](../validation/wp8-iceberg-interior-correction.json).
