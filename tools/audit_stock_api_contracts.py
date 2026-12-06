"""Check required native API contracts in pinned official source; not runtime acceptance."""
import argparse
import hashlib
import json
import re
from pathlib import Path


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--official-source',type=Path,required=True)
    p.add_argument('--baseline-source',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args()
    paths=('usecode/intrinsics.cc','gamewin.cc','actors.cc','actorio.cc','gamemgr/modmgr.cc','gamedat.cc')
    source={name:(a.official_source/name).read_text() for name in paths}
    baseline=(a.baseline_source/'usecode/intrinsics.cc').read_text()
    def function(text,name):
        return text.split('USECODE_INTRINSIC('+name+')',1)[1].split('\n}',1)[0]+'\n}'
    def normalized(text):
        text=re.sub(r'/\*.*?\*/|//[^\n]*','',text,flags=re.S)
        text=text.replace('ignore_unused_variable_warning(num_parms);','')
        return re.sub(r'\s+','',text)
    intrinsics=source['usecode/intrinsics.cc']
    checks=[]
    def check(name,passed):checks.append({'check':name,'pass':bool(passed)})
    move=function(intrinsics,'move_object')
    check('native move_object reads fourth map element and selects Avatar view map',
          'p.get_elem(3).get_int_value()' in move and 'gwin->set_map(map)' in move)
    check('native move_object action clearing and egg testing remain explicit',
          'act->set_action(nullptr)' in move and 'Map_chunk::try_all_eggs' in move)
    check('low-level update_last_created places on coordinate element4 map',
          'arr.get_elem(3).get_int_value()' in function(intrinsics,'update_last_created'))
    check('set_last_created removes object before placement',
          'remove_this' in function(intrinsics,'set_last_created'))
    check('native set_camera retains cached scene activation',
          'activate_cached' in function(intrinsics,'set_camera'))
    check('ordinary native run_schedule activates current clock duty',
          'actor->update_schedule(gclock->get_hour() / 3)' in function(intrinsics,'run_schedule'))
    check('ordinary nearby query uses original four arguments',
          'find_nearby(parms[0], parms[1], parms[2], parms[3])' in function(intrinsics,'find_nearby'))
    check('native creation delegates coordinate placement including map',
          'UI_update_last_created(1, &parms[1])' in function(intrinsics,'create_new_object2'))
    check('native actor reader distinguishes original-first-load from Exult map field',
          'int map_num = nfile->read1();' in source['actorio.cc']
          and 'if (fix_first)' in source['actorio.cc'] and 'gwin->get_map(map_num)' in source['actorio.cc'])
    mod=source['gamemgr/modmgr.cc']
    check('official mod resource macro resolves to installed data directory',
          'ReplaceMacro(patchdir, mod_path_macro, data_directory)' in mod)
    check('official mod writable macros resolve to separate save directory',
          all('ReplaceMacro('+name+', mod_path_macro, savedata_directory)' in mod
              for name in ('gamedatdir','savedir')))
    check('official native mod save namespace nests under configured base save path',
          'const string mods_save_dir("<" + path_prefix + "_SAVEGAME>/mods")' in mod
          and 'const string savedata_directory(mods_save_dir + "/" + mod_title)' in mod)
    restore=source['gamedat.cc'].split('void Game_window::restore_gamedat(const char* fname',1)[1].split('// Check for a ZIP file first',1)[0]
    check('official restore compares archive identity with base static initgame identity',
          'get_game_identity(INITGAME, Game::get_gametitle())' in restore)
    check('official mismatch prompt precedes extraction and allows user choice',
          'Yesno_gump::ask' in restore and 'Open anyway?' in restore)
    def schedule_clock(text):
        return text.split('void Game_window::schedule_npcs(',1)[1].split('\n}',1)[0]
    check('official clock scheduler preserves Wait rather than activating future duty',
          'npc->get_schedule_type() != Schedule::wait' in schedule_clock(source['gamewin.cc']))
    check('baseline and official native clock schedule bodies agree',
          normalized(schedule_clock(source['gamewin.cc']))==normalized(schedule_clock((a.baseline_source/'gamewin.cc').read_text())))
    for name in ('find_schedule_change','find_schedule_at_time'):
        def duty_lookup(text):
            return text.split('Npc_actor::'+name+'(',1)[1].split('\n}',1)[0]
        check('official '+name+' excludes party and dead actors',
              'party_id >= 0 || is_dead()' in duty_lookup(source['actors.cc']))
        check('baseline '+name+' also excludes party and dead actors',
              'party_id >= 0 || is_dead()' in duty_lookup((a.baseline_source/'actors.cc').read_text()))
    same=[]
    for name in ('get_map_num','get_object_position','set_last_created','update_last_created','run_schedule','find_nearby'):
        identical=normalized(function(intrinsics,name))==normalized(function(baseline,name))
        same.append({'intrinsic':name,'normalized_body_equal':identical})
        check(name+' baseline/official behavior body equal excluding formatting/unused warning',identical)
    report={'scope':__doc__,'official_ref':'exult/exult@cacb4f584901dab59ff288c750d3622d3378435b (v1.12.1)',
            'source_sha256':{name:hashlib.sha256((a.official_source/name).read_bytes()).hexdigest() for name in paths},
            'checks':checks,'normalized_comparisons':same,
            'known_host_differences':['Baseline set_camera additionally closes gumps; tested original scenes already close conversation before camera selection.',
                'Baseline set_new_schedules adds malformed-input validation; original valid four-argument assignments do not depend on it.',
                'Baseline create_new_object2 accepts optional frame; generated restoration uses original two-argument form.',
                'Official1.12.1 duty lookup returns array indices; baseline uses vector element pointers. Both retain explicit party/dead exclusions; full function-body identity is not asserted.'],
            'official_executable_acceptance':'PENDING owner manual gate','pass':all(c['pass'] for c in checks)}
    a.output.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'checks':len(checks),'pass':report['pass']}))
    return int(not report['pass'])


if __name__=='__main__':raise SystemExit(main())
