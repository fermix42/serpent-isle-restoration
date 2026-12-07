# Practical original crystal-ball comparison and native composition

Owner clarification authorizes Usecode restructuring to preserve player-visible
behavior, rather than requiring the original internal camera implementation.
Investigation remains active; no recommendation for external assistance or engine
change is made. This supersedes the earlier single-case failure as current status,
while retaining that receipt as the demonstrated problem in the earlier prototype.

## Original experience versus modal viewer

The same original Monitor crystal ball was activated through native input in fresh
disposable original/candidate runs. Entrance placement was synthetic setup only;
the object, original scripts, flags, actors and scene resources were not fabricated.
Over25 seconds the original live starfield produced13 distinct local captures and
roughly70 sampled scroll positions, with advancing clock and native scripts.
The appended native `display_area` prototype held one black capture, one scroll
position and a paused clock. Escape dismissed its modal input and restored the
wrong active map. This practical comparison supplements source inspection; it
does not reject every possible use of the native viewer from internal differences.
Local copyrighted captures remain private.

## New native alternative: uninterrupted context selection

`tools/usecode_native_camera.py` composes existing native operations and retains
the original live camera, cached activation, actors, patrol route and return script.
It does not use a recorded movie, new scene copy, replacement artwork, invented
duration or host-side actor/quest command.

For a foreign target, one uninterrupted Usecode helper records Avatar XYZ/map,
briefly selects the desired map through native `move_object` at the **same XYZ**,
then removes/replaces Avatar through native `set_last_created`/`update_last_created`
on the original owning map. The low-level placement does not change the selected
view map. Avatar is restored before normal camera/event progression. The original
`set_camera` then runs against the intended view map. A function-owned static
tracks the foreign context so the original return selects Avatar's map again.

This explicitly includes a **transient internal Avatar map selection**. It is not
a claim Avatar never changes map between individual VM instructions. XYZ does not
change, there is no yield between the selection and restoration, and every sampled
visible-scene state keeps Avatar onMap0. No original actor/party/quest flags are
forced. The tested original scene has no net original global-flag changes in either
version; Avatar flags and companion membership/maps survive the cycle.

The native move API can test eggs and clear an action. Consequently this technique
is still experimental: other camera sites, egg overlaps, action-sensitive boundaries
and interrupted saves require their own coverage. One successful original scene
does not establish global transparency. Do not silently adopt it as a blanket
relocation workaround or claim full campaign fidelity.

## Measured live result

`stock-camera-experience-bridge-d` passes ten focused checks. The source and candidate
follow the same99 sampled remote scroll positions in the same order; the distinct
Avatar return coordinates are excluded because the native approach walk chose
adjacent positions in the different fixtures. Each produced19 distinct captures.
The complete source scene returned automatically in37.9 seconds; the candidate
returned in38.7 seconds. No replacement timer is used: original patrol/scripts
determine duration. A normal movement key during the view did not relocate Avatar.
Native return restores view/control, Avatar flags and companion membership/maps.
Original global quest-flag changes match (none across this particular cycle).
Candidate repeat use after native save/load also returned normally in41.3 seconds.
The separate Escape-menu comparison passes twelve checks: both open the same
native modal `Gamemenu_gump`, pause the clock, resume the live view, and then return
naturally with the original quest-flag effects. The menu-interrupted durations were
39.7 and40.5 seconds respectively, including the deliberate one-second menu hold.

The helper wraps all15 original camera sites in the experimental profile, but only
the actual Monitor crystal-ball path has this full-cycle equivalence evidence so
far. Generation from official1.12.1 headers produces the same function bodies as
the tested private prototype. Enable explicitly with `--native-camera-context`;
the accepted DWD candidate and its ordinary generated Usecode remain unchanged.

An additional original Edrin/Ale eligibility probe did not enter the camera in
either source or candidate opening-state fixture. Neither offered dialogue
choices; no quest flags were forced to bypass original story conditions. This
remains NOT TESTED, with the raw zero-assertion harness result retained as FAIL,
not a compatibility failure or evidence for an engine extension. See
`validation/stock-native-edrin-eligibility.json`.

## Development status

### Original mirror follow-up and correction

The first actual shape934 mirror runs passed timing/control/return checks but
revealed a separate destination ownership defect: original3A6 creates its temporary
camera actor without a map argument. A relocated mirror inherited Map01 even for
an authentic overworld destination. Camera/view agreement alone did not catch
this. Those earlier results remain retained with the geographic failure explicit.

The native camera profile now qualifies all17 literal mirror creation sites with
four-element native coordinates. Each original destination is Map00 under the
already approved allocation; generation validates its exact original push/array
prefix and allocation. Original random draws, branches, actor shapes/flags, fade
and delayed callbacks remain intact. No geographic decision has been reopened.

`native-original-mirror-c` tests an actual original mirror at2364,168,1 on Map01.
The source and candidate return naturally in10.26/10.27 seconds. Candidate remote
view/actor are on the required Map00 while visible Avatar remains on Map01.
Another naturally selected random target and repeat after native save/load also
return correctly. Quest-flag changes match (none); companion membership/maps and
Avatar control flags survive. Random destinations differ between runs as in the
original; this is not a claim that RNG sequences are synchronized. The original
Monitor evidence remains valid: its helper function body is unchanged.

See `validation/stock-native-mirror-and-schedule-boundaries.json`. Candidate I
changes only functions3A6 and428 relative to G; all292 other resources and A103
are byte-identical. The preserved DWD candidate is unchanged.

`native-camera-context-boundaries-a` adds26 passing synthetic assertions: forward
and reverse map direction, target/origin elevation6, equalXYZ on different maps,
non-actor camera target, preserved original flags and ordinary saves on both maps.
These authored controls are mechanism tests, not fabricated original quest progress.
They do not establish every cached egg or action-sensitive story boundary.

`audit_native_camera_origins.py` reproduces the original-data bound: all eight
placed shape519/934 balls and mirrors have infinite native weight (encoded zero)
and no opposite-owner eggs within36 tiles (cached32 plus four approach tiles).
The sanitized receipt is `stock-native-camera-origin-audit.json`. This covers
initial immovable origins, not every future computed camera context.

`native-scene-query-context-c` passes six assertions using original7B2, ordinary
four-argument queries and native scheduled event3 on each selected map. Creation
and the original nearby duplicate guard both work. Earlier fixture attempts are
retained as failures: an out-of-cache source and an obstructed control approach.
This removes any inference that the synthetic remote-handler test alone proves
an extra engine query argument is necessary. Full72B callback fidelity remains
open; no original quest flags were forced to reach guarded branches.

Continue representative camera/query contexts and interruption/egg tests through
the existing CLI baseline. No desktop control or production engine change is used.
Native candidates can be generated and installed separately with the conventional
`sirnative01` identity; final official-executable manual acceptance remains pending.

## Controlled sequence qualification

Owner-authorized disposable flag/item prerequisites now exercise Edrin/Ale and Sunrise Isle/Balance/Eye of Order functions. Edrin requires a disclosed fixture-only health0 to1 adjustment; the original zero-health fixture also stalls. Both variants then complete the Edrin/Ale camera cycle. Balance complete/missing-Eye/incomplete-offering branches compare actual native events and save persistence. See [controlled mechanism scope](NATIVE_CONTROLLED_MECHANISMS.md). These results supersede earlier mechanism eligibility holds, not the natural-progression, unexercised-site or official-executable gates.
