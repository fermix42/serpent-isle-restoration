# Reproducible investigation procedures

## Existing evidence

Configure ignored local/evidence-location.json with the existing private evidence
directory. Compare each file with research/evidence-manifest.json before relying
on it. The baseline reports accepted checks; do not replay all suites without need.

## Native entrance probes

Use the ordinary DWD build documented in its AGENTS.md and docs/test_cli.md.
Set EXULT_TEST_EXE, EXULT_TEST_RUNTIME_DIR, EXULT_TEST_DATA_PATH,
EXULT_TEST_SI_PATH and EXULT_TEST_OUTPUT for the local owner installation.
All runtime outputs must be outside original resources and normal saves/configs.

```sh
python tools/probe_transitions.py --engine-source /path/to/dwd-exult --checkpoint /private/disposable-run/saves/exult07si.sav --cases validation/cases/forest-additional.json --run unique-fresh-name
```

The checkpoint must originate from a marked disposable CLI run. The tool copies
it through the established driver, loads it, teleports for setup and performs real
walking. It verifies actual arrival; it does not alter quests, give inventory or
patch the save. It writes detailed observations only to the disposable run.

On an unresolved check, retain the exact refusal, input owner, unknown-region
status and actual position. Static script analysis is sufficient for many quest
dependencies; run full gameplay only when it answers a concrete remaining question.

## Progress discipline

Update affected inventory/docs; run applicable checks; commit a meaningful scope
referencing its issue; push only the authorized development branch; update work
package and master if readiness changes. Preserve exact commit/evidence links.
Publish routine engineering progress and DWD cross-references under the standing policy. Keep restricted evidence local; release and owner-acceptance gates remain separate.
