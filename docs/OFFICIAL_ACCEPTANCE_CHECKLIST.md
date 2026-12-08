> **December 7 scope clarification:** this remains the separate official-executable
> compatibility/release checklist. Bounded WP6 map-separation acceptance reuses owner
> DWD playtest observations and targeted CLI mechanisms; it does not require an
> automated full SI/Silver Seed campaign. Official results below remain NOT TESTED
> unless explicitly recorded on that executable. See the
> [current owner policy](../inventory/approved-wp6-targeted-qualification.json).

# Owner official-build review

This is an initial official-executable review, not full campaign qualification.
The agent does not launch or control the desktop. All entries below are currently
NOT TESTED on the official executable; CLI results remain separately recorded.

The normal owner playtest uses the existing DWD mod chooser; see [handoff](NATIVE_PORTABILITY_HANDOFF.md). This checklist is the separate future official-executable gate.

## Prepared compatibility installation

In the local DWD workspace, use:

`test-output/stock-official-candidate-o/Launch-Native-Restoration.cmd`

This selects `sirnative01` with unmodified official Exult1.12.1 and consolidated Candidate L,
whose293 resources match tested Candidate I. Normal saves/gamedat resolve inside
this isolated installation's save tree, outside mod resources. Normal music, digital sound effects and speech are enabled; please include listening in the manual review.
Preserved DWD installations and owner saves are separate.

Start a new game. Do not copy original SI, sirdev, older partition or other mod
saves into this profile: copied same-base SI saves can load without a warning.
The owner accepts that conventional save limitation. Fresh game required; foreign imports unsupported.

## Initial natural-play checks

| Action | Expected original behavior | Current official result |
|---|---|---|
| Complete the opening normally | Original sequence and teleport storm release control on the genuine shoreline. | NOT TESTED |
| Follow the original southbound route | Shamino physically appears and can join through original dialogue before the bear-skeleton/magic-bow area. His bark alone is insufficient. | NOT TESTED |
| Continue to that bow area | Shamino remains physically present with the Avatar; ordinary movement/control work. | NOT TESTED |
| Make a new save and reload it | Position, party membership and visible Shamino persist; no old save import is used. | NOT TESTED |
| Optionally leave/rejoin through original dialogue | Local dismissal and physical rejoin retain original behavior. Avoid choosing story progress solely for this check. | NOT TESTED |

Record observed failures, unexpected dialogue/control ownership and the new
isolated save slot used. Preserve that save for diagnosis. Do not teleport NPCs,
force party membership, unlock quest gates or overwrite the protected playtest.

## Mechanism review when naturally available

The original Monitor crystal-ball vision should remain live, pan with its original
scene, respect input ownership/menu pause and return automatically. Relocated
mirror views should show their authentic overworld destinations and return to the
Avatar. Native map transitions, both-map saves and selected relocated dungeon/
Silver Seed mechanisms still require official-executable observations.

Use legitimate gameplay access and appropriate original states. If a mechanism
is not available within this initial review, record NOT TESTED and defer it.
Do not start a full campaign, manufacture prerequisites or treat opening success
as acceptance of all later scenes. Controlled Edrin/Ale and Sunrise Isle/Balance/Eye tests pass on the CLI host. Their official-executable and natural progression behavior remain unqualified.

The [handoff audit](NATIVE_PORTABILITY_HANDOFF.md) and
[source/CLI evidence](OFFICIAL_EXULT_COMPATIBILITY.md) define existing bounds.
The official acceptance gate and supported release floor remain pending until
the relevant actual observations are recorded.
