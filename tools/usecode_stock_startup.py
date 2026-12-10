"""Native opening initialization for original offscreen initial duty handoffs.

Hawk uses his original active duty map. The owner stages Ded_Automaton on Map01
at unchanged XYZ so maritime exploration cannot reach this offscreen actor.
Wait actors (including Sabrina) are untouched.
"""
from native_usecode import Assembler, Function, array_set, intrinsic, local, pop, push


def apply(original, ids, helpers, entry_prefixes):
    fid = 0xa102
    if fid in original or any(f.id == fid for f in helpers):
        raise ValueError('Stock startup function collision')
    block = Assembler()
    block.emit(b'\x50\0\0')  # Function-owned persisted initialization static.
    block.jump(0x05, 'initialize')
    block.emit(b'\x25')
    block.label('initialize')
    block.emit(push(1)+b'\x51\0\0')
    for npc, target in ((40, 1), (185, 1)):
        label = f'next{npc}'
        block.emit(push(-npc)+intrinsic(ids['get_map_num'], 1)+push(target)+b'\x22')
        block.jump(0x05, f'move{npc}')
        block.jump(0x06, label)
        block.label(f'move{npc}')
        block.emit(push(-npc)+intrinsic(ids['get_object_position'], 1)+pop(0))
        block.emit(array_set(0, 4, push(target))+local(0)+push(-npc)
                   +intrinsic(ids['move_object'], 2, False))
        block.emit(push(-npc)+intrinsic(ids['run_schedule'], 1, False))
        block.label(label)
    block.emit(b'\x25')
    helpers.append(Function(fid, b'', 0, 1, b'', block.finish()))
    # Original opening egg at481,2483 invokes6CB. No new egg or quest flag.
    if 0x6cb in entry_prefixes:
        raise ValueError('Opening entry prefix already owned')
    entry_prefixes[0x6cb] = b'\xa4'+fid.to_bytes(4, 'little')
    return {'entry': '6CB', 'helper': 'A102', 'initial_duty_actors': [40, 185],
            'Wait_actors_untouched': True, 'XYZ_preserved': True,
            'original_quest_flags_untouched': True}
