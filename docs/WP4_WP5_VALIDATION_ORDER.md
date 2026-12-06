> **M1 accepted; WP4/WP5 implementation authorized — December 6.** R1/R2/R4
> approved; O1 and R3 Option A remain binding. Implement demonstrated prerequisites,
> deterministic two-map generation, initial Map00 ocean and map-aware integration.
> Stop at isolated integrated-candidate handoff before full WP6 campaign qualification,
> WP7/WP8 or release. Earlier pending/unauthorized statements below are historical.
> Authority: [owner approval](../inventory/approved-m1-implementation.json).

> **R3 Option A approved — December 6:** complete turret, snowy setting and
> associated dungeon belong on Map01; restore native ocean on Map00 in WP4.
> Existing selectors and88 native Type11 links unchanged; T-061/T-067 stay Type7
> on Map01. R1/R2/R4 remain pending. M1 not accepted; implementation not authorized.

> **December 6 simplified architecture:** [Current owner review](M1_OWNER_REVIEW.md)
> and [implementation specification](OWNER_DIRECTED_IMPLEMENTATION_SPEC.md) control.
> Map01 keeps complete original terrain; initial Map00 ocean is WP4. Earlier
> cropped masks, 64-tile envelopes, orange-contact worklists, corner terrain
> exclusions and deferred initial ocean requirements below are historical.
> Canonical ownership evidence remains applicable. No implementation authorization.

# Proposed WP4/WP5 implementation and validation order

**Current owner-directed supersession:** [M1 owner review](M1_OWNER_REVIEW.md) and
[implementation specification](OWNER_DIRECTED_IMPLEMENTATION_SPEC.md) control the
revised scope. Numerical counts and cut/projection examples below are historical
where superseded. No continuous-cut or shared mutable projection backend is
required by the revised proposal. No implementation or M1 acceptance is implied.

The [machine-readable manifest](../inventory/m1-validation-order-manifest.json)
maps all11 requested M1 deliverables to current evidence, remaining work and20
validation requirements. It also defines a12-stage dependency graph. This is a
design artifact, not implementation permission, M1 acceptance or candidate PASS.
O1 is approved and bound. Remaining geographic justification and O2–O5 gate
schema freeze; no full M1 acceptance or implementation authorization is inferred.
Monitor seams are eliminated; other engine facilities require a justified split.

## Order and dependencies

| Stage | Work | Required predecessors |
| --- | --- | --- |
| G0 | Finish independent M1 design; present one owner package; record approved partition | Existing research, without repeating accepted investigations |
| S0 | Freeze input/rule digests and interface/archive schemas | G0 |
| E0 | Save partition preflight before destructive extraction | S0 |
| E1 | Owning-map remote loading, queries, roof setup and fixup routing | S0 |
| E2 | Initial actor maps, schedule maps/replacements/revert/persistence | E0,E1 |
| E3 | Only justified remote view/context/cut interfaces; none for retained Monitor | E1,E2 |
| D0 | Offline deterministic converter implementation | S0 |
| D1 | Fresh local staged candidate resources/manifests | D0 |
| U0 | Restoration usecode corrections against frozen interfaces | S0,E1,E2,E3 |
| V0 | Structural readback and repeat-generation comparison | D1 |
| V1 | Disposable separated-candidate integration | E0,E1,E2,E3,U0,V0 |
| V2 | Original SI/Silver Seed campaign fidelity and owner gameplay acceptance | V1; later WP6 |

After schema freeze, offline data generation and engine prerequisites may progress
independently. Generation does not authorize launching a partial campaign candidate
before its required prerequisites pass. Build the same ordinary Exult executable;
use isolated runtime configs, never a second engine tree or altered simulation.
If the final partition makes an interface unnecessary, record a bounded reviewed
not-applicable disposition and its evidence rather than implement redundant code
or silently skip its dependency. No work in this graph implements ocean or sailing.

## What the validation requirements prove

- V01–V03 cover source/schema contracts, complete root/container/barge identity,
  resource serialization, shared-template variants and deterministic readback.
- V04 covers complete spatial volumes and roof/ice/light/collision/visual/exterior
  properties. A coordinate or root-count match cannot certify this requirement.
- V05–V07 cover directed egg fields, dynamic markers and scripted movement domains.
  Reuse original observations and group equivalent mechanisms; target exceptions.
- V08–V12 cover initial placement order, schedule/control states, continuous cuts,
  callbacks, remote queries/loading and source-relative creation/delayed work.
- V13–V14 cover geographic return-code compatibility and scene/camera view domains.
- V15–V16 cover rejection before extraction and genuine multi-map persistence.
- V17–V18 cover environmental/proximity behavior, Silver Seed and native fixups.
- V19 protects original assets, configs, saves, accepted features and experiments.
- V20 belongs to later campaign/owner acceptance, not exhaustive M1 quest replay.

Each machine-readable requirement states its scope, method and required result.
All20 currently say NOT TESTED ON SEPARATED CANDIDATE. Accepted original-reference
evidence remains accepted; this status does not erase it or demand that it be rerun.
Candidate checks must inspect actual map/arrival, UI/control state and assertions.
Dispatch, cancellation, clean exit, an empty unsupported query or a fabricated quest
flag is not a pass. Captures serve visual properties; structured observations serve
normal gameplay. Retain failures and unsupported domains honestly.

## M1 closure and review boundary

The11 deliverable rows distinguish numeric coverage from authoritative geometry
and concrete interface completeness. The transition matrix is numerically complete
but still depends on proposed regions. Save/NPC/schedule/conversion contracts exist;
that does not freeze incomplete ownership or prove runtime acceptance. Indexing
8782 intrinsic sites is mechanism traceability, not8782 completed branch audits.

The [consolidated package](M1_DECISION_PACKAGE.md) now contains the proposed
selectors, linked-context/view/seam interfaces, boundary alternative and explicit
consequences. Owner selection precedes deterministic rebinding/schema freeze.
Candidate cases derive from that selected variant; an unsupported implementation
or new material geometry consequence is a hard gate, not silent permission to
guess. Campaign validation stays inWP6; no conversion belongs to current research.

## Native intermap compatibility — revised recommendation

Use native Type11 for all83 proposed cross-map coordinate transitions, preserving
original frame0/5, activation fields and destinationXYZ. The [bounded reassessment](TELEPORT_SELECTOR_COMPATIBILITY.md) finds no demonstrated selected usecode
incompatibility and retains representative native travel/save tests. Withdraw the
previous type7-plus-restoration-metadata requirement; no teleport-specific engine
facility is proposed. Ordinary map-qualified usecode and genuinely required
continuous seams retain their separate contracts.
