"""Index spatial intrinsic call sites without publishing original bytecode.

Original-format SI functions only; extended/unknown encodings fail closed. The
opcode sizes and SI intrinsic names are read from an Exult source checkout.
The function reader follows usecode/ucfunction.cc and tools/ucxt/src/ucfunc.cc.
No dialogue, original instruction streams or resource payloads are output.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import struct


CATEGORIES = {
    "position_capture": {"get_object_position", "get_map_num"},
    "world_query": {"find_nearby", "find_nearby_avatar", "find_nearest", "find_object", "find_direction", "direction_from", "get_distance", "get_direction", "is_not_blocked", "is_water", "is_pc_inside", "get_lift", "npc_nearby", "npc_nearby2", "get_barge", "on_barge"},
    "world_mutation": {"move_object", "create_new_object", "create_new_object2", "update_last_created", "set_last_created", "give_last_created", "remove_item", "remove_npc", "remove_from_area", "resurrect", "resurrect_npc", "set_lift", "set_barge_dir", "summon", "clone"},
    "schedule": {"set_new_schedules", "modify_schedule", "set_schedule_type", "get_schedule_type", "revert_schedule", "run_schedule", "halt_scheduled"},
    "party_identity": {"add_to_party", "remove_from_party", "get_party_list", "get_party_list2", "get_npc_object", "get_npc_number"},
    "environment": {"set_weather", "get_weather", "set_light", "set_time_palette", "set_orrery", "ambient_light", "cause_light", "get_temperature", "set_temperature", "play_music", "play_sound_effect", "play_sound_effect2", "sprite_effect", "obj_sprite_effect", "earthquake", "lightning", "si_display_map"},
    "pathing": {"path_run_usecode", "si_path_run_usecode", "set_path_failure", "can_avatar_reach_pos", "approach_avatar", "sit_down"},
    "stateful_travel": {"save_pos", "teleport_to_saved_pos", "set_camera"},
    "scheduled_scripts": {"execute_usecode_array", "delayed_execute_usecode_array"},
}


def read_functions(payload, descriptors):
    pos = 0
    seen = set()
    while pos < len(payload):
        start = pos
        if pos + 4 > len(payload):
            raise ValueError("Truncated function header")
        fid, length = struct.unpack_from("<HH", payload, pos)
        if fid >= 0xFFFE:
            raise ValueError("Extended usecode is outside this original-SI audit")
        if fid in seen:
            raise ValueError("Duplicate original function ID")
        seen.add(fid)
        end = pos + 4 + length
        if end > len(payload):
            raise ValueError("Truncated function")
        data_length = struct.unpack_from("<H", payload, pos + 4)[0]
        header = pos + 6 + data_length
        if header + 6 > end:
            raise ValueError("Invalid function data/header sizes")
        args, locals_count, extern_count = struct.unpack_from("<HHH", payload, header)
        code = header + 6 + extern_count * 2
        if code > end:
            raise ValueError("Invalid extern table size")
        instructions = []
        pos = code
        while pos < end:
            opcode = payload[pos]
            if opcode not in descriptors or descriptors[opcode][0] is None:
                raise ValueError(f"Unknown opcode {opcode:02X} in {fid:03X}:{pos-code:X}")
            name, size = descriptors[opcode]
            if pos + 1 + size > end:
                raise ValueError("Instruction crosses function boundary")
            instructions.append((pos - code, opcode, payload[pos + 1:pos + 1 + size]))
            pos += 1 + size
        yield fid, start, args, locals_count, instructions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine-source", type=Path, required=True)
    parser.add_argument("--usecode", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    table = (args.engine_source / "tools/uctools.h").read_text(encoding="utf-8")
    descriptors = {}
    pattern = r'opcode_desc\{\s*(nullptr|"[^"]*")\s*,\s*(\d+),[^\n]*?\}\s*,?\s*//\s*([0-9a-fA-F]{2})\b'
    for name, size, opcode in re.findall(pattern, table):
        descriptors[int(opcode, 16)] = (None if name == "nullptr" else name[1:-1], int(size))
    intrinsic_text = (args.engine_source / "usecode/siintrinsics.h").read_text(encoding="utf-8")
    names = {int(index, 16): name for name, index in re.findall(r'USECODE_INTRINSIC_PTR\((\w+)\),?\s*//\s*0x([0-9a-fA-F]+)', intrinsic_text)}
    payload = args.usecode.read_bytes()
    rows = []
    all_calls = Counter()
    functions = 0
    for fid, start, argc, locals_count, instructions in read_functions(payload, descriptors):
        functions += 1
        for offset, opcode, operand in instructions:
            if opcode not in (0x38, 0x39):
                continue
            intrinsic = struct.unpack_from("<H", operand)[0]
            if intrinsic not in names:
                raise ValueError("Unknown SI intrinsic ID")
            name = names[intrinsic]
            all_calls[name] += 1
            categories = [category for category, values in CATEGORIES.items() if name in values]
            if categories:
                rows.append({"id": f"{fid:03X}:{offset:03X}", "intrinsic": name,
                             "argument_count": operand[2], "categories": categories})
    result = {"schema_version": 1, "source_sha256": hashlib.sha256(payload).hexdigest(),
              "scope": "Original SI intrinsic candidates, not all spatial dependencies or a claim every indexed call needs changes. IDs are FUNCTION:INSTRUCTION_OFFSET in hex; argument/map domains still need disposition.",
              "limitations": ["No operand/dataflow interpretation in this index", "Direct coordinate comparisons and external function effects are outside intrinsic discovery", "Category names are explicit candidate sets, not an exhaustive intrinsic taxonomy"],
              "counts": {"functions": functions, "indexed_sites": len(rows), "move_object": all_calls["move_object"]},
              "all_intrinsic_call_counts": dict(sorted(all_calls.items()))}
    # One site per line keeps a large factual index reviewable in Git.
    content = json.dumps(result, indent=2)[:-2] + ',\n  "sites": [\n'
    content += ',\n'.join('    ' + json.dumps(row) for row in rows)
    content += '\n  ]\n}\n'
    args.output.write_text(content, encoding="utf-8")
    print(json.dumps(result["counts"]))


if __name__ == "__main__":
    main()
