"""Conservative intraprocedural provenance for SI movement destinations.

This is read-only research, not a decompiler or a map converter. It joins both
branches, preserves array-mutation history and treats external returns as opaque.
The output identifies correction domains; it does not prove path feasibility or
the semantic destination of an opaque helper. Original bytes/dialogue stay local.
"""
import argparse
from collections import Counter, deque
import hashlib
import json
from pathlib import Path
import re
import struct

from audit_spatial_intrinsics import read_functions


def word(data):
    return struct.unpack_from('<H', data)[0]


def atom(name):
    return frozenset({name})


ZERO = atom('CONSTANT')
UNKNOWN = atom('UNKNOWN')


def combine(values, extra=()):
    return frozenset(extra).union(*values)


def inspect_function(fid, fn, program, descriptors, names, intrinsic_observations=None, track_constants=False, external_observations=None):
    ops = fn['ops']
    by_offset = {op[0]: n for n, op in enumerate(ops)}
    argc = fn['args'] - (1 if fid < 0x800 else 0)
    initial = ((), tuple(atom(f'ARGUMENT:{n}') if n < argc else ZERO
                         for n in range(fn['args'] + fn['locals'])))
    incoming = {0: initial}
    queue = deque([0])
    movements = {}
    captures = {}
    diagnostics = set()

    def merge(old, new):
        if old is None:
            return new
        a, la = old
        b, lb = new
        if len(a) != len(b):
            diagnostics.add('STACK_HEIGHT_JOIN_CONFLICT')
        height = max(len(a), len(b))
        if height > 64:
            raise ValueError('Unbounded/unsupported stack in ' + f'{fid:03X}')
        joined = tuple((a[n] if n < len(a) else UNKNOWN) |
                       (b[n] if n < len(b) else UNKNOWN) for n in range(height))
        return joined, tuple(x | y for x, y in zip(la, lb))

    visits = 0
    while queue:
        index = queue.popleft()
        visits += 1
        if visits > 500000:
            raise ValueError('Provenance iteration bound exceeded')
        offset, opcode, data = ops[index]
        mnemonic, size, kind, pops, pushes = descriptors[opcode]
        stack, local_values = incoming[index]
        stack = list(stack)
        local_values = list(local_values)

        def pop():
            if stack:
                return stack.pop()
            diagnostics.add('STACK_UNDERFLOW_APPROXIMATION')
            return UNKNOWN

        if opcode == 0x21:  # push local
            stack.append(local_values[word(data)])
        elif opcode == 0x12:  # pop local; replaces earlier scalar value
            local_values[word(data)] = pop()
        elif opcode == 0x26:  # indexed local array read
            subscript = pop()
            stack.append(local_values[word(data)] | subscript | atom('ARRAY_ELEMENT'))
        elif opcode == 0x46:  # array mutation; retain a conservative history
            subscript, value = pop(), pop()
            loc = word(data)
            local_values[loc] |= subscript | value | atom('ARRAY_MUTATION')
        elif opcode == 0x1E:  # array constructor, operands flatten arrays
            stack.append(combine([pop() for _ in range(word(data))], ['ARRAY']))
        elif opcode in (0x38, 0x39):
            intrinsic = names[word(data)]
            args = [pop() for _ in range(data[2])]
            sid = f'{fid:03X}:{offset:03X}'
            if intrinsic_observations is not None:
                prior = intrinsic_observations.get(sid)
                observed = [set(a) for a in args]
                intrinsic_observations[sid] = {'intrinsic': intrinsic, 'arguments': [sorted(set(a) | set(b)) for a,b in zip(prior['arguments'], observed)] if prior else [sorted(a) for a in observed]}
            if intrinsic == 'move_object':
                dest = args[1] if len(args) > 1 else UNKNOWN
                movements[sid] = movements.get(sid, frozenset()) | dest
            if opcode == 0x38:
                if intrinsic == 'get_object_position':
                    captures[sid] = captures.get(sid, frozenset()) | (args[0] if args else UNKNOWN)
                    value = atom('POSITION_CAPTURE:' + sid)
                elif intrinsic in {'find_nearby', 'find_nearest', 'find_object', 'get_npc_object', 'get_party_list', 'get_party_list2', 'get_container'}:
                    value = atom('OBJECT_QUERY:' + sid + ':' + intrinsic)
                else:
                    value = atom('INTRINSIC_RETURN:' + sid + ':' + intrinsic)
                stack.append(value)
        elif opcode in (0x24, 0x47):
            callee = fn['externs'][word(data)] if opcode == 0x24 else word(data)
            if opcode == 0x47:
                pop()  # explicit itemref for calle
            target = program.get(callee)
            if target is None:
                diagnostics.add('UNKNOWN_CALLEE_STACK_EFFECT')
                stack.append(UNKNOWN)
            else:
                count = max(0, target['args'] - (1 if callee < 0x800 else 0))
                arguments = list(reversed([pop() for _ in range(count)]))
                if external_observations is not None:
                    sid = f'{fid:03X}:{offset:03X}'
                    prior = external_observations.get(sid)
                    external_observations[sid] = {'callee': f'{callee:03X}',
                        'arguments_local_order': [sorted(set(a) | set(b)) for a,b in zip(prior['arguments_local_order'], arguments)]
                            if prior else [sorted(a) for a in arguments]}
                if target['returns']:
                    stack.append(atom(f'OPAQUE_HELPER_RETURN:{callee:03X}@{fid:03X}:{offset:03X}'))
        elif opcode == 0x02:  # loop counter, size, item and source array locals
            counter, length, item, source = struct.unpack_from('<HHHH', data)
            local_values[counter] = ZERO
            local_values[length] = ZERO
            local_values[item] = local_values[source] | atom('LOOP_ELEMENT')
        elif opcode in (0x1F, 0x44, 0x13, 0x14):
            value = struct.unpack_from('<h', data)[0] if opcode == 0x1F else data[0] if opcode == 0x44 else int(opcode == 0x13)
            stack.append(atom('LITERAL:' + str(value)) if track_constants else ZERO)
        elif opcode == 0x3E:
            stack.append(atom('ITEM_REFERENCE'))
        elif opcode == 0x48:
            stack.append(atom('EVENT_ID'))
        elif opcode == 0x42:
            stack.append(atom('GLOBAL_FLAG'))
        elif opcode in (0x1D,):
            stack.append(atom('STRING_VALUE'))
        else:
            consumed = [pop() for _ in range(pops)]
            for _ in range(pushes):
                stack.append(combine(consumed, ['DERIVED_VALUE']) if consumed else UNKNOWN)
        if opcode in (0x25, 0x2C, 0x2D, 0x32, 0x3F):
            continue
        successors = [index + 1] if index + 1 < len(ops) else []
        if kind in {'op_relative_jump', 'op_unconditional_jump', 'op_argnum_reljump',
                    'op_immed_and_relative_jump', 'op_sloop'}:
            target_offset = offset + 1 + size + struct.unpack_from('<h', data, len(data)-2)[0]
            if target_offset in by_offset:
                if kind == 'op_unconditional_jump':
                    successors = [by_offset[target_offset]]
                else:
                    successors.append(by_offset[target_offset])
            elif target_offset == ops[-1][0] + 1 + len(ops[-1][2]):
                if kind == 'op_unconditional_jump':
                    successors = []
            else:
                diagnostics.add('UNRESOLVED_CONTROL_FLOW_TARGET')
        state = tuple(stack), tuple(local_values)
        for successor in successors:
            joined = merge(incoming.get(successor), state)
            if incoming.get(successor) != joined:
                incoming[successor] = joined
                queue.append(successor)
    return movements, captures, sorted(diagnostics)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine-source', type=Path, required=True)
    parser.add_argument('--usecode', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    text = (args.engine_source/'tools/uctools.h').read_text(encoding='utf-8')
    pattern = r'opcode_desc\{\s*(nullptr|"[^"]*")\s*,\s*(\d+),\s*(\w+),\s*(\d+),\s*(\d+)\s*\}\s*,?\s*//\s*([0-9a-fA-F]{2})\b'
    descriptors = {int(code, 16): (None if name == 'nullptr' else name[1:-1], int(size), kind, int(pop), int(push))
                   for name, size, kind, pop, push, code in re.findall(pattern, text)}
    names = {int(i, 16): n for n, i in re.findall(r'USECODE_INTRINSIC_PTR\((\w+)\),?\s*//\s*0x([0-9a-fA-F]+)', (args.engine_source/'usecode/siintrinsics.h').read_text(encoding='utf-8'))}
    payload = args.usecode.read_bytes()
    program = {}
    simple = {code: desc[:2] for code, desc in descriptors.items()}
    for fid, start, argc, locals_count, ops in read_functions(payload, simple):
        data_length = word(payload[start+4:])
        header = start + 6 + data_length
        count = word(payload[header+4:])
        externs = list(struct.unpack_from('<'+'H'*count, payload, header+6))
        program[fid] = {'args': argc, 'locals': locals_count, 'ops': ops, 'externs': externs,
                        'returns': any(op in (0x2D, 0x32) for _, op, _ in ops)}
    root = Path(__file__).resolve().parents[1]
    sites = json.loads((root/'inventory/movement-sites.json').read_text())['sites']
    computed = [s for s in sites if s['direct_literal_destination'] is None]
    functions = {int(s['function'], 16) for s in computed}
    analyses = {}
    for f in sorted(functions):
        try:
            analyses[f] = inspect_function(f, program[f], program, descriptors, names)
        except ValueError as exc:
            analyses[f] = {}, {}, ['UNSUPPORTED_ANALYSIS: ' + str(exc)]
    rows = []
    for site in computed:
        fid = int(site['function'], 16)
        moves, captures, diagnostics = analyses[fid]
        origins = moves.get(site['id'], UNKNOWN)
        rows.append({'id': site['id'], 'destination_origin_atoms': sorted(origins),
                     'position_capture_sites': sorted(a.split(':', 1)[1] for a in origins if a.startswith('POSITION_CAPTURE:')),
                     'analysis_diagnostics': diagnostics,
                     'status': 'CONSERVATIVE_DISCOVERY; NOT_A_COMPLETED_SEMANTIC_DISPOSITION'})
    report = {'schema_version': 1, 'source_sha256': hashlib.sha256(payload).hexdigest(),
              'method': 'Intraprocedural control-flow join of stack/local provenance; opaque helper returns and array mutation are not semantically resolved.',
              'limitations': ['Both conditional branches included without feasibility proof', 'Array element mutation retains overwritten provenance conservatively', 'External return values opaque', 'Any stack/control-flow diagnostic requires manual inspection before relying on that function'],
              'counts': {'computed_sites': len(rows), 'functions': len(functions),
                         'sites_with_position_capture': sum(bool(r['position_capture_sites']) for r in rows),
                         'sites_with_diagnostics': sum(bool(r['analysis_diagnostics']) for r in rows)},
              'sites': rows}
    args.output.write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(report['counts']))


if __name__ == '__main__':
    main()
