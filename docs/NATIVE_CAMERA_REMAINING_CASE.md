# Original crystal-ball view: remaining native compatibility case

**Follow-up:** `NATIVE_CAMERA_EXPERIENCE.md` records a practical live native
composition that now passes the full Monitor vision cycle, with explicit transient
map-selection semantics and remaining coverage limits. This file preserves the
earlier failure/native-viewer investigation, not a conclusion of exhaustion.

This is a demonstrated gameplay-path failure under issue12, not an engine-change
proposal or a claim that all native alternatives are exhausted. Continue other
portability implementation. No production engine modification is authorized.

## Requirement and reproduction

An original crystal ball (shape519/frame1) at851,2691 on retained Map0 invokes
original207 and9B6 scripts. With the naturally obtained opening state, its default
vision target is at2967,32 in the accepted Map1 allocation. Preserve the Avatar's
location, original camera/scene activation, timing, controls and eventual return.
Do not duplicate canonical scene objects or change the approved allocation.

The existing CLI baseline (`dcf7e4f9…` plus CLI-only observations `e74874694`)
executes the actual original ball activation. Avatar entrance placement is
synthetic setup at853,2693,lift0; no item, party or quest flag is fabricated.
`stock-camera-original-ball-e` observes original source with camera/viewMap0.
PrototypeD instead has cameraMap1 while viewMap0 and AvatarMap0. The engine renders
the wrong map. The scenario reports FAIL for that assertion, with normal cleanup.
An earlier attempt positioned the Avatar so the ball was occluded; both variants
refused interaction. That setup failure is retained and is not a mod defect.

Reproduce through `tools/test_cli/stock_camera_scene_checks.py` with the baseline
executable, conventional prototype patch and marked disposable original/candidate
gamedat fixtures. Fixtures and original assets remain local. The public receipt
contains only technical observations, not saves, extracted Usecode or images.

## Native alternatives examined

- Ordinary `set_camera` selects actor/scroll coordinates and cached activation but
  does not select that actor's map. The actual original item-use test above fails.
- Native object `center_view` and ordinary `view_tile` likewise use the active map;
  changing only coordinate origin cannot fix this cross-map target.
- Map-aware `move_object` can place the vision NPC onMap1, already implemented,
  without selecting the viewed map. That is exactly the observed mismatch.
- Native `display_area([x,y,z,map])` **does** select another map without moving the
  Avatar. The earlier broad inference that native Usecode has no such viewing
  facility was too strong. An isolated conventional Usecode prototype appends it
  at9B6's completed event2 phase. `stock-camera-native-viewer-c` observes viewMap1,
  cameraMap1, AvatarMap0 while it owns input. Escape follows its actual native
  dismissal path; afterward it restores viewMap0 with camera still onMap1. The
  post-dismissal fidelity assertion fails normally. Thus it is a useful native
  viewer, not yet a faithful replacement for this original persistent scene.
- Source inspection shows `display_area` paints a fixed320x200 region at viewing
  lift4, overlays sprite10 and waits in `Get_click`, rather than the original live
  camera/event loop. Its local immediate capture was black and does not certify
  visual equivalence. Changing artwork or treating a map-selection assertion as
  visual fidelity is not accepted. This experimental patch is not in PrototypeD.
- Moving the Avatar to emulate camera ownership, or duplicating the scene onMap0,
  conflicts with the current preservation constraints and is not silently adopted.

These observations concern one original path. Other original camera sites and
72B/7B2 query contexts still require separate review. The independently failing
inactive-IFIX metadata probe also remains relevant where a genuine scene needs
inactive loading; it is not automatically a universal gameplay blocker.

## Smallest unresolved question

Can ordinary mod resources/Usecode select a persistent, live Map1 view and activate
its original cached scene while keeping AvatarMap0, without changing original
visuals, timing or return semantics? The native modal viewer is insufficient in
the tested form. An experienced Exult mod developer may know a composition not yet
tested. U6 Remake's conventional multi-map package establishes that sophisticated
native modding is practical; it does not alone establish this specific camera
contract. Do not declare an engine correction necessary solely from this result,
and do not submit an upstream proposal without the owner's authorization.
