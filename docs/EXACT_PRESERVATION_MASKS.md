> **December 6 simplified architecture:** [Current owner review](M1_OWNER_REVIEW.md)
> and [implementation specification](OWNER_DIRECTED_IMPLEMENTATION_SPEC.md) control.
> Map01 keeps complete original terrain; initial Map00 ocean is WP4. Earlier
> cropped masks, 64-tile envelopes, orange-contact worklists, corner terrain
> exclusions and deferred initial ocean requirements below are historical.
> Canonical ownership evidence remains applicable. No implementation authorization.

# Exact terrain preservation masks — approved MonitorA binding

**Current owner-directed supersession:** [M1 owner review](M1_OWNER_REVIEW.md) and
[implementation specification](OWNER_DIRECTED_IMPLEMENTATION_SPEC.md) control the
revised scope. Numerical counts and cut/projection examples below are historical
where superseded. No continuous-cut or shared mutable projection backend is
required by the revised proposal. No implementation or M1 acceptance is implied.

These are local analysis masks, not converted game resources or permission to fill
terrain. They describe approved Monitor retention plus remaining numeric hypotheses;
the geographic eligibility gate and other owner choices still apply.

| Mask | Preserved cells | SHA256 |
| --- | ---: | --- |
| Map1 |1717637| `a19c36e679c32de8aa21efe2788833791c34a14f44d28195447f5560cc2747cd` |
| Map0 |9406720| `38a87a21a6a26bcd0a62a7d0968a97f4f2c08e0a578e4af1e8e1fdecc4f4170b` |

The shared root-plan reproducer clears the exact24117-cell approved Monitor floor/
native-context footprint from the former proposed Map1 floor mask, then unions only
remaining Map1 whole-root footprints, conditional context footprints, exact detached
scenes and three mandatory original void-cell anchors. Both eliminated Monitor
collars are skipped. No bounding rectangle substitutes for the33-component selection.
The approved context has **zero Map1 mask overlap**. Associated roots remain0.

Map1 covers1120 reviewed point records with zero omissions. Map0 covers1166 point
records and164180 canonical/context footprint checks with zero conflicts. Map0's
conservative pre-WP7 recipe retains original terrain everywhere outside the five
exact detached-scene allocations; these allocations remain pending owner choice.
Both masks have `fill_authorized:false`. Original void cells are preserved as
original bytes, not repaired or promoted to safe landings.

The [root report](../inventory/root-ownership-reconciliation-proposal.json) records
source/policy digests, every union stage and checks. Raw9437184-byte masks remain
local: `m1-preserved-approved-monitor-A.bin` and `m1-map0-approved-monitor-A.bin`.
`audit_root_ownership_plan.py` requires original read-only records/contacts/upper/
static/inventory/floor inputs; its optional `--preserved-mask-output` and
`--map0-preserved-mask-output` must point outside the public repository. It refuses
to overwrite different retained mask bytes. Use the new approved-A contact/upper
fixtures, not the historical B fixtures. Original accepted masks remain retained
locally and in their prior public digest history.

These XY masks do not certify full actor-body clearance, wall/roof identity, all
movement classes, absence of duplicate reachable regions or campaign fidelity.
Candidate V04/V10 readback/native gates remain NOT TESTED. No restored coastline,
ocean fill, converter or sailing implementation is produced here.
