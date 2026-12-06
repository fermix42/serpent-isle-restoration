"""Bounded native-visible surroundings design; no game resources or images emitted.

Separate canonical ownership from background preservation. A toroidal conservative
64-tile envelope covers a640x480 logical viewport plus24 tiles of lift/art/scroll
allowance around every selected cell. It is a review envelope, not a visibility
proof, playable allocation, migration selector or promise for unlimited zoom-out.
"""
from array import array
import hashlib
import struct
N=3072
RADIUS=64

def dilate(core,radius=RADIUS):
    horizontal=bytearray(N*N)
    for y in range(N):
        row=core[y*N:(y+1)*N];start=0
        while True:
            lo=row.find(1,start)
            if lo<0:break
            hi=row.find(0,lo)
            if hi<0:hi=N
            a,b=lo-radius,hi+radius
            horizontal[y*N+max(0,a):y*N+min(N,b)]=b'\1'*(min(N,b)-max(0,a))
            if a<0:horizontal[y*N+N+a:(y+1)*N]=b'\1'*(-a)
            if b>N:horizontal[y*N:y*N+b-N]=b'\1'*(b-N)
            start=hi
    counts=array('H',[0])*N
    for y in range(-radius,radius+1):
        row=horizontal[(y%N)*N:(y%N+1)*N]
        for x,v in enumerate(row):counts[x]+=v
    out=bytearray(N*N)
    for y in range(N):
        out[y*N:(y+1)*N]=bytes(v>0 for v in counts)
        old=horizontal[((y-radius)%N)*N:((y-radius)%N+1)*N]
        new=horizontal[((y+radius+1)%N)*N:((y+radius+1)%N+1)*N]
        for x in range(N):counts[x]+=new[x]-old[x]
    return out

