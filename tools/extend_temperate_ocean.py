"""Extend original temperate coastal water patterns into restored ocean only.

Native pure-water donor patches are matched to retained-coast distance. Retained original
water, cold water/transitions, land, objects and shared templates are immutable.
Output is private and requires native qualification before installation.
"""
import argparse,hashlib,json,shutil,struct
from array import array
from collections import deque,Counter
from pathlib import Path
from refine_native_coastline import grid,W

def sha(b):return hashlib.sha256(b).hexdigest()

def distances(world,allowed,seeds,limit):
    n=len(world);d=bytearray([255])*n;q=deque()
    for i in seeds:
        if allowed[i] and d[i]>1:d[i]=1;q.append(i)
    while q:
        i=q.popleft();v=d[i]+1
        if v>limit:continue
        x=i%W
        for j in(i-W if i>=W else i,i+W if i<n-W else i,i-1 if x else i,i+1 if x<W-1 else i):
            if allowed[j]and d[j]>v:d[j]=v;q.append(j)
    return d

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in('base','static','ocean-mask','output'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();out=a.output.resolve()
    if out.exists()or not out.is_relative_to(Path(__file__).resolve().parents[3]/'test-output'):raise ValueError('Fresh private workspace output required')
    raw=(a.base/'candidate-manifest.json').read_bytes();assert sha(raw)=='a75bed3f894017bb386a784eb6cecf50bcd424cccbc81137a7e3dad5a2c9b7e4';m=json.loads(raw)
    for n,h in m['output_sha256'].items():assert sha((a.base/'patch'/n).read_bytes())==h,n
    md=(a.base/'patch/u7map').read_bytes();chunks=(a.base/'patch/u7chunks').read_bytes();before=grid(md,chunks);original=grid((a.static/'u7map').read_bytes(),(a.static/'u7chunks').read_bytes());tfa=(a.static/'tfa.dat').read_bytes();gfx=(a.static/'shapes.vga').read_bytes()
    mask=a.ocean_mask.read_bytes();assert len(mask)==W*W and sha(mask)=='14e6666aab735cd815810eb58eb1c6fcae1b76e53e2a2e4c56b2a12af012d7fd'
    water={s for s in range(1024)if tfa[s*3:s*3+3]==tfa[24:27]};allowed=bytearray(v&1023 in water for v in before);n=W*W
    coast=[];cold=[]
    for i,v in enumerate(before):
        x,y=i%W,i//W;sh=v&1023
        if y>=900 and not allowed[i]and sh!=48:
            coast.extend(j for j in(i-W if i>=W else i,i+W if i<n-W else i,i-1 if x else i,i+1 if x<W-1 else i)if allowed[j])
        if y<1400 and(sh in(3,6,31,73,234)or sh==12 and((v>>10)&31)>=6):
            cold.extend(j for j in(i,i-W if i>=W else i,i+W if i<n-W else i,i-1 if x else i,i+1 if x<W-1 else i)if allowed[j])
    dist=distances(before,allowed,coast,160);cold_dist=distances(before,allowed,cold,96)
    valid=set()
    for sh in(2,8,19,20,26,30,64,65):
        assert sh in water
        off,size=struct.unpack_from('<II',gfx,128+8*sh);flat=gfx[off:off+size];assert struct.unpack_from('<I',flat)[0]!=len(flat)
        for f in range(min(32,size//64)):
            pix=flat[f*64:f*64+64]
            if set(pix)<=(set(range(73,83))|set(range(224,232))):valid.add(sh+f*1024)
    samples=(2*W+2,2*W+13,13*W+2,13*W+13);donors=[];unique=set()
    for y in range(1408,3056,16):
        for x in range(0,W,16):
            i=y*W+x;cells=array('H')
            for dy in range(16):cells.extend(original[i+dy*W:i+dy*W+16])
            if any((v&32767)not in valid for v in cells):continue
            if any(original[i+dy*W+dx]!=before[i+dy*W+dx]for dy in range(16)for dx in range(16)):continue
            vector=tuple(min(dist[i+j],128)for j in samples);key=(cells.tobytes(),tuple(v//8 for v in vector))
            if key in unique:continue
            unique.add(key);donors.append((vector,cells,x,y))
    assert len(donors)>32
    after=array('H',before);ledger=[];used=Counter();cold_skips=0
    for y in range(896,W,16):
        for x in range(0,W,16):
            i=y*W+x;eligible=[]
            for dy in range(16):
                for dx in range(16):
                    j=i+dy*W+dx
                    if before[j]&32767!=8200 or (not mask[j] and original[j]&32767==8200) or j//W<900 or dist[j]>112:continue
                    if cold_dist[j]<=96:cold_skips+=1;continue
                    eligible.append((j,dy*16+dx))
            if not eligible:continue
            vector=tuple(min(dist[i+j],128)for j in samples)
            scores=sorted((sum(abs(a-b)for a,b in zip(vector,d[0])),k)for k,d in enumerate(donors));best=scores[0][0];near=[k for score,k in scores[:8]if score<=best+8];k=near[((x//16)*73+(y//16)*151)%len(near)];donor=donors[k]
            for j,offset in eligible:
                v=donor[1][offset]
                if v&32767==8200:continue
                after[j]=v;ledger.append([j%W,j//W,before[j],v]);used[k]+=1
    assert ledger
    pool=[chunks[i:i+512]for i in range(0,len(chunks),512)];indices={}
    for i,b in enumerate(pool):indices.setdefault(b,i)
    result=bytearray(md)
    for i in range(36864):
        sc,ci=divmod(i,256);x=sc%12*256+ci%16*16;y=sc//12*256+ci//16*16;tile=array('H')
        for dy in range(16):tile.extend(after[(y+dy)*W+x:(y+dy)*W+x+16])
        b=tile.tobytes()
        if b not in indices:indices[b]=len(pool);pool.append(b)
        struct.pack_into('<H',result,i*2,indices[b])
    assert len(pool)<65536
    out.mkdir();shutil.copytree(a.base/'patch',out/'patch');(out/'patch/u7map').write_bytes(result);(out/'patch/u7chunks').write_bytes(b''.join(pool));hashes={n:sha((out/'patch'/n).read_bytes())for n in m['output_sha256']};assert sorted(n for n,h in hashes.items()if h!=m['output_sha256'][n])==['u7chunks','u7map']
    report={'status':'TEMPERATE_OCEAN_NATIVE_QUALIFICATION_REQUIRED','baseline_manifest_sha256':sha(raw),'changed_tiles':len(ledger),'appended_templates':len(pool)-len(chunks)//512,'donor_patches':len(donors),'used_donors':len(used),'cold_guard_tiles_skipped':cold_skips,'minimum_y':min(v[1]for v in ledger),'maximum_coast_distance':max(dist[v[1]*W+v[0]]for v in ledger),'coast_distance_metric':'four-neighbor water-path distance; cap112, full native donor patterns selected by four-point distance profile','cold_policy':'Y<900 unchanged; existing cold/transition words unchanged; at least96 water-path tiles from northern ice/cold texture','original_recovery_mask_sha256':sha(mask),'unchanged_original_plain_water_outside_recovery':True,'all_changed_cells_identical_water_TFA':True,'shared_terrain_prefix_unchanged':True,'other292_payloads_unchanged':True,'WP7':'OPEN','WP8':'HELD','source_sha256':{name:sha((a.static/name).read_bytes())for name in('u7map','u7chunks','tfa.dat','shapes.vga')}}
    m.update(stage='WP7_TEMPERATE_COASTAL_WATER',installable_for_compatibility_testing=False,output_sha256=hashes,temperate_water=report);(out/'candidate-manifest.json').write_text(json.dumps(m,indent=2)+'\n');(out/'private-tile-changes.json').write_text(json.dumps(ledger));(out/'water-receipt.json').write_text(json.dumps(report,indent=2)+'\n');(out/'.incomplete').write_text('Native qualification required.\n');print(json.dumps(report))
if __name__=='__main__':main()
