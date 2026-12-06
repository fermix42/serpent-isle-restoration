# Validation and fidelity plan

Produce exact-revision structural receipts with
`python tools/write_structural_receipt.py --output validation/structural-execution-receipt.json`
from a clean committed research tree. The tool executes validation, records the
tested commit/tree, interpreter, command/result and individual checks, and rejects
a changed worktree. Commit output as a receipt-only successor; do not relabel that
successor as executed. Candidate/native gameplay, campaign and owner approval
remain separate evidence.

## Evidence levels

1. Structural catalogue validation: IDs/counts, source references, known unresolved
   expressions, correct bytecode-site/function associations, no raw resource exports.
2. Original-reference observation: real native actions after synthetic setup,
   actual arrival, input ownership and exact party/quest state recorded privately.
3. Generated-world checks: deterministic output, partition coverage, unique NPCs,
   terrain/IFIX/IREG/egg relationships and absent duplicate/lost content.
4. Converted gameplay: every affected transition both ways; companions, schedules,
   quests/scenes, object interactions, environment and save/load across maps.
5. Practical campaign validation of SI and Silver Seed, then explicit owner acceptance.

Levels1/2 contain existing evidence. Levels3–5 have not been completed. A successful
load, entrance or isolated suite never establishes campaign fidelity/release readiness.

## Required execution rules

Use the integrated DWD CLI and ordinary executable/build. Fresh disposable run
names/configs/save trees are mandatory. Read original inputs only. Native teleport
is setup, not travel evidence. Reacquire object references after teleport/load.
Use structured identities, collision and controls; screenshots are for visual
verification. Respect live input ownership; cancellation is not completion.

Bounded path failures and unknown-region flags are not proofs of isolation.
Inspect both sides, physical obstacles and source scripts. Retain failed tests
and harness mistakes with corrections. Never force flags, inventory or actor progress.

## Structural check

`python tools/validate_project.py` needs no game files. It checks curated inventory
coverage, links, allowed payload types and absence of prohibited raw-data keys.
Before every push, inspect the exact staged path list and diff; automated extension
checks supplement, not replace, review of proprietary/private content.

## Conversion and regression matrix

Track region/transition or dependency ID, original reference, proposed correction,
commit, automated result, practical result, limitations and owner acceptance.
Map0→secondary, secondary→Map0, same-map internal and special/callback routes are
distinct. Include saved dynamic returns, NPC uniqueness, schedule map ownership,
party eligibility, marker resolution and reload after world replacement.

Compare files AND directories in original assets, normal saves/configs, installed
mods and profiles before/after. Existing investigation protected2148 entries.
Keep user paths/fixtures local; publish only aggregate preservation results.

Ocean checks additionally cover continuity, coast edges, collision and world-map
representations. Sailing adds ship lifecycle, companions, docking, persistence,
island access and quest sequence-breaking. Final gameplay acceptance belongs to owner.
