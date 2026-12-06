# Native portability candidate and acceptance audit

The conventional native candidate is generated and installed separately. It has
no Restoration production-engine requirement, private metadata protocol, extra
native schedule/query argument or unrelated DWD runtime requirement. This is a
compatibility development candidate, not an official-executable acceptance or
full-campaign certification. The corrected DWD candidate and owner saves remain
preserved. Accepted O1/R3 geography is unchanged.

## Concrete local handoff

Native Candidate K reproduces all293 tested Candidate I resources byte-for-byte.
The latest isolated installation L uses exactly those resources and the unmodified official1.12.1 runtime, with
clearer save-protection warnings. All293 patch hashes and44 official runtime
hashes match their inputs. No gameplay launch or owner-save copy was performed.
In the local DWD workspace, the owner launcher is:

`test-output/stock-official-candidate-l/Launch-Native-Restoration.cmd`

Start a fresh game. Do not import original SI, sirdev, older partition or other
mod saves. The launcher uses an isolated conventional profile; no existing
candidate installation is replaced. Audio is disabled for this review profile.
Native camera composition is now the default; disabling it is an incomplete
diagnostic profile, not the recommended handoff. Generation and installation commands are in
[NATIVE_BUILD_AND_PROFILE.md](NATIVE_BUILD_AND_PROFILE.md).

Official runtime: v1.12.1, commit
`cacb4f584901dab59ff288c750d3622d3378435b`, x86_64, GCC15.2.0,
built March27,2026. Executable SHA256:
`267ae92e56910925af60d06cf3e0b6cfe1f54922f3a008ca39de843be9467ef8`.
This is a pinned target, not a certified numerical minimum supported release.
[Installation receipt](../validation/stock-native-default-handoff.json).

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
| Remote visions and control/quest state | Original Monitor live route, animation, duration, menu interruption and return; original Map01 mirror toMap00, repeat after save/load;26 helper boundary checks. Native17 mirror destination creations are qualified. [Experience](NATIVE_CAMERA_EXPERIENCE.md). Edrin/Ale eligibility and Sunrise Isle/Balance puzzle activation remain unqualified; no story flags were forced. |
| Native source requirements |26 pinned official1.12.1 source checks, with later CLI-host differences explicitly bounded. [API contracts](../validation/stock-official-1.12.1-api-contracts.json). Source inspection is not final official gameplay acceptance. |
| Reproducibility, publication and tracking | Independent lawful-asset generation, manifest-verified installation, source/tooling/receipts on development branches and issue12. Copyrighted assets, saves and raw captures remain local. No release/default-branch merge is implied. |

The [dependency matrix](OFFICIAL_EXULT_COMPATIBILITY.md) describes the native
replacement for each earlier engine dependency. No additional engine change or
upstream proposal is authorized or recommended on the present evidence.

## Demonstrated protection limitation requiring owner review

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

This is a concrete owner decision about acceptable native protection, not an
implicit weakening or an authorization for an engine modification. The preserved
DWD candidate retains its stricter guard. Keep native imports unsupported and
the protection review pending until the owner decides.

## Remaining gates and scope boundary

Official-executable gameplay acceptance remains the separate owner manual gate.
An [initial natural-play review checklist](OFFICIAL_ACCEPTANCE_CHECKLIST.md)
identifies expected behavior without treating opening success as full acceptance.
Source/API and CLI-baseline evidence do not substitute for it. Story-dependent
Edrin/Ale and Sunrise Isle/Balance sequences need appropriate original gameplay
states; the opening-state probes did not establish them. They are recorded as
unqualified, not demonstrated engine blockers. The inactive-map IFIX diagnostic
failure remains a bounded native loading-context constraint; active destination
loading and actual selected mechanisms pass.

Do not begin full campaign qualification, coastline refinement or sailing from
this handoff. Do not erase failed attempts, force quest flags or claim every
branch has been played because representative mechanisms pass.
