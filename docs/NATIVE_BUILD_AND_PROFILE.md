## Normal owner mod installation

Use the existing DWD installation and normal mod chooser. Do not replace its
engine or configuration. The installer refuses an existing target mod and writes
the descriptor only after all native resources are copied and hash-verified:

```powershell
python tools/install_native_mod.py --candidate ../../test-output/stock-native-candidate-l --mods 'D:/Games/DWDExult/mods/serpentisle'
```

The menu entry is **Serpent Isle Restoration (Playtest)**. Existing graphics,
Enhanced OPL3 Stereo, other mods and saves remain untouched. Start a fresh game;
foreign save imports are unsupported. The isolated official installations below
are compatibility development artifacts, not the owner's default playtest path.

# Conventional native compatibility generation and local installation

This produces a development candidate, not release or campaign acceptance. Keep
all generated original-game resources, fixtures, saves and imagery local.

`tools/build_native_candidate.py` accepts original read-only SI assets, the approved
private ownership selectors/fixtures and official opcode/intrinsic source headers.
It does not consume the preserved DWD candidate or require DWD production sources.
The native-only world path emits conventional actor/map/schedule data and preapplied
static fixes without generating private runtime metadata. Sparse Usecode uses only
official native intrinsics; schedules/nearby queries use ordinary four arguments.

The reproducibility reference is official `exult/exult@v1.12.1`:

- `tools/uctools.h`: SHA256 `1210f88f048ac4c507c8c560421c37bafe315330aa892d6f73f0d3c98feceb67`.
- `usecode/siintrinsics.h`: SHA256 `22a9bffea92ebba1d821ef60e94a0527d32403306acbef93fd041a67c7445c85`.

The first native-only build produced293 files byte-identical to PrototypeD. Its
new source scanner handles multiline intrinsic declarations and duplicate aliases;
those are not missing engine functions. The native camera option adds the tested
experimental composition, with remaining site/egg coverage explicitly pending.

From the Restoration repository, reusing the accepted private local inputs:

```powershell
python tools/build_native_candidate.py --static 'D:/Games/Ultima 7 - Serpent Isle/static' --private-selectors ../../test-output/si-visible-surroundings-final-20261206 --fixtures ../../test-output/si-readonly-inventory-20261204 --engine-source ../../test-output/official-1.12.1-source --official-source-ref exult/exult@v1.12.1 --native-camera-context --output ../../test-output/NEW-native-candidate
python tools/install_native_candidate.py --candidate ../../test-output/NEW-native-candidate --official-runtime ../../test-output/stock-exult-baseline/verified-runtime-a --game-path 'D:/Games/Ultima 7 - Serpent Isle' --sfx-pack 'D:/Games/DWDExult/data/sqsfxsi.flx' --output ../../test-output/NEW-native-install
```

Use fresh output names. The official runtime is independently prepared by
`prepare_stock_runtime.py` from extracted official installer files and a verified
version/provenance receipt. Installation does not execute an installer, launch a
desktop window, copy saves, or write to original game directories. It copies only
manifest-verified files and writes the conventional `sirnative01` mod/profile and
a local launcher. Normal native FMOpl music, digital SI sound effects and speech are enabled in the consolidated review configuration. The existing standard SI digital SFX pack is copied with attribution; no DWD music driver or engine audio feature is required. Listening acceptance remains a manual check.

Source/header compatibility against1.12.1 is not final runtime acceptance. The
installed official executable/data are retained for later owner manual testing.
CLI development uses the specified pre-Restoration baseline with its matching
engine data. Trying to feed that different DWD binary official1.12.1 data is
correctly refused by its CRC check; that is not a mod format failure. A separate
CLI mod-discovery smoke using matching baseline data passed native Map1 startup
and isolated mod save/gamedat paths.

## Save isolation and residual protection

This profile has a different conventional mod/profile name from preserved `sirdev`; existing
owner/candidate saves are neither copied nor discovered in its isolated root.
Native saves/gamedat belong under the root's save tree, outside the mod patch.
The CLI smoke redirects them into its fresh disposable run as usual.

Ordinary Exult identity checking does not reproduce non-overridable partition/ABI
validation before archive extraction. Original SI and this candidate share the
base-game `SILVER SEED` identity: a manually copied original SI save demonstrably
loads without a warning and replaces the restored world. A different identity
reaches the user-overridable "Open anyway" prompt. Do not claim the protection
guarantees are equivalent or silently migrate saves. The owner accepts this conventional isolation limitation. A fresh game is required and foreign save imports are unsupported. No new private metadata guard or production engine changes
are introduced to disguise it.

## Latest isolated candidate

Consolidated Candidate L includes the native live-camera profile,17 qualified mirror targets
and Hawk activation-boundary handoff. It has293 resources; onlyUsecode differs
from G, specifically original functions3A6 and428. The latest installed review copy is
`test-output/stock-official-candidate-n` in the local DWD workspace: installation N contains all293 unchanged tested K/I resources, accepted native save-policy warnings and normal native audio enabled.
Native camera composition is enabled by default. The explicit
`--native-camera-context` flag remains valid; `--no-native-camera-context` is only
for incomplete diagnostic profiles. It preserves
all earlier candidates and copies no owner saves. Official gameplay remains
unlaunched pending owner acceptance; CLI checks use the verified existing host.
The reproducible commands above remain valid with fresh output names.

Official1.12.1 source API contracts and known differences from the CLI baseline
are recorded in `validation/stock-official-1.12.1-api-contracts.json`. No claim of
full source identity or final runtime equivalence follows from those bounded
checks. The isolated candidate remains a compatibility test build.

Official1.12.1 mod-path resolution is also verified: `__MOD_PATH__` in `patch`
uses the installed mod directory, while the same macro in writable save/gamedat
settings uses the separate native save namespace. The owner launcher sets CWD
to this isolated root. The conventional CLI negative-save test confirms its
redirected paths remain inside a fresh run and outside installed mod resources.
See [the requirement audit and handoff](NATIVE_PORTABILITY_HANDOFF.md), including
the accepted copied-save limitation and mandatory fresh-game requirement.
