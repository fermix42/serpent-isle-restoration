"""Owner-approved geographic retention, shared by research reproducers only.

No game output. Exact cells/whole roots remain local; public policy uses source
component IDs. Context geometry is not a new coastline or walkability proof.
"""
import json
from pathlib import Path
from reproduce_floor_model import MOUNTAINS


class Retention:
    def __init__(self, repo, inventory, records, tfa):
        self.policy = json.loads((Path(repo)/'inventory/approved-monitor-retention.json').read_text(encoding='utf-8'))
        self.components = set(self.policy['component_ids'])
        self.floor = {(x,y) for c in inventory['chambers'] if c['id'] in self.components
                      for y,lo,hi in c['floor_spans'] for x in range(lo,hi+1)}
        assert len(self.components)==33 and len(self.floor)==self.policy['floor_cells']==10908
        roots = [r for r in records if r['parent_id'] is None]
        self.xy = set(self.floor)
        self.roofs = set()
        for r in roots:
            if r['shape_class']!=14 or r['shape'] not in MOUNTAINS:
                continue
            x,y,z = r['world_xyz'];w,h = r['dimensions_xy']
            if r['shape'] not in {436,437,444,448,466,477} and r['frame']==0 and tfa[r['shape']*3+2]&128:
                x,y,w,h = x//16*16+15,y//16*16+15,16,16
            cells = {((x-dx)%3072,(y-dy)%3072) for dy in range(h) for dx in range(w)}
            if cells & self.floor:
                self.roofs.add(r['id']);self.xy.update(cells)
        self.roots = set(self.roofs)
        # Whole objects inside the original roof context, including inventory
        # roots; touching-floor perimeter covers mutable doors at stencil holes.
        for r in roots:
            x,y,z = r['world_xyz'];w,h = r['dimensions_xy']
            footprint = {((x-dx)%3072,(y-dy)%3072) for dy in range(h) for dx in range(w)}
            perimeter = {(xx,yy) for yy in range(max(0,y-h),min(3072,y+2))
                         for xx in range(max(0,x-w),min(3072,x+2))
                         if not (xx in (x-w,x+1) and yy in (y-h,y+1))}
            if footprint & self.xy or perimeter & self.floor:
                self.roots.add(r['id'])
        for r in roots:
            if r['id'] in self.roots:
                x,y,z=r['world_xyz'];w,h=r['dimensions_xy']
                self.xy.update(((x-dx)%3072,(y-dy)%3072) for dy in range(h) for dx in range(w))

    def contains(self, xyz):
        return tuple(xyz[:2]) in self.xy
