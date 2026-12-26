from pathlib import Path
import json, subprocess,concurrent.futures,sys
base=Path('.tmp/experiments/r009')
base.mkdir(parents=True,exist_ok=True)
if not (base/'new').exists():
 (base/'new').mkdir()
 for file,data in json.loads((Path(__file__).parent/'inputs.json').read_text())['new'].items():
  (base/'new'/file).write_text(json.dumps(data))
variants=dict(full={},old=dict(first_budget_enabled=0,disable_platform=1,disable_cooling=1,profit_guard_enabled=0),no05=dict(first_budget_enabled=0),no67=dict(disable_platform=1),no07=dict(disable_breakout=1),no09=dict(disable_cooling=1),no10=dict(profit_guard_enabled=0),first30=dict(first_budget_ratio=.3),first40=dict(first_budget_ratio=.4),cool15=dict(small_tail_cooling_risk_ratio=.15),cool20=dict(small_tail_cooling_risk_ratio=.2))
# I002 仅保留平台限制、统一浮盈口径。0 表示绕过退热预算判断。
for c in [0,8,15,20]:
 for g in [0,1]:
  variants[f'c{c}g{g}']=dict(first_budget_enabled=0,disable_breakout=1,disable_cooling=int(c==0),small_tail_cooling_risk_ratio=(c or 8)/100,profit_guard_enabled=g)
def run(pair):
 name,p=pair
 d=json.loads(p.read_text()); d.update(strategy_name='r009_vhigh',research_version='VHigh-005')
 d['params'].update(disable_platform=0,disable_breakout=0,disable_cooling=0)
 d['params'].update(variants[name])
 dest=base/(name+'-'+d['market']['symbol']+'.json')
 result=dest.with_suffix('.result')
 if result.exists():return
 dest.write_text(json.dumps(d))
 r=subprocess.run(['bin/r009.exe','-config',str(dest)],capture_output=True)
 if r.returncode:raise Exception((r.stdout[-400:],r.stderr[-200:]))
 result.write_bytes(r.stdout.splitlines()[-1])
with concurrent.futures.ThreadPoolExecutor(5) as pool:
 list(pool.map(run,[(name,p) for name in sys.argv[1:] for p in sorted((base/'new').glob('run-15m*.json'))]))
