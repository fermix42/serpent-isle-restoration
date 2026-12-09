"""Repair qualified WP8 iceberg core losses and one native cliff corner.

Conventional private resources only. Scan the entire Map00 iceberg family,
restore only known removed original/donor interior floor cells, append terrain
without changing shared templates, and retain all existing scenery records.
"""
import argparse, hashlib, json, shutil, struct
from array import array
from pathlib import Path
from iceberg_assemblies import assemblies
from native_resources import read_flex, write_flex
from refine_native_coastline import grid, W


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for n in ('base','static','prior','removed-floors','output'):
        ap.add_argument('--'+n,type=Path,required=True)
    a=ap.parse_args()
    root=Path(__file__).resolve().parents[3]/'test-output'
    if a.output.exists() or not a.output.resolve().is_relative_to(root):
        raise ValueError('Fresh private workspace output required')
    raw=(a.base/'candidate-manifest.json').read_bytes()
    if sha(raw)!='8102f6f2876b1434f22b23c699ee4a1b23df2e5fda8696d12e9674a283e78ace':
        raise ValueError('Expected accepted geographic baseline')
    m=json.loads(raw)
    for n,h in m['output_sha256'].items():
        assert sha((a.base/'patch'/n).read_bytes())==h,n
    chunks=(a.base/'patch/u7chunks').read_bytes()
    md=(a.base/'patch/u7map').read_bytes()
    before=grid(md,chunks)
    prior=grid((a.prior/'patch/u7map').read_bytes(),(a.prior/'patch/u7chunks').read_bytes())
    removed=json.loads(a.removed_floors.read_text())
    tfa=(a.static/'tfa.dat').read_bytes()
    assert tfa[234*3:234*3+3]==bytes([8,0,27]),'Expected native4x4 zero-height ice'
    anchors={(i%W,i//W) for i,v in enumerate(before) if v&1023==234}
    ifix_ice=0
    for sc in range(144):
        for ci,member in enumerate(read_flex((a.base/'patch'/f'u7ifix{sc:02x}').read_bytes())):
            assert len(member)%4==0
            for i in range(0,len(member),4):
                b=member[i:i+4]
                if b[2]+((b[3]&3)<<8)==234:
                    assert b[1]==0,'Unexpected elevated ice needs separate qualification'
                    x=sc%12*256+ci%16*16+(b[0]>>4)
                    y=sc//12*256+ci//16*16+(b[0]&15)
                    anchors.add((x,y));ifix_ice+=1
    groups=assemblies(anchors)
    after=array('H',before);changes=[];affected=[];cores=[]
    water=lambda v:bool(tfa[(v&1023)*3]&16)
    for group in groups:
        local=[]
        for x,y in sorted(group['core']):
            i=y*W+x;cores.append(i)
            if not water(prior[i]) and water(before[i]):
                old=removed.get(str(i))
                if not old or old[0]!=prior[i]:
                    raise ValueError('Unexplained interior loss needs research: '+str((x,y)))
                assert old[0]&1023 in(11,12,16,25,31)
                after[i]=old[0]
                edit={'xy':[x,y],'before':int(before[i]),'after':int(old[0])}
                changes.append(edit);local.append(edit)
        if local:affected.append({'bounds':group['bounds'],'edits':local})
    assert len(changes)==136 and len(affected)==10,'Unexpected qualified loss census'
    assert all(not(not water(prior[i])and water(after[i]))for i in cores)
    pool=[chunks[i:i+512]for i in range(0,len(chunks),512)]
    lookup={}
    for i,b in enumerate(pool):lookup.setdefault(b,i)
    out=bytearray(md)
    for i in range(36864):
        sc,ci=divmod(i,256);x=sc%12*256+ci%16*16;y=sc//12*256+ci//16*16;tile=array('H')
        for yy in range(16):tile.extend(after[(y+yy)*W+x:(y+yy)*W+x+16])
        b=tile.tobytes()
        old_index=struct.unpack_from('<H',md,i*2)[0]
        if b==chunks[old_index*512:(old_index+1)*512]:continue
        if b not in lookup:
            assert len(pool)<65536
            lookup[b]=len(pool);pool.append(b)
        struct.pack_into('<H',out,i*2,lookup[b])
    a.output.mkdir(parents=True)
    shutil.copytree(a.base/'patch',a.output/'patch')
    (a.output/'patch/u7map').write_bytes(out)
    (a.output/'patch/u7chunks').write_bytes(b''.join(pool))
    assert b''.join(pool).startswith(chunks),'Shared terrain must be immutable'
    # A native northeast cap joins the preserved north and east cliff faces.
    # Preserve the original low ice piece at this coordinate; cap overlays it.
    x,y=835,1183
    assert before[y*W+x]==234+12*1024
    assert before[y*W+x-4] in(395,395+1024)
    assert before[(y+4)*W+x]==395+2*1024
    name='u7ifix33';old=(a.base/'patch'/name).read_bytes();members=read_flex(old)
    ci=(y%256)//16*16+(x%256)//16
    record=bytes([((x%16)<<4)|(y%16),0,195,2<<2])
    assert record not in [members[ci][i:i+4]for i in range(0,len(members[ci]),4)]
    members[ci]+=record
    (a.output/'patch'/name).write_bytes(write_flex(members,old[:128]))
    hashes={n:sha((a.output/'patch'/n).read_bytes())for n in m['output_sha256']}
    assert sorted(n for n in hashes if hashes[n]!=m['output_sha256'][n])==['u7chunks','u7ifix33','u7map']
    m.update(stage='WP8_ICEBERG_INTERIOR_AND_CLIFF_CAP_CORRECTION',installable_for_compatibility_testing=True,output_sha256=hashes)
    (a.output/'candidate-manifest.json').write_text(json.dumps(m,indent=2)+'\n')
    (a.output/'private-affected-assemblies.json').write_text(json.dumps(affected,indent=2))
    (a.output/'private-core-tiles.json').write_text(json.dumps(sorted(set(cores))))
    (a.output/'private-floor-edits.json').write_text(json.dumps(changes,indent=2))
    receipt={'scope':'AUTHORIZED_WP8_LOCAL_GEOGRAPHIC_CORRECTION','base_manifest_sha256':sha(raw),'terrain_and_IFIX_ice_anchors':len(anchors),'static_IFIX_ice_pieces':ifix_ice,'all_Map00_assemblies_scanned':len(groups),'enclosed_core_assemblies':sum(bool(q['core'])for q in groups),'enclosed_core_tiles':len(set(cores)),'affected_assemblies':len(affected),'restored_original_or_donor_floor_tiles':len(changes),'shared_terrain_templates_unchanged':True,'appended_templates':len(pool)-len(chunks)//512,'new_native_cap':{'shape':195,'frame':2,'xyz':[835,1183,0],'map':0,'original_ice_and_all_existing_IFIX_records_retained':True},'other_payloads_unchanged':len(hashes)-3,'production_engine_changes':False,'runtime_qualification':'PENDING'}
    (a.output/'correction-stage.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt))


if __name__=='__main__':main()
