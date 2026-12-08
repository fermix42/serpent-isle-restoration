"""Synthetic intent geometry only; no original game fixture or imagery."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'tools'))
from reconcile_geographic_intent import preview,validate_intent


def document():
    return {'schema':'serpent-isle-geographic-intent','version':1,'datasetId':'test',
            'world':{'width':3072,'height':3072,'unit':'world_tile','xDirection':'east','yDirection':'south'},
            'baseGrid':16,'defaultCategory':'unclassified',
            'regions':[{'id':'m','category':'migration','name':'Stage','notes':'Whole scene'},
                       {'id':'r','category':'retain','name':'Land','notes':''}],
            'cells':[]}


class Reconciliation(unittest.TestCase):
    def setUp(self):
        self.inventory={'chambers':[{'id':'cross','floor_spans':[[0,0,31]]},
                                    {'id':'outside','floor_spans':[[48,48,63]]}],
                        'npcs':[{'id':7,'x':1,'y':1}], 'schedules':[{'id':7,'x':20,'y':1}]}

    def test_unselected_is_never_assigned(self):
        p=preview(document(),'test',self.inventory)
        self.assertEqual(p['components'],[])
        self.assertFalse(p['generation_authorized'])

    def test_partial_component_is_flagged_instead_of_cut(self):
        d=document();d['cells']=[[0,0,'m']]
        p=preview(d,'test',self.inventory)
        self.assertEqual(p['components'][0]['tile_counts'],{'migration':16,'unclassified':16})
        self.assertIn('CROSSES_OWNER_INTENT_BOUNDARY',p['components'][0]['flags'])
        self.assertIsNone(p['components'][0]['assigned_map'])
        self.assertEqual(p['initial_actors'][0]['id'],7)

    def test_conflicting_component_and_existing_approval_preserved(self):
        d=document();d['cells']=[[0,0,'m'],[1,0,'r']]
        p=preview(d,'test',self.inventory,approved_components=['cross'])
        fs=p['components'][0]['flags']
        self.assertIn('CONFLICTING_MIGRATION_AND_RETENTION',fs)
        self.assertIn('CONFLICT_WITH_EXISTING_OWNER_APPROVAL_O1',fs)
        self.assertIsNone(p['components'][0]['assigned_map'])

    def test_whole_world_root_and_contents_are_not_sliced(self):
        d=document();d['cells']=[[0,0,'m']]
        root={'id':'root','parent_id':None,'root_id':'root','world_xyz':[16,0,0],'dimensions_xy':[2,1],'shape':1,'shape_class':1}
        child={**root,'id':'child','parent_id':'root'}
        p=preview(d,'test',self.inventory,[root,child])
        self.assertEqual(len(p['world_roots']),1)
        self.assertEqual(p['world_roots'][0]['contained_descendants_follow_root'],1)
        self.assertIn('CROSSES_OWNER_INTENT_BOUNDARY',p['world_roots'][0]['flags'])

    def test_parser_rejects_wrong_grid_dataset_and_duplicate_cells(self):
        d=document()
        for change in ({'baseGrid':32},{'datasetId':'other'},{'cells':[[0,0,'m'],[0,0,'r']]},{'cells':[[192,0,'m']]},{'defaultCategory':'migration'}):
            with self.assertRaises(ValueError):validate_intent({**d,**change},'test')


class ExactReconciliation(unittest.TestCase):
    def document(self,spans):
        return {'schema':'serpent-isle-geographic-intent','version':2,'datasetId':'wp7','precision':1,'world':{'width':3072,'height':3072,'unit':'world_tile','xDirection':'east','yDirection':'south'},'notes':'','spans':spans}

    def test_single_tile_stays_single_during_full_component_review(self):
        d=self.document([[0,15,15,1]])
        p=preview(d,'wp7',{'chambers':[{'id':'building','floor_spans':[[0,0,31]]}]})
        self.assertEqual(p['components'][0]['tile_counts'],{'unclassified':31,'migration':1})
        self.assertEqual(p['original_spans_preserved'],d['spans'])
        self.assertFalse(p['owner_tiles_expanded']);self.assertFalse(p['generation_authorized'])

    def test_whole_root_and_protect_are_reported_without_choosing_map(self):
        d=self.document([[0,15,15,1],[0,16,16,4]])
        root={'id':'root','parent_id':None,'root_id':'root','world_xyz':[16,0,0],'dimensions_xy':[2,1],'shape':1,'shape_class':1}
        p=preview(d,'wp7',{'chambers':[]},[root])
        self.assertIn('ROOT_CROSSES_PROTECTED_PAINT; OWNER_DECISION_REQUIRED',p['world_roots'][0]['flags'])
        self.assertIsNone(p['world_roots'][0]['assigned_map'])
        q=preview(self.document([[0,15,15,5]]),'wp7',{'chambers':[{'id':'building','floor_spans':[[0,15,15]]}]})
        self.assertIn('EXPLICIT_OWNER_INSTRUCTIONS_OVERLAP; PAINT_PRESERVED',q['components'][0]['flags'])

    def test_exact_bad_spans_are_rejected(self):
        for spans in [[[0,1,2,1],[0,2,3,4]],[[3072,0,0,1]],[[0,0,0,0]]]:
            with self.assertRaises(ValueError):validate_intent(self.document(spans),'wp7')

    def test_mixed_shared_terrain_gets_one_tile_custom_template(self):
        import struct
        from native_resources import ocean_terrain
        pointers=bytearray(36864*2);struct.pack_into('<H',pointers,(108*256+4)*2,1)
        chunks=struct.pack('<H',12)*256+struct.pack('<H',8200)*256
        mask=bytearray(3072**2);mask[16*3072+15]=1
        outputs,report=ocean_terrain(bytes(pointers),chunks,mask)
        again,_=ocean_terrain(bytes(pointers),chunks,mask)
        self.assertEqual(outputs,again);self.assertEqual(outputs['map01/u7map'],bytes(pointers))
        self.assertEqual(outputs['u7chunks'][:1024],chunks)
        selected=struct.unpack_from('<H',outputs['u7map'],16*2)[0]
        neighbor=struct.unpack_from('<H',outputs['u7map'],17*2)[0]
        tile=struct.unpack_from('<256H',outputs['u7chunks'],selected*512)
        self.assertEqual(neighbor,0);self.assertEqual(tile[15],8200)
        self.assertEqual(sum(v!=12 for v in tile),1)


if __name__=='__main__':unittest.main()
