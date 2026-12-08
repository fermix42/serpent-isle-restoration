# Spatial script reconciliation — December 7, 2026

Owner regression [#14](https://github.com/fermix42/serpent-isle-restoration/issues/14)
exposed a missing physical actor despite successful dialogue. This correction is
conventional mod Usecode. Geography, engine, audio, original XYZ, original script
waits and quest predicates are unchanged. It is an unpublished engineering
candidate; full campaign and official-executable acceptance remain separate gates.

## Cantra and Batlin

The physical Batlin representation in this vision is a temporary shape318 actor,
NPC number -1, at **200,151,6**, initially Wait15 and frame25. It uses Batlin's
portrait; moving canonical NPC287 would repair the wrong identity. Original
function207 creates this stand-in at original site **207:0BE**, before the remote
camera runs. Native creation inherits the active map unless its location includes
a fourth map element.

Original SI creates the actor on Map00. Cantra NPC64 is moved to **203,151,6**
by9B6 and runs the original patrol29, dialogue, combat/scene callbacks and return.
In the separated candidate that destination correctly belongs to Map01, but the
stand-in was still created on the Monitor ball's Map00. Its portrait/dialogue
could execute while its body was absent from the viewed scene. The corrected
array places it on Map01 at unchanged XYZ. Cantra remains the camera actor;
the original return selects Avatar again. No replacement timer or actor/quest
flag repair is introduced.

The final controlled comparison observes the actual native chunk objects, actor
maps, lift, schedules, visibility and animation. Both versions show16 Cantra
frames and the same dialogue sequence. Reference duration31.75seconds;
corrected32.27seconds. Physical Batlin frame25 and its original schedule transition
are observed. Avatar XYZ/map stay fixed during the remote view; control and native
post-scene persistence pass. Setup assigns149=true,738=false,42/139/140=false
in disposable copies; it does not certify the preceding disappearance quest.

## Family reconciliation

The [source inventory](../inventory/native-spatial-script-reconciliation.json)
accounts for **all485 syntactic creation/placement sites**, including unreachable
sites omitted by conservative flow analysis:107 `create_new_object2` and378
`update_last_created`. The earlier8782-site dependency ledger remains an index,
not physical runtime proof.

| Family | Reconciliation |
|---|---|
|326 live-position placements|Capture the outermost owner's map with the original position capture. Preserve original XYZ arithmetic. Explicit source reviews resolve conversation/event joins and selected-position branches.|
|115 authored placements|Use the existing approved native allocation lookup. No new geographic classifier or world allocation is introduced.|
|22 existing bindings|Retain reviewed9B6/helper placements and all17 mirror creation qualifications.|
|17 new constructor caller bindings|Forward native XYZ/map arrays through the existing helper signatures. Two scalar/container callers remain native.|
|Shared constructor9AB|Accept size3 **or size4** as coordinates. Preserve scalar/object and five-element click-target behavior. A real engine boundary test caught the missing size4 arm before delivery.|
|Other22 placement sites|Preserve nine scalar/one-element sentinels, seven local click contexts, five caller-qualified helper consumers and one unreachable post-abort body.|
|263 moves /113 shared callers|Retain261 corrections, two dormant bodies, paired saved returns and approved authored destinations.|
|104 schedule assignments /215 activations /two modifications|Retain native actor-map duties and original activation boundaries. Shamino/Hawk handoffs remain; future assignment does not eagerly move an NPC. Fawn NPC53 modifications stay Map00.|
|164 path calls|Retain actor-map paths, callbacks and failure handling. Reviewed initial holding-map crossings use the original preceding movements; no destination teleport or cross-map walker is added.|
|1578 immediate/delayed arrays|Retain receiver, event, original instruction sequence and delay. Steps use actor ownership; contained creation/placement operations are reconciled above.|
|15 camera sites /other identity operations|Retain native camera composition, object/party identity and unplaced/container semantics. Summon/resurrection retain local native contracts.|

No original strings, external references, guards or unrelated instructions are
rewritten. The changed9AB size discriminator explicitly preserves its other
argument forms. Relocation readback checks every native branch boundary. Existing
schedule, mirror, transport and saved-return evidence retains its stated scope.

## Runtime coverage and corrected audit claims

The [receipt](../validation/native-spatial-script-reconciliation.json) separates
source coverage, controlled setup and runtime assertions. It includes Cantra,
the default vision, a synthetic reverse-origin Moon Eye boundary, Edrin/Ale,
the Banes vision, six placement/constructor boundaries, natural opening/physical
Shamino reunion and a copied owner archive. These are native engine actions,
not fabricated campaign progress.

The reverse-origin fixture places an ordinary Moon Eye on Map01 solely in a
disposable resource copy; its original scene remains Map00. This demonstrates
the creation-map mechanism, not a claim that an unmodified fixed Moon Eye has
naturally moved. The retained Map00 default vision also remains valid. An
initial test incorrectly expected that retained scene on Map01; it is recorded
as an expectation error. The decorative ball at200,1474 did not activate a
vision through the tested original route and is not counted as a scene PASS.

The Banes branch compares actual NPC262/263/264 ownership and native chunk
presence. Its opening snapshot gives Anti_Sham264 zero health, stalling the
original reference patrol as well as the candidate. Only the copied264 health
is made1; production actor data is unchanged. Both actionable sequences return
in approximately31seconds with matching dialogue and observed frame diversity
2/2/10. Edrin uses the previously disclosed fixture-only health prerequisite.
Neither comparison certifies natural prerequisite acquisition.

An earlier all-actors-unchanged Edrin assertion was invalid: the original scene
changes NPC16's map/placement and NPC37's schedule. The same changes occur in the
candidate and persist. Physical presence and faithful side effects replace that
structural assumption; ordinary moving NPCs are not required to freeze during a
save observation. Failed fixture/build/expectation attempts remain local and are
listed in the receipt rather than relabeled as passes.

Every source site in the creation/placement family is accounted for; every story
branch has **not** been played.
Later release/resurrection contexts, interrupted in-flight scenes, complete
Silver Seed/campaign fidelity and final official-executable acceptance remain
NOT TESTED. No coastline, sailing, combat experiment or engine work is resumed.

## Installed handoff and existing playtest saves

The correction is installed in **Serpent Isle Restoration (Playtest)**. Restart
the mod and load your existing transport-upgraded save to load the new Usecode.
The complete previous mod is backed up beneath
`backups/restoration-spatial-20261207-ee4da46` in the application root.
All293 payloads verify;319 protected engine/configuration/descriptor/save/current-world
files retain bytes and timestamps. Three additional copied-save checks pass on
the unchanged installed executable. Its older CLI lacks the new read-only registry
observation; full356-actor validation uses the authorized compatibility host.

This update changes only `usecode`; all292 other accepted resources match exactly.
No world/actor/transport format, function identity or persistent helper storage is
changed. An actual copy of the latest owner archive loads and passes Avatar,
all356 actor identities/maps/duties, quest flags and native save/load checks.
Original saves and configuration remain byte-identical.

Existing transport-upgraded saves from this same native candidate remain compatible; a new game is
not required for this script correction. A completed vision is not replayed or
retroactively cleaned from a save. Use a save before the vision to see it again.
Resuming a save made inside an already broken scene is not qualified. This update
does not upgrade older saved transport records; the existing slot00–04 transport
warning remains applicable. Foreign
original/DWD-partition imports remain unsupported; no owner save is rewritten.

## Reproduction

Use the existing unified CLI with the pinned pre-Restoration baseline and its
read-only temporary-actor tile observations. `stock_spatial_scene_checks.py`
supports `cantra`, `default`, `reverse` and `hounds`, with explicit disposable
original/candidate gamedat inputs. `stock_spatial_placement_checks.py` exercises
the real native emitters and original constructor helper; its synthetic controls
and no-op campaign overrides are not campaign evidence. Existing Edrin, opening
and companion scenarios are reused.

Generate twice through `build_native_candidate.py`, then use
`validate_spatial_placements.py` with both outputs, the accepted prior candidate,
original local Usecode and pinned official source. The older DWD metadata
validator does not accept this conventional native world profile; its offset
failure is retained. Native validation instead proves two identical rebuilds,
all485 identities, official intrinsic arities, branch boundaries, exact generator
provenance and byte-identical retained world/camera/mirror resources.
