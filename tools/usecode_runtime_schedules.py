"""Qualify reviewed authored runtime duties, including companion storm/reunion."""
from native_usecode import intrinsic, local, pop, push


def apply(read, ops, ids, patches, slot, ocean):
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
        args = [slot(fid) for _ in range(4)]
        destination = maps.pop()
        # Native optional fifth argument is lift, sixth is destination map.
        # Original four evaluated arguments are retained in their original order.
        patches[fid][off] = (b''.join(pop(s) for s in args) + push(destination) + push(0)
                            + b''.join(local(s) for s in reversed(args))
                            + intrinsic(ids['set_new_schedules'], 6, op == 0x38))
        applied.append({'site': row['site'], 'map': destination, 'duties': len(row['duties'])})
    if {r['site'] for r in applied} != {'403:341','428:179','428:297','490:160',
                                      '759:287','759:2A4','401:22E','402:290'}:
        raise ValueError('Reviewed runtime replacement coverage changed')
    return {'mapped_schedule_sites': [r['site'] for r in applied], 'rows': applied}
