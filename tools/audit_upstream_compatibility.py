"""Read-only, pinned upstream source capability audit; never a runtime PASS."""
import argparse
import hashlib
import json
from pathlib import Path


def body(text, signature):
    start=text.index(signature);opening=text.index('{',start);depth=1;pos=opening+1
    while depth:
        depth+=(text[pos]=='{')-(text[pos]=='}');pos+=1
    return text[start:pos]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--upstream-source',type=Path,required=True)
    parser.add_argument('--candidate',type=Path,required=True)
    parser.add_argument('--source-manifest',type=Path)
    args=parser.parse_args();manifest=json.loads((args.source_manifest or args.upstream_source/'source-manifest.json').read_text())
    source={};checks=[]
    def check(name,ok):checks.append({'check':name,'pass':bool(ok)})
    for row in manifest['sources']:
        payload=(args.upstream_source/row['path']).read_bytes()
        digest=hashlib.sha1(b'blob '+str(len(payload)).encode()+b'\0'+payload).hexdigest()
        if digest!=row['blob_sha']:raise ValueError('Upstream source changed: '+row['path'])
        source[row['path']]=payload.decode('utf-8')
    check('all pinned upstream source blobs match Git object identities',len(source)==21)
    intrinsics=source['usecode/intrinsics.cc'];actors=source['actors.cc']
    move=body(intrinsics,'USECODE_INTRINSIC(move_object)')
    check('native move_object supports separate destination map in coordinate element4','p.get_array_size() < 4 ? -1 : p.get_elem(3)' in move and 'obj->move(tile.tx, tile.ty, tile.tz, map)' in move)
    check('native move_object clears actor action and is not a pure schedule annotation','act->set_action(nullptr)' in move)
    schedules=body(intrinsics,'USECODE_INTRINSIC(set_new_schedules)')
    check('native schedule setter supports ordinary4 and optional3D fifth argument, no sixth map','parms[4]' in schedules and 'have_3d_positions' in schedules and 'parms[5]' not in schedules and 'actor->set_schedules' in schedules)
    changes=body(source['schedule.h'],'class Schedule_change')
    check('native duty records storeXYZ but no destination-map member','Tile_coord pos' in changes and 'map' not in changes)
    transition=body(actors,'void Actor::set_schedule_and_loc')
    check('native schedule transition has no target-map parameter','int delay)' in transition and 'target_map' not in transition)
    offscreen=body(actors,'bool Actor::teleport_offscreen_to_schedule')
    check('native offscreen schedule transport retains actor owner map','int mapnum = get_map_num()' in offscreen and 'move(dest.tx, dest.ty, dest.tz, mapnum)' in offscreen)
    actorio=source['actorio.cc'];gamewin=source['gamewin.cc']
    check('original-format actor new-game normalization forces map0','if (fix_first) {\n\t\tmap_num = 0;' in actorio)
    check('conventional patch initgame avoids original-format new-game flag','if (is_system_path_defined("<PATCH>") && U7exists(PATCH_INITGAME)) {\n\t\t\trestore_gamedat(PATCH_INITGAME);' in gamewin)
    check('native actor serialization writes actor map number','int map_num = get_map_num()' in actorio and 'nfile->write1(map_num)' in actorio)
    camera=body(gamewin,'void Game_window::set_camera_actor')
    check('native actor camera scrolls without selecting target map','set_scrolls(t)' in camera and 'set_map(' not in camera)
    view=body(intrinsics,'USECODE_INTRINSIC(view_tile)')
    check('native view_tile does not select destination map','set_map(' not in view and 'get_elem(3)' not in view)
    dungeon=body(source['objs/chunks.cc'],'void Map_chunk::setup_dungeon_levels')
    check('upstream dungeon receiver uses active map rather than chunk owner','Game_map* gmap = gwin->get_map()' in dungeon)
    nearby=body(intrinsics,'USECODE_INTRINSIC(find_nearby)')
    check('native nearby intrinsic forwards only four arguments','find_nearby(parms[0], parms[1], parms[2], parms[3])' in nearby and 'parms[4]' not in nearby)
    check('native nearby object origin still reaches active-map backend','obj->find_nearby(vec' in source['usecode/ucinternal.cc'] and 'Game_map*      gmap    = gwin->get_map()' in source['objs/find_nearby.h'])
    restore=body(source['gamedat.cc'],'void Game_window::restore_gamedat(const char* fname')
    check('native identity guard permits wildcard and user override',"id[0] != '*'" in restore and 'Open anyway?' in restore)
    check('upstream has no current restoration supplemental metadata protocol',not any(name in '\n'.join(source.values()) for name in ['sirpart.dat','sirnpc.map','sirsch.map','sirsched.dat']))
    check('native saved-position helper already records a map','saved_map = gwin->get_map()->get_num()' in body(intrinsics,'USECODE_INTRINSIC(save_pos)'))
    candidate=json.loads((args.candidate/'candidate-manifest.json').read_text())
    check('preserved candidate resources still match their manifest',all(hashlib.sha256((args.candidate/'patch'/n).read_bytes()).hexdigest()==h for n,h in candidate['output_sha256'].items()))
    result={'scope':'Pinned source capability audit only; unmodified upstream runtime NOT TESTED',
        'pass':all(r['pass'] for r in checks),'checks':checks,'upstream_commit':manifest.get('commit') or manifest['upstream_commit'],
        'sources':manifest['sources'],'candidate_manifest_sha256':hashlib.sha256((args.candidate/'candidate-manifest.json').read_bytes()).hexdigest(),
        'official_runtime_status':'NOT_TESTED','official_minimum_release_status':'NOT_YET_CERTIFIED'}
    print(json.dumps(result,indent=2));return int(not result['pass'])


if __name__=='__main__':raise SystemExit(main())
