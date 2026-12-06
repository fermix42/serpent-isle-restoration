> **December 6 simplified architecture:** [Current owner review](M1_OWNER_REVIEW.md)
> and [implementation specification](OWNER_DIRECTED_IMPLEMENTATION_SPEC.md) control.
> Map01 keeps complete original terrain; initial Map00 ocean is WP4. Earlier
> cropped masks, 64-tile envelopes, orange-contact worklists, corner terrain
> exclusions and deferred initial ocean requirements below are historical.
> Canonical ownership evidence remains applicable. No implementation authorization.

# Proposed roof/context design constraints

**Current scope after owner approval:** O1 retains native Monitor walls/roofs/objectsMap0 and removes382 projections, including all six memorial projections. Residual26352 projection candidates are counterfactual; geographic necessity and remaining owner approval must select any engine facility.


Every original root has one proposed owning map. A retained surface mountain is
not implicitly copied as a second mutable game object to make a migrated cave
look correct. Likewise, a stored cave roof does not automatically become retained
surface geography merely because it is high. Exact ownership and derived context
remain distinct in the root reconciliation and consolidated O4 review.

## Native properties that must be preserved separately

`Map_chunk::setup_dungeon_levels` derives dungeon coverage from normal and snow
mountain-top metadata. Normal translucent frame0 pieces cover their whole chunk;
other pieces use object footprints. Intersecting chunks receive dungeon levels.
SI assigns dungeon level5 regardless of stored roof lift. Snow pieces also update
quadrant flags, while light sources are recounted into dungeon/non-dungeon sets.
These values are not equivalent to solid collision, drawn artwork, clickable
objects or usecode query identity. A ceiling-only mask cannot stand in for all
those properties, and a generic copied roof cannot be assumed harmless.

For each shared/context selection, final conversion rules must identify required
properties: native dungeon/ice/light metadata; physical obstruction by movement
class and lift; visual cover/occlusion; and object-query/interaction/mutation
exposure. Keep source identity, state and owner explicit. A metadata-only derived
representation is admissible only where the remaining properties are separately
preserved or proven unnecessary. Do not label all26700 contextual roots as such
without that evidence. The existing795 query review does not prove immutability
or eliminate dynamic mutation/search domains.

## Owning-map setup is a concrete prerequisite

The [remote-load contract](../inventory/remote-chunk-roof-context-contract.json)
records a source-confirmed wrong-map receiver: IFIX is read on a target Game_map,
but setup_dungeon_levels uses the active view's Game_map for intersected writes.
The chunk already stores its owner map. Proposed minimal correction: use that
owner while preserving the native coverage/lift/ice/light algorithm. Do not switch
the Avatar or view as a lookup workaround. No implementation or runtime failure
reproduction is claimed. Remote query, view and seam target loading must verify
this prerequisite as part of their common map-loading contract.

This finding does not resolve shared roof ownership or authorize context clones.
It also does not prove remote collision/cache/fixup loading otherwise correct.
It isolates one necessary receiver correction rather than expanding the native
algorithm or changing vanilla same-map behavior.

## Remaining O4 gate

The ten retained snow roofs,18 explicit context cases and26700 contextual-root
cases still require exact property/state treatment. Do not implement independent
mutable duplicates, assume IFIX immutable or silently drop physical/query
behavior. Candidate validation must compare metadata and light sets on both maps,
actual movement/lift obstruction, visual occlusion, query identity and any affected
mutation across save/load and cache lifecycle. Current static owner counts do not
discharge this gate. A final choice belongs to the one consolidated owner package.

## Concrete proposed state rule

The [linked-context contract](../inventory/shared-context-state-contract.json)
now defines one canonical original root with map-specific representations, not
independent mutable copies. The exact rule selects26734 roots:26700 canonical
Map1 roots project original context toMap0, and34 canonicalMap0 roots supply
Map1 context. This preserves original surface context before later ocean work;
exact detached scenes take precedence and are not silently recreated onMap0.
The root report records selection/policy hashes. Canonical owner counts do not
include projections as additional original roots.

All properties are preserved, including collision, visuals, native metadata and
query/mutation identity. Shared mutations invalidate both contexts, scripts and
animation tick once, and native persistence behavior remains the reference.
Proposed sirctx.map/sirctx.dat bind canonical IDs and native record locators without
quality-byte repurposing, duplicate NPC numbers or duplicate archive roots.
The [common interface design](SPATIAL_CONTEXT_INTERFACES.md) identifies reference,
view, query, render and path integration. This is a substantive conditional engine
facility; owner scope approval and candidate validation remain mandatory.
