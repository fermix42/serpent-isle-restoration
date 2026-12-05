"""Derive compact research features from private model and original terrain.

Inputs stay local. Output contains aggregate terrain counts and component
relationships, never floor masks, extracted records or original resources.
This is analysis, not a converter or an ownership classifier.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import struct


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, required=True)
    parser.add_argument("--checklist", type=Path, required=True)
    parser.add_argument("--static", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    model = json.loads(args.model.read_text(encoding="utf-8"))
    checklist = json.loads(args.checklist.read_text(encoding="utf-8"))
    chambers = {c["id"]: c for c in model["chambers"]}
    terrain_map = (args.static / "u7map").read_bytes()
    chunks = (args.static / "u7chunks").read_bytes()
    links = defaultdict(set)
    for door in model["doors"]:
        ids = door["adjacent_chamber_candidates"]
        for cid in ids:
            links[cid].update(other for other in ids if other != cid)

    def tile(x, y):
        cx, cy = x // 16, y // 16
        superchunk = cx // 16 + (cy // 16) * 12
        local_chunk = cy % 16 * 16 + cx % 16
        index = struct.unpack_from("<H", terrain_map, (superchunk * 256 + local_chunk) * 2)[0]
        value = struct.unpack_from("<H", chunks, index * 512 + (y % 16 * 16 + x % 16) * 2)[0]
        return value & 1023, (value >> 10) & 31

    rows = []
    for residual in checklist["residual_candidates"]:
        cid = residual["id"]
        c = chambers[cid]
        shapes = Counter()
        count = 0
        for y, start, end in c["floor_spans"]:
            for x in range(start, end + 1):
                shape, frame = tile(x, y)
                shapes[shape] += 1
                count += 1
        if count != c["floor_tiles"]:
            raise ValueError("Floor span reconciliation failed: " + cid)
        rows.append({"id": cid, "bounds": c["bounds"], "floor_tiles": count,
                     "baseline_triage": residual["triage"],
                     "classifier_context": residual["original_classifier_context"],
                     "description": residual["description"],
                     "terrain_shape_counts": dict(sorted(shapes.items())),
                     "door_adjacent_component_ids": sorted(links[cid]),
                     "exterior_model_edge_count": c["exterior_model_edges"],
                     "schedule_record_count": len(c["schedule_records"]),
                     "initial_actor_count": len(c["initial_npcs"]),
                     "script_destination_count": len(c["direct_script_destinations"]),
                     "trigger_functions": residual["trigger_functions"],
                     "portal_sources": residual["portal_sources"],
                     "portal_arrivals": residual["portal_arrivals"]})
    report = {"schema_version": 1,
              "status": "DERIVED_FEATURES_NOT_OWNERSHIP_OR_MIGRATION_BOUNDARIES",
              "limitations": ["XY model adjacency does not prove traversability or equal lift", "Classifier context is an original coordinate label, not physical identity", "Terrain shape counts are evidence, not an underground classifier"],
              "input_sha256": {"model": hashlib.sha256(args.model.read_bytes()).hexdigest(),
                               "checklist": hashlib.sha256(args.checklist.read_bytes()).hexdigest(),
                               "u7map": hashlib.sha256(terrain_map).hexdigest(),
                               "u7chunks": hashlib.sha256(chunks).hexdigest()},
              "counts": {"residuals": len(rows),
                         "with_door_neighbors": sum(bool(r["door_adjacent_component_ids"]) for r in rows),
                         "with_schedules": sum(bool(r["schedule_record_count"]) for r in rows),
                         "with_script_destinations": sum(bool(r["script_destination_count"]) for r in rows)},
              "components": rows}
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report["counts"]))


if __name__ == "__main__":
    main()