def build(static,core,records,owners,component_floor,component_maps,surface,cleanup,footprint):
    needed=dilate(core);blocked=bytearray(N*N);clones=[];retained_contacts=[]
    # Retained floors and actual whole objects must not be silently transferred.
    for at,label in enumerate(component_floor):
        if label and component_maps[label]==0:blocked[at]=1
    for r in records:
        if r['parent_id'] is not None or owners[r['id']]:continue
        x,y,w,h=footprint(r)
        safe=r['kind']=='TERRAIN_RLE' and r['name'] in ('surf','waves')
        points=[((y-dy)%N)*N+(x-dx)%N for dy in range(h) for dx in range(w)]
        if safe and any(needed[at] and not core[at] for at in points) and not any(cleanup[at] for at in points):
            clones.append({'source_root_id':r['id'],'treatment':'INDEPENDENT_NATIVE_TERRAIN_SCENERY_COPY; original canonical root remainsMap0; no shared mutable identity','shape':r['shape'],'frame':r['frame']})
        elif not safe:
            if any(needed[at] and not core[at] for at in points):retained_contacts.append({'source_root_id':r['id'],'kind':r['kind'],'name':r['name'],'treatment':'RETAIN_MAP0; potential foreground visibility/collision overlap; do not copy interactive object or claim visual equivalence'})
            for at in points:blocked[at]=1
    maps=(static/'u7map').read_bytes();chunks=(static/'u7chunks').read_bytes()
    accepted=bytearray(core);halo=bytearray(N*N);conflict=bytearray(N*N);sourcehash=hashlib.sha256();counts={}
    for sc in range(144):
        for ci in range(256):
            template=struct.unpack_from('<H',maps,(sc*256+ci)*2)[0];base=chunks[template*512:template*512+512]
            x=sc%12*256+ci%16*16;y=sc//12*256+ci//16*16
            for t in range(256):
                at=(y+t//16)*N+x+t%16
                if not needed[at] or core[at]:continue
                shape=struct.unpack_from('<H',base,t*2)[0]&1023
                # Water/void can be repeated as background. Natural retained land,
                # retained floors and object contexts require an explicit fidelity disposition.
                if cleanup[at]:
                    conflict[at]=1;continue
                if blocked[at] or (surface[at] and shape not in (0,8,12,48,63)):conflict[at]=1
                # Preserve the required source terrain even in a flagged overlap;
                # a flag blocks fidelity sign-off, never silently erases the scenery.
                accepted[at]=halo[at]=1
                sourcehash.update(struct.pack('<I',at));sourcehash.update(base[t*2:t*2+2])
    # No partial decorative object copies; discard any clone with an excluded footprint.
    byid={r['id']:r for r in records if r['parent_id'] is None}
    clones=[c for c in clones if all(accepted[((y-dy)%N)*N+(x-dx)%N] and not cleanup[((y-dy)%N)*N+(x-dx)%N] for x,y,w,h in [footprint(byid[c['source_root_id']])] for dy in range(h) for dx in range(w))]
    per_component=[]
    # Connected original core allocations, not painted boxes; exact masks stay local.
    remaining=bytearray(core)
    from collections import deque
    for seed,yes in enumerate(remaining):
        if not yes:continue
        remaining[seed]=0;q=deque([seed]);count=0;x0=y0=N;x1=y1=0
        while q:
            at=q.popleft();x,y=at%N,at//N;count+=1;x0=min(x0,x);x1=max(x1,x);y0=min(y0,y);y1=max(y1,y)
            for other in (y*N+(x-1)%N,y*N+(x+1)%N,((y-1)%N)*N+x,((y+1)%N)*N+x):
                if remaining[other]:remaining[other]=0;q.append(other)
        per_component.append({'id':'VC-'+str(seed),'seed_world_xy':[seed%N,seed//N],'core_tiles':count,'reporting_bounds_only':[x0,y0,x1,y1],'rule':'64-tile toroidal viewing envelope; preserve original safe background; retained foreground/land and corner exclusions remain explicit conflicts, never blind copies'})
    summary={'schema_version':1,'scope':'Original visible background preservation design, separate from canonical migration ownership; no conversion',
      'logical_viewport_review_pixels':[640,480],'tile_pixels':8,'surround_radius_tiles':RADIUS,'viewport_half_width_tiles':40,'extra_lift_art_scroll_allowance_tiles':24,
      'source_basis':['gamewin.h:get_win_tile_rect uses game width/height divided by c_tilesize','gamerend.cc:paint_map uses lift*c_tilesize/2 and wraparound','Original static/u7map and u7chunks instance bytes'],
      'limit':'Conservative source-supported envelope, not pixel occlusion or runtime fidelity certification. Larger logical views, free camera outside selected contexts and opaque roof clipping require later candidate checks; do not infer infinite coverage.',
      'core_tiles':sum(core),'required_view_envelope_tiles':sum(needed),'added_original_background_tiles':sum(halo),'retained_context_or_corner_conflict_tiles':sum(conflict),
      'core_mask_sha256':hashlib.sha256(core).hexdigest(),'required_envelope_sha256':hashlib.sha256(needed).hexdigest(),'added_background_mask_sha256':hashlib.sha256(halo).hexdigest(),'conflict_mask_sha256':hashlib.sha256(conflict).hexdigest(),
      'original_background_instance_values_sha256':sourcehash.hexdigest(),'preservation_mask_sha256':hashlib.sha256(accepted).hexdigest(),
      'retained_root_contact_count':len(retained_contacts),'retained_root_contact_ids_sha256':hashlib.sha256(('\n'.join(r['source_root_id'] for r in retained_contacts)).encode()).hexdigest(),'canonical_root_ownership_changed':False,'independent_decorative_terrain_copies':len(clones),'decorative_copy_rule':'Only original TERRAIN_RLE surf/waves, whole footprint, no corner fragments; native independent scenery, never NPCs/eggs/containers/doors or shared mutable projections',
      'every_core_connected_allocation_has_context_rule':True,'allocations':per_component,
      'conflict_rule':'Mask includes required original nonRLE terrain, but does not authorize moving retained foreground or changing collision. Keep Fawn/Monitor and all canonical retained content onMap0. Do not copy unrelated retained content or substitute void and claim fidelity. Exact private conflict mask is an unresolved visibility/occlusion and context-disposition worklist for targeted candidate checks, not migration authority.',
      'runtime_fidelity':'NOT_TESTED','conversion_authorized':False}
    return accepted,halo,needed,conflict,clones,retained_contacts,summary
