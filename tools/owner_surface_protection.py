"""Protect existing natural terrain connected to owner-retained geography.

This is an original-data retention guard, never an inferred future coastline,
collision graph, dungeon classifier or migration selector. Native chunk instances
are read without changing shared templates. Detached selected natural set pieces
are not protected merely because their flat has a natural material name.
"""
from array import array
from collections import deque
import struct
from read_world_records import WorldRecords

N=3072
NATURAL={'sand','ice','swamp','dirt','sandy grass','muddy bank','snow','grass',
         'muck','rocky grass','sandy ground','grassy mud','mud','ice ice baby'}


def retained_surface(static,category_grid):
    index=WorldRecords(static)
    natural_shapes={i for i,name in enumerate(index.names[:1024]) if name in NATURAL}
    mapdata=(static/'u7map').read_bytes();chunks=(static/'u7chunks').read_bytes()
    cache={};grid=bytearray(N*N)
    for sc in range(144):
        for ci in range(256):
            template=struct.unpack_from('<H',mapdata,(sc*256+ci)*2)[0]
            if template not in cache:
                cache[template]=bytes(int((struct.unpack_from('<H',chunks,template*512+i*2)[0]&1023) in natural_shapes) for i in range(256))
            row=cache[template];x=(sc%12)*256+(ci%16)*16;y=(sc//12)*256+(ci//16)*16
            for dy in range(16):grid[(y+dy)*N+x:(y+dy)*N+x+16]=row[dy*16:dy*16+16]
    original=sum(grid);protected=bytearray(N*N);groups=0
    for seed,occupied in enumerate(grid):
        if not occupied:continue
        grid[seed]=0;q=deque([seed]);members=array('I');touches_retained=False
        while q:
            at=q.popleft();members.append(at);x,y=at%N,at//N
            if category_grid[(y//16)*192+x//16]!=1:touches_retained=True
            for other in ((at-1 if x else -1),(at+1 if x<N-1 else -1),(at-N if y else -1),(at+N if y<N-1 else -1)):
                if other>=0 and grid[other]:grid[other]=0;q.append(other)
        if touches_retained:
            groups+=1
            for at in members:protected[at]=1
    # A two-tile retention apron includes shore sprites whose anchor is offshore.
    # Whole-object footprints are still checked against this guard separately.
    padded=bytearray(protected)
    for y in range(N):
        for x in range(N):
            if protected[y*N+x]:
                lo=max(0,x-2);hi=min(N,x+3)
                for yy in range(max(0,y-2),min(N,y+3)):padded[yy*N+lo:yy*N+hi]=b'\1'*(hi-lo)
    return padded,{'native_natural_tiles':original,'retained_connected_natural_tiles':sum(protected),
                   'retained_natural_groups':groups,'retention_guard_with_two_tile_apron':sum(padded),
                   'basis':'Original natural-flat four-neighbor allocation touches unpainted/retain/investigate owner direction; two-tile shoreline protection apron; not native reachability or future ocean design',
                   'natural_shape_ids':sorted(natural_shapes)}
