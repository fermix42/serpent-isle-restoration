# Unbound alpha packaging

Independent mod version0.1.0-alpha.1, Git tagv0.1.0-alpha.1. This is separate from
DWD Exult versioning. The owner expressly authorizes packaging and publication
as a GitHub alpha prerelease, including the new iceberg graphics.

Follow Exult's root-CFG ZIP format: sirnative01.cfg beside the sirnative01/
directory, with native resources in sirnative01/patch. Include explicit directory
entries because native InstallModZip checks for them. Use ordinary Deflate,
relative slash paths and stable file attributes; package no engine/profile/saves.
The descriptor retains the tested native internal ID and portable mod macros.

The packaging tool consumes the pinned accepted manifest and an explicit resource
allowlist.268 derived resources are bundled.28 Map00 IFIX files that are exactly
identical to the user's original files are omitted and supplied by native base
fallback. Their expected hashes are recorded; all296 effective resources must
match the tested candidate. Empty/changed IFIX overrides remain included.

Sparse shapes.vga includes all62 accepted modified/custom entries, including the
64-frame ice shape234 and its12 actual rotation frames. Preserve original
frames0–25, native reflections, terrain/IFIX placements, tfa.dat and occlude.dat.
Do not package only scenery records and forget the artwork/footprint metadata.

Build from clean tracked source with tools/package_alpha.py, supplying the
accepted conventional candidate, original English SI/SS static inputs and a fresh
private output directory under the parent workspace's test-output. Build twice
and compare the ZIP, source ZIP, metadata and checksums. Read back every archive
member, inspect contents, and extract into a fresh conventional mod directory for the
Exult1.12.1 installation path. Verify installed/effective hashes and sprite frames.
Official1.12.1 has no --installmod switch; do not confuse current development
command documentation with that stable release. The earlier unsupported-command
probe is not a successful installation test.
Use existing native ship/raft checks against the extracted artifact as focused
regressions. Reuse earlier accepted qualification; no full campaign replay.

Corresponding original project source is archived from the exact pinned clean
commit. The release ships the mod ZIP, source ZIP, release-metadata.json and
SHA256SUMS.txt. Private fixtures, personal paths/settings, saves, complete original
game/runtime resources, research captures and credentials are excluded.

Create the release as a prerelease, not latest/stable. Pin the exact source tag;
do not move an existing tag or modify an already-published asset. Verify public
asset hashes after upload. Owner playability acceptance is bounded: full
playthrough, all platforms/party rosters/shorelines remain untested.
