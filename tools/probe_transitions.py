"""Native source checks after teleport setup, using the existing DWD CLI driver."""
import argparse,json,pathlib,sys,time,zipfile

def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--engine-source',type=pathlib.Path,required=True)
 parser.add_argument('--checkpoint',type=pathlib.Path,required=True)
 parser.add_argument('--cases',type=pathlib.Path,required=True)
 parser.add_argument('--run',required=True)
 args=parser.parse_args()
 if not (args.checkpoint.parent.parent/'.exult-test-run').is_file():raise ValueError('checkpoint must originate from a marked disposable CLI run')
 sys.path.insert(0,str(args.engine_source/'tools/test_cli'))
 from driver import Driver
 cases=json.loads(args.cases.read_text(encoding='utf-8'))['cases']
 with zipfile.ZipFile(args.checkpoint) as archive:npc=archive.read('npc.dat')
 expected_load={'x':(npc[10]%12)*256+npc[4],'y':(npc[10]//12)*256+npc[5],'z':npc[13]>>4,'map':npc[11]}
 slot=int(args.checkpoint.stem[5:7]);driver=Driver();records=[]
 try:
  driver.init({'game':'si','run':args.run,'checkpoint':str(args.checkpoint.resolve())})
  end=time.monotonic()+35
  while time.monotonic()<end:
   state=driver.state()
   if state['input_owner']=='acknowledgement':driver.execute({'cmd':'continue'})
   elif state['si_first_scene'] and not state['dont_move'] and state['input_owner']=='gameplay':break
   else:time.sleep(.05)
  for case in cases:
   driver.execute({'cmd':'load','slot':slot});driver.execute({'cmd':'wait','until':expected_load,'timeout':10})
   x,y,z=case['setup'];setup=driver.execute({'cmd':'teleport','x':x,'y':y,'z':z,'map':case['map']})
   x,y,z=case['source'];path=driver.execute({'cmd':'path_query','x':x,'y':y,'z':z})
   record={'id':case['id'],'setup':setup,'path':path,'states':[]};records.append(record)
   if path['found']:
    driver.execute({'cmd':'move_to','x':x,'y':y,'z':z,'timeout':6})
    end=time.monotonic()+8
    while time.monotonic()<end:
     state=driver.state();record['states'].append(state)
     if state['input_owner']=='acknowledgement':driver.execute({'cmd':'continue'})
     elif state['input_owner']!='gameplay':break
     elif all(state[k]==v for k,v in zip(('x','y','z'),case['expected'])) and state['map']==case['map']:break
     time.sleep(.05)
   state=driver.state();record['actual']={k:state[k] for k in ['x','y','z','map','input_owner']}
   passed=path['found'] and all(state[k]==v for k,v in zip(('x','y','z'),case['expected'])) and state['map']==case['map'] and state['input_owner']=='gameplay'
   driver.assertions+=1;record['pass']=bool(passed)
   if not passed:driver.failures+=1
   print(json.dumps({'id':case['id'],'pass':bool(passed),'actual':record['actual']}),flush=True)
  driver.execute({'cmd':'exit'})
 except Exception as exc:
  driver.failures+=1;records.append({'error':type(exc).__name__,'detail':str(exc)});raise
 finally:
  result=driver.close()
  if driver.run:(driver.run/'source-probes.json').write_text(json.dumps({'records':records,'result':result},indent=2))
  print(json.dumps({'result':result}),flush=True)
 return 0 if result['result']=='PASS' else 1
if __name__=='__main__':sys.exit(main())
