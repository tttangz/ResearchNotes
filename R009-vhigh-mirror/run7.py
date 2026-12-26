from pathlib import Path
import json, subprocess,concurrent.futures,sys
base=Path('.tmp/experiments/r009')
base.mkdir(parents=True,exist_ok=True)
if not (base/'new').exists():
 (base/'new').mkdir()
 for file,data in json.loads((Path(__file__).parent/'inputs.json').read_text())['new'].items():
  (base/'new'/file).write_text(json.dumps(data))
variants={name:dict(first_budget_enabled=0,disable_breakout=1,disable_cooling=2,profit_guard_enabled=0,restore_mode=i) for i,name in enumerate(['Base5','U5','Ut5','Uf5','R25','R35'])}
variants={'Free7':dict(variants['R25'],restore_mode=6)}
def run(pair):
 name,p=pair
 d=json.loads(p.read_text()); d.update(strategy_name='r009_vhigh',research_version='VHigh-009')
 d['params'].update(disable_platform=0,disable_breakout=0,disable_cooling=0)
 d['params'].update(variants[name])
 dest=base/(name+'-'+d['market']['symbol']+'.json')
 result=dest.with_suffix('.result')
 if result.exists():return
 dest.write_text(json.dumps(d))
 r=subprocess.run(['bin/r009-009.exe','-config',str(dest)],capture_output=True)
 if r.returncode:raise Exception((r.stdout[-400:],r.stderr[-200:]))
 result.write_bytes(r.stdout.splitlines()[-1])
with concurrent.futures.ThreadPoolExecutor(5) as pool:
 list(pool.map(run,[(name,p) for name in sys.argv[1:] for p in sorted((base/'new').glob('run-15m*.json'))]))
