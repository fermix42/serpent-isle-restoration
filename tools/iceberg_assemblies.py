"""Native four-tile iceberg footprints and their enclosed interior floors.

A ring of scenery can enclose essential flat artwork not covered by any single
sprite bounding box. Preserve that core as part of the complete assembly.
"""
from collections import deque


def assemblies(anchors):
    cells = set()
    for x, y in anchors:
        cells.update((xx, yy) for yy in range(y-3, y+1) for xx in range(x-3, x+1))
    remaining = set(cells)
    result = []
    while remaining:
        seed = min(remaining)
        pending = deque([seed])
        remaining.remove(seed)
        body = {seed}
        while pending:
            x, y = pending.popleft()
            for v in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                if v in remaining:
                    remaining.remove(v)
                    body.add(v)
                    pending.append(v)
        x0, x1 = min(x for x,y in body), max(x for x,y in body)
        y0, y1 = min(y for x,y in body), max(y for x,y in body)
        outside = {(x0-1,y0-1)}
        pending = deque(outside)
        while pending:
            x, y = pending.popleft()
            for v in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                xx, yy = v
                if x0-1 <= xx <= x1+1 and y0-1 <= yy <= y1+1 and v not in body and v not in outside:
                    outside.add(v)
                    pending.append(v)
        core = {(x,y) for y in range(y0,y1+1) for x in range(x0,x1+1) if (x,y) not in body and (x,y) not in outside}
        result.append({'bounds':[x0,y0,x1,y1], 'body':body, 'core':core})
    return result
