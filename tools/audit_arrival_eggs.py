"""Audit coordinate arrivals against original teleport activation areas.

Read-only, partition-independent upper bound: a listed pair only becomes a
conversion risk if the receiving egg is converted to intermap on that map.
No assets, flags, positions or game records are modified.
"""
import argparse
import json
from pathlib import Path


def audit(rows):
    result = []
    for source in rows:
        marker = source["mode"] != "coordinate"
        if marker:
            result.append({"id": source["id"], "status": "MARKER_POLICY_REQUIRED",
                           "landing_candidates": [], "reason": "Keep marker lookup semantics; intermap data1 uses map instead of quality."})
            continue
        x, y = (int(v, 16) for v in source["destination"].split(","))
        z = source["destination_z"]
        candidates = []
        for target in rows:
            # Original SI teleport records use party_near/Avatar_near only.
            if target["criteria"] not in (1, 2):
                raise ValueError("Unsupported criteria: recompute area from engine contract")
            tx, ty, tz = target["source_xyz"]
            distance = target["activation_distance"]
            # set_area clips the square to the world; all curated points are in it.
            if z == tz and abs(x - tx) <= distance and abs(y - ty) <= distance:
                candidates.append(target["id"])
        result.append({"id": source["id"], "destination_xyz": [x, y, z],
                       "status": "CHECK_RECEIVING_INTERMAP_EGGS" if candidates else "NO_ORIGINAL_TELEPORT_AREA_AT_LANDING",
                       "landing_candidates": candidates})
    return {"schema_version": 1,
            "scope": "Static area overlap, before map allocation; not a runtime failure or final transition disposition.",
            "engine_contract": "type7 is skipped by post-teleport try_all_eggs; type11 is not. norecurse prevents recursive scans, not the first additional hatch.",
            "limitations": ["Map ownership not yet applied", "Probability, hatched/nocturnal/once flags and party availability can prevent activation", "Marker destinations require separate map-aware resolution", "Other egg types are outside this teleport-only audit"],
            "counts": {"records": len(result), "coordinate": sum(r["mode"] == "coordinate" for r in rows),
                       "coordinate_arrivals_with_area_overlap": sum(bool(r["landing_candidates"]) for r in result),
                       "marker": sum(r["mode"] != "coordinate" for r in rows)},
            "records": result}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    rows = json.loads((root / "inventory/transitions.json").read_text(encoding="utf-8"))["teleport_eggs"]
    args.output.write_text(json.dumps(audit(rows), indent=2) + "\n", encoding="utf-8")
