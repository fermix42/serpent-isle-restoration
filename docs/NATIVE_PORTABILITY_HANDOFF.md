> **Current milestone, December 8:** owner formally accepts map separation.
> WP6 is complete. The [WP7 native coastline candidate](WP7_COASTLINE_CANDIDATE.md)
> is installed for owner review:100 focused runtime and15 structural checks pass.
> Existing transport-upgraded saves remain compatible; no new game required.
> WP7 acceptance is pending and WP8 sailing remains held. This supersedes older
> pending-WP6/coastline status below.

> **December 8 metadata follow-up:** the inactive-map concern is
> [closed as diagnostic-only](INACTIVE_MAP_METADATA_RESOLUTION.md), with74 focused runtime assertions.
> No mod/production engine correction is needed. Map-separation owner acceptance
> remains pending; coastline and sailing remain held.

> **Current WP6 gate (December 7):** bounded map-separation qualification is complete;
> [68 additional runtime assertions and retained evidence](WP6_MAP_SEPARATION_QUALIFICATION.md)
> support explicit owner acceptance, which remains pending. Full campaign automation
> is a later release objective. Official-executable certification remains separate;
> coastline and sailing remain held. This supersedes older campaign-gate/status text below.

# Native portability candidate and acceptance audit

The conventional native candidate is generated and installed separately. It has
no Restoration production-engine requirement, private metadata protocol, extra
native schedule/query argument or unrelated DWD runtime requirement. This is a
compatibility development candidate, not an official-executable acceptance or
full-campaign certification. The corrected DWD candidate and owner saves remain
preserved. Accepted O1/R3 geography is unchanged.

## Concrete local handoff

**December7 installed spatial-script correction:** missing physical Batlin corrected at
unchanged XYZ through native Usecode;485 creation/placement sites reconciled,
including shared constructors and callbacks. 80 runtime assertions, 10 comparative
checks and 166 structural/privacy/provenance checks pass. The independently rebuilt
candidate changes only `usecode`;292 resources match Native transport D.
[Coverage and compatibility](SPATIAL_SCRIPT_RECONCILIATION.md) ·
[receipt and installation status](../validation/native-spatial-script-reconciliation.json).
Existing transport-upgraded native saves remain compatible; no new game is needed
for this update. Earlier transport warnings below still apply to old archives.

**Transport correction:** the existing DWD mod now uses Native transport D.
Load **Transport fix - resume Monitor (slot05)** or start a new game. Original
slots00–04 remain preserved with their older transport records. The current
world received only transport-record updates, with a complete prior-world/mod
backup. Settings and executable are unchanged. See the
[correction and validation limits](NATIVE_TRANSPORT_CACHE_CORRECTION.md) and
[receipt](../validation/native-transport-cache-correction.json).

Serpent Isle Restoration is installed as a conventional mod in the owner's
existing DWD installation. Select **Serpent Isle Restoration (Playtest)** from the
normal Serpent Isle mod list. No separate engine installation or special launcher
is needed. The installed mod uses all293 Native transport D resources; only
`initgame.dat` and `usecode` differ from Candidate L. The mod installation
preserved the DWD executable, personal settings and original save archives.
The subsequent owner-authorized general host correction updates only Exult.exe
and its build provenance, with the old executable backed up; personal settings,
mods, saves, graphics choices and Enhanced OPL3 Stereo remain byte-identical.
[Host correction receipt](../validation/dwd-monitor-host-corrections.json):
40 focused checks and6 installed-host checks pass for inventory retention,
native victory playback, fresh mod startup and copied-owner-state resume.
These are general host bug fixes, not new Restoration engine dependencies.
Existing ground items are not cleaned from saves.

A fresh game is required. Foreign save imports are unsupported. Ordinary mod save
isolation is accepted. The mod remains independent of DWD engine enhancements;
official Exult compatibility is a separate validation gate, not a requirement to
playtest without DWD's graphics/music features.

The earlier isolated official N handoff failed because its configured writable
parent directories were missing. That installation is preserved. The installer
now precreates the complete hierarchy; an official headless control passed native
extraction/world initialization after that correction. This does not certify
manual official gameplay. [Delivery/startup receipt](../validation/native-mod-delivery-correction.json).

Official runtime: v1.12.1, commit
`cacb4f584901dab59ff288c750d3622d3378435b`, x86_64, GCC15.2.0,
built March27,2026. Executable SHA256:
`267ae92e56910925af60d06cf3e0b6cfe1f54922f3a008ca39de843be9467ef8`.
This is a pinned target, not a certified numerical minimum supported release.
[Consolidation receipt](../validation/stock-native-consolidation.json).

## Consolidated controlled validation

Thirty-nine scoped assertions pass:11 Edrin/Ale camera/control/persistence checks,12 complete-offering checks,10 missing-Eye checks and6 incomplete-offering checks, counting original and candidate comparisons. Thirteen separate reachable-vision side-effect assertions also pass. All152 project structural/privacy/link checks pass. [Controlled results](../validation/stock-native-controlled-mechanisms.json) disclose setup and failed experiments; these are not campaign or official-executable acceptance.

