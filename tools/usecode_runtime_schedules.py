"""Qualify reviewed authored runtime duties, including companion storm/reunion."""
from native_usecode import Assembler, array_set, intrinsic, local, pop, push


def native_activation(ids, actor, position, destination, op, data):
    """Select the actor's duty map at activation, without an early assignment move."""
    if int.from_bytes(data[:2], 'little') != ids['run_schedule'] or data[2] != 1:
        raise ValueError('Expected ordinary native run_schedule')
    block = Assembler()
    block.emit(pop(actor)+local(actor)+intrinsic(ids['get_map_num'],1)
               +push(destination)+b'\x1a')
    block.jump(0x05,'activate')
    block.emit(local(actor)+intrinsic(ids['get_object_position'],1)+pop(position))
    block.emit(array_set(position,4,push(destination))+local(position)+local(actor)
               +intrinsic(ids['move_object'],2,False))
    block.label('activate')
    block.emit(local(actor)+bytes([op])+data)
    return block.finish()


def apply(read, ops, ids, patches, slot, ocean, stock=False):
    applied = []
    for row in read('inventory/owner-directed-runtime-replacements.json')['rows']:
        fid, off = (int(v, 16) for v in row['site'].split(':'))
        op, data = ops[fid][off]
        if op not in (0x38, 0x39) or int.from_bytes(data[:2], 'little') != ids['set_new_schedules'] or data[2] != 4:
            raise ValueError('Authored runtime schedule call changed')
        maps = {d['revised_map'] for d in row['duties']}
        if len(maps) != 1 or any(ocean[d['xyz'][1]*3072+d['xyz'][0]] != d['revised_map'] for d in row['duties']):
            raise ValueError('Runtime duty domain differs from approved geography')
        if off in patches[fid]:
            raise ValueError('Runtime schedule site claimed twice')
        destination = maps.pop()
        if stock:
            # Ordinary native schedules use the actor's map when activated,
            # rather than capturing an optional fork map at assignment.
            applied.append({'site': row['site'], 'map': destination,
                            'duties': len(row['duties']), 'native_arguments': 4})
            continue
        args = [slot(fid) for _ in range(4)]
        # Native optional fifth argument is lift, sixth is destination map.
        # Original four evaluated arguments are retained in their original order.
        patches[fid][off] = (b''.join(pop(s) for s in args) + push(destination) + push(0)
                            + b''.join(local(s) for s in reversed(args))
                            + intrinsic(ids['set_new_schedules'], 6, op == 0x38))
        applied.append({'site': row['site'], 'map': destination, 'duties': len(row['duties'])})
    if {r['site'] for r in applied} != {'403:341','428:179','428:297','490:160',
                                      '759:287','759:2A4','401:22E','402:290'}:
        raise ValueError('Reviewed runtime replacement coverage changed')
    if stock:
        # Shamino's first post-storm placement belongs at the original immediate
        # run_schedule boundary. Later tavern assignments must not move him.
        fid, off = 0x759, 0x28e
        op, data = ops[fid][off]
        if int.from_bytes(data[:2], 'little') != ids['run_schedule'] or data[2] != 1:
            raise ValueError('Original Shamino schedule activation changed')
        actor = slot(fid)
        patches[fid][off] = (pop(actor) + push(0) + push(0) + push(2611) + push(607)
                            + b'\x1e\x04\x00' + local(actor)
                            + intrinsic(ids['move_object'], 2, False)
                            + local(actor) + bytes([op]) + data)
        # Hawk's other return branch has no original preceding placement. Keep
        # its future assignment unchanged and select Map00 only when it runs.
        fid, off = 0x428, 0x29e
        op, data = ops[fid][off]
        patches[fid][off] = native_activation(ids, slot(fid), slot(fid), 0, op, data)
    return {'mapped_schedule_sites': [r['site'] for r in applied], 'rows': applied,
            **({'stock_prototype': True, 'shamino_handoff': '759:28E',
                'hawk_activation_handoff': '428:29E',
                'future_assignments_move_actors': False} if stock else {})}
