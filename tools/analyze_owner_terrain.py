"""Dry-run original terrain instance ownership; emit counts/hashes, no resources."""
from array import array
from collections import Counter
import hashlib
import struct


def analyze(static,records,owners,preserved,scenery_copies=frozenset()):
    source=(static/'u7chunks').read_bytes();mapdata=(static/'u7map').read_bytes()
    if len(source)%512:raise ValueError('Non-original terrain format')
    chunks=[source[i:i+512] for i in range(0,len(source),512)]
    original_hashes={hashlib.sha256(c).digest() for c in chunks}
    derived=set();terrain_owner=bytearray([2])*(3072*3072)
    for r in records:
        if r['parent_id'] is None and r['kind']=='TERRAIN_RLE':terrain_owner[r['record_offset']]=3 if r['id'] in scenery_copies else owners[r['id']]
    blank=struct.pack('<H',48)*256 # Existing native ethereal-void flat, frame0.
    counts=Counter();stream=hashlib.sha256()
    for sc in range(144):
        for ci in range(256):
            template=struct.unpack_from('<H',mapdata,(sc*256+ci)*2)[0];base=chunks[template]
            x=(sc%12)*256+(ci%16)*16;y=(sc//12)*256+(ci//16)*16
            map0=bytearray(base);map1=bytearray(blank)
            for tile in range(256):
                at=(y+tile//16)*3072+x+tile%16;own=terrain_owner[at]
                if own==1:
                    map0[tile*2:tile*2+2]=blank[tile*2:tile*2+2]
                    map1[tile*2:tile*2+2]=base[tile*2:tile*2+2];counts['RLE_map1']+=1
                elif own in (0,3):
                    counts['RLE_map0']+=1
                    if own==3:
                        map1[tile*2:tile*2+2]=base[tile*2:tile*2+2];counts['independent_Map1_background_scenery_instances']+=1
                elif preserved[at]:
                    map1[tile*2:tile*2+2]=base[tile*2:tile*2+2];counts['Map1_original_nonRLE_flat_instances']+=1
            for mapnum,data in enumerate((map0,map1)):
                sha=hashlib.sha256(data).digest();stream.update(bytes([mapnum]));stream.update(struct.pack('<H',sc*256+ci));stream.update(sha)
                if sha not in original_hashes:derived.add(sha)
                if data!=base:counts['changed_map'+str(mapnum)+'_chunk_instances']+=1
    return {'scope':'Dry-run instance template fingerprints only; no u7map/u7chunks/IFIX/IREG resources emitted',
            'original_template_count':len(chunks),'additional_unique_templates':len(derived),
            'proposed_template_pool_upper_bound':len(chunks)+len(derived),'fits_original_unsigned16_template_indices':len(chunks)+len(derived)<=65536,
            'template_assignment_fingerprint_sha256':stream.hexdigest(),'counts':dict(counts),
            'Map0_rule':'Keep original nonRLE flats; retain canonical Map0 RLE cells; replace migrated RLE cells with native void pending separately approved ocean recovery',
            'Map1_rule':'Keep original nonRLE flats only under preservation union; keep canonical Map1 RLE cells plus explicitly listed independent native surf/wave background copies; native void outside complete context; no duplicate canonical gameplay object',
            'shared_template_rule':'Original pool indices remain stable; hash-deduplicate complete512-byte derived chunks and append in deterministic map/instance order, then rewrite only owned map-instance references',
            'fill_authorized':False}