## Requirement-by-requirement development evidence

All gameplay results below use the owner-approved pre-Restoration CLI baseline,
with only documented CLI observations added. They are distinct from the final
official executable gate. Existing evidence is retained for unchanged functions
and resources; relevant new boundaries were tested separately.

| Requirement | Current evidence and limit |
|---|---|
| Conventional initial world and unique identities | Native Exult-format initgame,356 actors, unchanged inventory bytes, canonical roots and88 native intermap egg conversions. Native startup readback matches all356 reference actor states. See [startup/returns](../validation/stock-native-startup-and-returns.json). |
| Natural opening, storm, physical Shamino reunion | Eight original-sequence assertions pass through walking, dialogue, bow area and save/load. [Reunion receipt](../validation/stock-baseline-companion-reunion.json). This covers Iolo's opening placement and Dupre's original removal, not their later campaign reunions. |
| Maps and dungeon access | Eight native transition/save assertions, including both directions and the snowy allocation. Entrance setup is explicitly synthetic; subsequent walking/egg arrivals are native. [Transitions](../validation/stock-baseline-transitions.json). |
| Schedules, party and timing | Native ordinary duties; Shamino/Hawk transfer at original activation boundaries; no eager future-duty assignment moves. Six raised holding/clock/save checks and13 real dismissal/rejoin assertions pass. [Deferred/dismissal](../validation/stock-native-deferred-and-dismissal.json), [Hawk boundary](../validation/stock-native-mirror-and-schedule-boundaries.json). Later story release/resurrection contexts are not certified. |
| Saves on both maps | Native roundtrips and saved return captures pass. Conventional profile discovery and separate save/gamedat paths pass. Strict incompatible-save refusal has a demonstrated residual below. |
| Environment, collision and Silver Seed | Eighteen scoped terrain/dungeon/static-fix/lever assertions; original lever operation and persistence. New source comparison covers72 static samples:32 blocked and40 clear, with3 dynamic actor centers excluded. [Environment](../validation/stock-native-environment.json), [collision](../validation/stock-native-collision.json). |
| Remote visions and control/quest state | Original Monitor live route, animation, duration, menu interruption and return; original Map01 mirror toMap00, repeat after save/load;26 helper boundary checks. Native17 mirror destination creations are qualified. [Experience](NATIVE_CAMERA_EXPERIENCE.md). Controlled Edrin/Ale and Sunrise Isle/Balance/Eye mechanism tests now pass against original SI. Explicit flags/items and Edrin health setup are disclosed in [controlled tests](NATIVE_CONTROLLED_MECHANISMS.md); progression is not certified. |
| Native source requirements |26 pinned official1.12.1 source checks, with later CLI-host differences explicitly bounded. [API contracts](../validation/stock-official-1.12.1-api-contracts.json). Source inspection is not final official gameplay acceptance. |
| Reproducibility, publication and tracking | Independent lawful-asset generation, manifest-verified installation, source/tooling/receipts on development branches and issue12. Copyrighted assets, saves and raw captures remain local. No release/default-branch merge is implied. |

The [dependency matrix](OFFICIAL_EXULT_COMPATIBILITY.md) describes the native
replacement for each earlier engine dependency. No additional engine change or
upstream proposal is authorized or recommended on the present evidence.

## Accepted conventional save policy

Native profile separation prevents ordinary cross-discovery of saves. It does
not enforce partition compatibility when someone manually copies a foreign save.
In the disposable conventional-mod test, an original SI save shared `SILVER SEED`
identity and loaded without a warning. Hawk then changed from native Map01 to the
original world's Map00, demonstrating actual incompatible world replacement.
The original source save was unchanged; no owner/candidate save was imported into.

Changing the identity instead reaches the original Yes/No mismatch prompt. Native
cancellation preserves extracted gamedat, but the prompt permits an override.
Official restore compares against the base static initgame identity, not mod
title/partition ABI. Descriptor naming alone cannot create strict archive refusal;
post-load Usecode cannot recreate a guarantee that must act before extraction.
The ten diagnostic assertions demonstrate these behaviors; they are not a PASS
for safe incompatible-save loading. [Save limitation receipt](../validation/stock-native-save-identity.json).

The owner explicitly accepts conventional native isolation and this imported-save limitation. A fresh game is required; foreign imports remain unsupported. No engine save-protection modification is authorized. The preserved DWD candidate and guard remain unchanged.

## Remaining gates and scope boundary

Official-executable gameplay acceptance remains the separate owner manual gate.
An [initial natural-play review checklist](OFFICIAL_ACCEPTANCE_CHECKLIST.md)
identifies expected behavior without treating opening success as full acceptance.
Source/API and CLI-baseline evidence do not substitute for it. Controlled Edrin/Ale and Balance/Eye function tests are now documented separately from natural progression. Their success does not certify the preceding quests or every later scene. The inactive-map IFIX diagnostic
failure remains a bounded native loading-context constraint; active destination
loading and actual selected mechanisms pass.

Do not begin full campaign qualification, coastline refinement or sailing from
this handoff. Do not erase failed attempts, force quest flags or claim every
branch has been played because representative mechanisms pass.
