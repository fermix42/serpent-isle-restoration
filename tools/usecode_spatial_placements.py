"""Qualify native creation/placement arrays without changing XYZ or dispatch.

Authored points use the existing approved allocation lookup. Live positions use
their captured outermost owner, not the currently viewed map. Provenance is
conservative; ambiguous origins are reported, never guessed. Scalar and native
one-element removal arguments are preserved by a runtime size guard.
"""
from collections import Counter
import re
import struct

from audit_computed_origins import inspect_function
from native_usecode import Assembler, array_set, intrinsic, local, pop, push


def provenance(original, ops, engine):
    pattern = (r'opcode_desc\{\s*(nullptr|"[^"]*")\s*,\s*(\d+),\s*(\w+),'
               r'\s*(\d+),\s*(\d+)\s*\}\s*,?\s*//\s*([0-9a-fA-F]{2})\b')
    desc = {int(c, 16): (None if n == 'nullptr' else n[1:-1], int(s), k, int(x), int(y))
            for n, s, k, x, y, c in re.findall(pattern, (engine/'tools/uctools.h').read_text())}
    from native_usecode import intrinsic_table
    names = intrinsic_table(engine)
    program = {fid: {'args': f.args, 'locals': f.locals, 'ops': [(o, p, d) for o, (p, d) in ops[fid].items()],
                     'externs': list(struct.unpack('<'+'H'*(len(f.externs)//2), f.externs)),
                     'returns': any(p in (0x2d, 0x32) for p, d in ops[fid].values())}
               for fid, f in original.items()}
    observations, diagnostics = {}, {}
    for fid, fn in program.items():
        if not any(p in (0x38, 0x39) and names[int.from_bytes(d[:2], 'little')]
                   in ('create_new_object2', 'update_last_created') for _, p, d in fn['ops']):
            continue
        found = {}
        try:
            _, _, issues = inspect_function(fid, fn, program, desc, names, found, True)
        except ValueError as exc:
            found = {}
            issues = ['UNSUPPORTED_ANALYSIS: '+str(exc)]
        observations.update(found)
        if issues:
            diagnostics[f'{fid:03X}'] = issues
    return observations, diagnostics


# Narrow source reviews where the conservative whole-function analysis joins
# unrelated conversation/event branches. These are original instruction IDs,
# not copied original bytecode. Each coordinate local is assigned by the listed
# capture(s); branch alternatives write the same coordinate local exclusively.
REVIEWED_CAPTURES = {
    '151:3CD': ['151:392'], '175:080': ['175:00F'], '175:09A': ['175:00F'],
    '355:02F': ['355:009'], '410:377': ['410:343'],
    '410:2EB': ['410:076', '410:0D7', '410:141', '410:19B'],
    '41B:0CF': ['41B:0A8'], '41B:4D3': ['41B:4A6'], '41C:80C': ['41C:7CA'],
    '41F:602': ['41F:5BE'], '41F:825': ['41F:81B'],
    '422:145': ['422:11A'], '422:2C4': ['422:11A'], '422:31D': ['422:11A'],
    '43F:BB9': ['43F:B6E'], '445:100': ['445:0D9'], '445:127': ['445:0D9'],
    '44B:470': ['44B:46C'], '44C:59F': ['44C:595'], '496:C81': ['496:C36'],
    '4B2:070': ['4B2:045'], '4B3:106': ['4B3:0DB'], '4B4:179': ['4B4:14E'],
    '688:16F': ['688:079', '688:0E0'],
    # Quality8 alone reaches creation; the quality3 authored-location branch
    # cannot reach these calls in the same invocation (quality local unchanged).
    '6D9:22F': ['6D9:01F'], '6D9:272': ['6D9:01F'],
    '721:2F3': ['721:1B1', '721:22B', '721:2E3'],
    '7E9:107': ['7E9:08E', '7E9:0CC'],
    '7EA:156': ['7EA:077'], '910:11A': ['910:056'],
    '6E9:0D9': ['6E9:05C'], '6E9:10D': ['6E9:05C'], '6E9:1D9': ['6E9:139'],
}
REVIEWED_AUTHORED = {'1C3:160D', '1C3:1651', '428:346', '428:38A',
                     '450:238', '450:282', '464:408', '464:66E', '780:1D7'}


def apply(observations, original, ops, ids, patches, capture_maps, entry_prefixes, slot):
    # 9AB distinguishes XYZ arrays from object/target arguments by exact size3.
    # Forwarded native XYZ/map arrays must take that same coordinate branch;
    # keep size5 click targets and scalar object references on the original arm.
    if ops[0x9ab][0x62] != (0x22, b'') or ops[0x9ab][0x5f] != (0x1f, b'\x03\0'):
        raise ValueError('Native constructor coordinate discriminator changed')
    ignored, size = slot(0x9ab), slot(0x9ab)
    patches[0x9ab][0x62] = (pop(ignored)+pop(size)+local(size)+push(3)+b'\x22'
                            +local(size)+push(4)+b'\x22\x0f')
    # Position arguments forwarded by unchanged ordinary constructors. Attach
    # the native fourth element at the original caller, without a new ABI.
    forwarded = {
        '2C0:0C9': '2C0:09E', '2C0:0F3': '2C0:09E',
        '2C0:15C': '2C0:11E', '2C0:199': '2C0:11E',
        '2E4:19A': None, '334:B01': None,
        '6B7:0E5': '6B7:009', '6B8:19A': '6B8:009',
        '6BC:126': '6BC:0D4', '6D9:470': '6D9:37F',
        '739:121': '739:0FF', '739:1CB': '739:1A9',
        '7AC:09A': '7AC:001', '7AC:174': '7AC:118',
        '7AD:04C': '7AD:001', '87A:078': '87A:05B', '8AF:189': '8AF:04C',
    }
    forwarding = []
    for sid, capture in forwarded.items():
        fid, off = (int(v, 16) for v in sid.split(':'))
        op, data = ops[fid][off]
        callee = int.from_bytes(original[fid].externs[int.from_bytes(data, 'little')*2:][:2], 'little')
        if op != 0x24 or callee not in (0x9ab, 0x8ee, 0x93e, 0x93f, 0x8b1) or off in patches[fid]:
            raise ValueError('Reviewed constructor caller changed: '+sid)
        count = original[callee].args
        args = [slot(fid) for _ in range(count)]
        arr = args[-1]  # original local argument0 is evaluated first
        if capture:
            cf, co = (int(v, 16) for v in capture.split(':'))
            m = slot(fid)
            if cf != fid:
                raise ValueError('Constructor capture escapes its function')
            capture_maps[(cf, co)].add(m)
            expression = local(m)
        else:
            expression = local(arr)+b'\xa4'+(0xa101).to_bytes(4, 'little')
        b = Assembler()
        b.emit(b''.join(pop(s) for s in args))
        b.emit(local(arr)+intrinsic(ids['get_array_size'], 1)+push(2)+b'\x18')
        b.jump(0x05, 'native'); b.emit(array_set(arr, 4, expression)); b.label('native')
        b.emit(b''.join(local(s) for s in reversed(args))+bytes([op])+data)
        patches[fid][off] = b.finish()
        forwarding.append({'site': sid, 'callee': f'{callee:03X}', 'capture': capture,
                           'native_signature_unchanged': True})
    rows = []
    for fid, instructions in ops.items():
        for off, (op, data) in instructions.items():
            if op not in (0x38, 0x39):
                continue
            number = int.from_bytes(data[:2], 'little')
            if number not in (ids['create_new_object2'], ids['update_last_created']):
                continue
            name = 'create_new_object2' if number == ids['create_new_object2'] else 'update_last_created'
            sid = f'{fid:03X}:{off:03X}'
            row = {'site': sid, 'intrinsic': name}
            rows.append(row)
            if off in patches[fid] or (fid == 0x3a6 and name == 'create_new_object2'):
                row['disposition'] = 'EXISTING_EXPLICIT_MAP_BINDING'
                continue
            args = observations.get(sid, {}).get('arguments', [])
            index = int(name == 'create_new_object2')
            atoms = args[index] if len(args) > index else []
            captures = [a.split(':', 1)[1] for a in atoms if a.startswith('POSITION_CAPTURE:')]
            authored = ('ARRAY' in atoms and len(atoms) > 2 and all(
                a in ('ARRAY', 'ARRAY_ELEMENT', 'ARRAY_MUTATION', 'DERIVED_VALUE', 'LOOP_ELEMENT', 'CONSTANT')
                or a.startswith('LITERAL:') or a.endswith((':die_roll', ':get_random')) for a in atoms))
            if sid in REVIEWED_CAPTURES:
                captures = REVIEWED_CAPTURES[sid]
            authored = authored or sid in REVIEWED_AUTHORED
            if len(captures) > 1 and sid not in REVIEWED_CAPTURES:
                row['disposition'] = 'BRANCH_REVIEW_REQUIRED'
                row['capture_sites'] = captures
                continue
            if captures:
                m = slot(fid)
                for capture in captures:
                    cf, co = (int(v, 16) for v in capture.split(':'))
                    if cf != fid:
                        raise ValueError('Position provenance escaped its function')
                    capture_maps[(cf, co)].add(m)
                if sid == '7E9:107':
                    # The third branch is a native click position on the viewed
                    # map; initialize that fallback before either actor branch.
                    prefix = push(-356)+intrinsic(ids['get_map_num'], 1)+pop(m)
                    entry_prefixes[fid] = entry_prefixes.get(fid, b'')+prefix
                expression = local(m)
                row.update(disposition='CAPTURED_OWNER_MAP', capture_sites=captures,
                           branch_review=sid in REVIEWED_CAPTURES)
            elif authored:
                expression = None
                row['disposition'] = 'APPROVED_AUTHORED_ALLOCATION'
            else:
                if fid == 0x8b3:
                    row['disposition'] = 'PRESERVED_UNREACHABLE_AFTER_ORIGINAL_ABORT'
                elif sid == '437:6D0' or atoms and ('LITERAL:-358' in atoms or atoms == ['ARRAY', 'LITERAL:0']):
                    row['disposition'] = 'PRESERVED_NATIVE_SCALAR_OR_ONE_ELEMENT_SENTINEL'
                elif any(':click_on_item' in a for a in atoms):
                    row['disposition'] = 'PRESERVED_NATIVE_CLICK_VIEW_CONTEXT'
                elif sid in ('8B1:069', '8EE:0AF', '93E:079', '93F:0D9', '9AB:069'):
                    row['disposition'] = 'NATIVE_MAP_FORWARDED_BY_REVIEWED_CALLERS_SCALARS_PRESERVED'
                else:
                    row['disposition'] = 'CONTEXT_OR_SENTINEL_REVIEW_REQUIRED'
                continue
            arguments = [slot(fid) for _ in range(data[2])]
            arr = arguments[index]
            block = Assembler()
            block.emit(b''.join(pop(s) for s in arguments))
            block.emit(local(arr)+intrinsic(ids['get_array_size'], 1)+push(2)+b'\x18')
            block.jump(0x05, 'native')
            expression = expression if expression is not None else local(arr)+b'\xa4'+(0xa101).to_bytes(4, 'little')
            block.emit(array_set(arr, 4, expression))
            block.label('native')
            block.emit(b''.join(local(s) for s in reversed(arguments))+bytes([op])+data)
            patches[fid][off] = block.finish()
    return {'scope': 'Creation and placement provenance; unresolved rows are not runtime certification',
            'counts': dict(Counter(r['disposition'] for r in rows)), 'rows': rows,
            'constructor_callers': forwarding,
            'constructor_XYZ_or_XYZ_map_guard': '9AB:062',
            'original_XYZ_preserved': True, 'original_dispatch_and_waits_preserved': True}
