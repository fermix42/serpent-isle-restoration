"""Evaluate bounded original993 reference probes without emitting its instructions."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import struct

from audit_spatial_intrinsics import read_functions


def evaluate(ops, names, x, y):
    # The first18 bytes copy argument array indices1/2 to locals1/2.
    expected = [('pushi', 1), ('aidx', 0), ('pop', 1),
                ('pushi', 2), ('aidx', 0), ('pop', 2)]
    actual = [(names[op][0], int.from_bytes(arg, 'little'))
              for _, op, arg in ops[:6]]
    if actual != expected or ops[6][0] != 18:
        raise ValueError('Unreviewed classifier argument prologue')
    code = {off: (names[op][0], arg) for off, op, arg in ops[6:]}
    pc, stack = 18, []
    for _ in range(2000):
        name, arg = code[pc]
        next_pc = pc + 1 + len(arg)
        word = int.from_bytes(arg, 'little', signed=True)
        if name == 'pushi':
            stack.append(word)
        elif name == 'push':
            stack.append({1: x, 2: y}[word])
        elif name in ('cmpgt', 'cmplt', 'and', 'or'):
            right, left = stack.pop(), stack.pop()
            result = {'cmpgt': lambda: left > right,
                      'cmplt': lambda: left < right,
                      'and': lambda: bool(left) and bool(right),
                      'or': lambda: bool(left) or bool(right)}[name]()
            stack.append(int(result))
        elif name == 'jne':
            if not stack.pop():
                next_pc += word
        elif name == 'jmp':
            next_pc += word
        elif name == 'retv':
            result = stack.pop()
            if stack:
                raise ValueError('Unbalanced reference stack')
            return result
        else:
            raise ValueError('Unsupported reference opcode: ' + name)
        pc = next_pc
    raise ValueError('Reference step bound exceeded')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine-source', type=Path, required=True)
    parser.add_argument('--usecode', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    table = (args.engine_source / 'tools/uctools.h').read_text(encoding='utf-8')
    pattern = r'opcode_desc\{\s*(nullptr|"[^"]*")\s*,\s*(\d+),[^\n]*?\}\s*,?\s*//\s*([0-9a-fA-F]{2})\b'
    names = {int(c, 16): (None if n == 'nullptr' else n[1:-1], int(size))
             for n, size, c in re.findall(pattern, table)}
    raw = args.usecode.read_bytes()
    functions = {fid: ops for fid, _, _, _, ops in read_functions(raw, names)
                 if fid == 0x993}
    probes = [
        ('northern_logic_rectangle', 0x570, 0x1F0, 0x15),
        ('northern_tolerance_rectangle', 0x600, 0x200, 0x16),
        ('castle_inside', 0x6AF, 0x53D, 0),
        ('castle_excluded_left_edge', 0x6AE, 0x53D, -1),
        ('castle_excluded_top_edge', 0x6AF, 0x53C, -1),
        ('programmers_island_original', 0x180, 0x780, 0x1E),
        ('maze_rectangle_shadowed_by_silver_seed', 0x950, 0xA50, 0x20),
        ('northern_fallback', 0xB00, 0x200, 8),
        ('southern_fallback', 0x800, 0x900, -1),
    ]
    results = []
    for label, x, y, expected in probes:
        result = evaluate(functions[0x993], names, x, y)
        results.append({'id': label, 'xy': [x, y], 'expected_return': expected,
                        'actual_return': result, 'pass': result == expected})
    report = {
        'schema_version': 1,
        'scope': 'Nine original993 reference probes; static evaluation, not native execution or full classifier certification',
        'source_sha256': hashlib.sha256(raw).hexdigest(),
        'native_semantics': 'ucinternal.cc: strict cmplt/cmpgt; jne branches on false; signed16 immediate and jump',
        'compatibility_rule': 'Preserve original ordered predicates, strict edges, return codes and fallbacks for each owning allocation. SI Fixes source is not an interchangeable reference.',
        'pass': all(row['pass'] for row in results),
        'probes': results,
    }
    args.output.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'pass': report['pass'], 'probes': len(results)}))
    return 0 if report['pass'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
