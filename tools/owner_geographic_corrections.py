"""Owner-directed corrections derived from original instance flats; no resources emitted."""
import hashlib
import struct
from owner_surface_protection import NATURAL
from read_world_records import WorldRecords
N=3072
UPPER_LEFT=[48,0,255,95]
AMBER=[1984,2432,2175,2559]
def inside(x,y,b):return b[0]<=x<=b[2] and b[1]<=y<=b[3]
def derive(static,records):
    names=WorldRecords(static).names;maps=(static/'u7map').read_bytes();chunks=(static/'u7chunks').read_bytes()
    def shape(x,y):
        sc=y//256*12+x//256;ci=y%256//16*16+x%256//16
        t=struct.unpack_from('<H',maps,(sc*256+ci)*2)[0]
        return struct.unpack_from('<H',chunks,t*512+(y%16*16+x%16)*2)[0]&1023
    migrate=bytearray(N*N);cleanup=bytearray(N*N)
    for y in range(96):
        for x in range(48,256):
            if names[shape(x,y)]!='water':migrate[y*N+x]=1
    corner_boxes=[[0,0,47,47],[3024,0,3071,47],[3024,3024,3071,3071]]
    for b in corner_boxes:
        for y in range(b[1],b[3]+1):
            for x in range(b[0],b[2]+1):
                if names[shape(x,y)] in NATURAL:cleanup[y*N+x]=1
    removals=[]
    for r in records:
        if r['parent_id'] is not None:continue
        x,y,z=r['world_xyz'];w,h=r['dimensions_xy']
        if r['name']=='surf' and any(inside(x,y,b) for b in corner_boxes):
            removals.append(r['id'])
            for dy in range(h):
                for dx in range(w):cleanup[((y-dy)%N)*N+(x-dx)%N]=1
    return migrate,cleanup,{'authority':'Explicit owner correction: complete upper-left void/island and amber toMap1; three extreme corner shores become ocean without Map1 preservation; Fawn and Monitor stayMap0; no conversion',
        'upper_left_source_context_frame':UPPER_LEFT,'upper_left_exact_nonwater_flat_tiles':sum(migrate),
        'upper_left_exact_nonwater_flat_mask_sha256':hashlib.sha256(migrate).hexdigest(),
        'corner_source_frames':corner_boxes,'corner_cleanup_tiles':sum(cleanup),'corner_cleanup_mask_sha256':hashlib.sha256(cleanup).hexdigest(),
        'corner_surf_root_ids':removals,'corner_surf_roots':len(removals),
        'corner_rule':'Keep native Map0 fidelity baseline until ocean work; then replace exact natural flats and whole surf footprints with ocean, remove listed surf roots; no Map1 copy. Original data remains immutable.',
        'amber_map':1,'purpose_unverified':True,'conversion_authorized':False}
def spans(mask):
    out=[]
    for y in range(N):
        start=None
        for x in range(N+1):
            yes=x<N and mask[y*N+x]
            if yes and start is None:start=x
            if not yes and start is not None:out.append([y,start,x-1]);start=None
    return out
