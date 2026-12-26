from pathlib import Path
import itertools,json,concurrent.futures,subprocess
b=Path('.tmp/experiments/r010')
b.mkdir(exist_ok=True,parents=True)
prior=b.parent/'r009'
keys=json.loads(Path('strategy/builtin/vhigh_tail/params/默认.json').read_bytes())
def run(pair):
 (a,z,t),p=pair
 name=f"G{a}{z}_{t}"
 d=json.loads(p.read_bytes());d.update(strategy_name='r010_vhigh',research_version='VHigh-012')
 d['params']={k:d['params'][k] for k in keys}
 d['params'].update(giveback_mode=2,tight_from=a,tight_to=z,tight_pct=t)
 f=b/(name+'-'+d['market']['symbol']+'.json')
 f.write_text(json.dumps(d))
 dest=f.with_suffix('.result')
 if dest.exists():return
 r=subprocess.run(['bin/r010-012.exe','-config',str(f)],capture_output=True)
 if r.returncode:raise Exception(r.stdout.decode()[-300:],r.stderr[-150:])
 dest.write_bytes(r.stdout.splitlines()[-1])
cfg=Path('config/backtest.local.json')
orig=cfg.read_bytes()
try:
 cfg.write_text(json.dumps(dict(market_data_dir=str((prior/'data').resolve()))))
 with concurrent.futures.ThreadPoolExecutor(5) as pool:
  list(pool.map(run,[(a,p) for a in itertools.product([2,3,4],[5,6,7],[15,25,35]) for p in sorted(prior.glob('Free7-*.json'))]))
finally:cfg.write_bytes(orig)
