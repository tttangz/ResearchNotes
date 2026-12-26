from pathlib import Path
import json,subprocess,concurrent.futures
n=Path(__file__).resolve().parent
b=Path('.tmp/experiments/r011')
params={k:x['value'] for k,x in json.loads(Path('strategy/builtin/vlow_tail/params/默认.json').read_bytes()).items()}
def run(pair):
 name,x=pair
 f=b/(name+'-'+x['market']['symbol']+'.json')
 f.write_text(json.dumps(dict(x,strategy_name=name,research_version='VLow-094',params=params)))
 dest=f.with_suffix('.result')
 if dest.exists():return
 r=subprocess.run(['bin/vlow094.exe','-config',str(f)],capture_output=True)
 if r.returncode:raise ValueError(r.stdout.decode()[-300:],r.stderr[-100:])
 dest.write_bytes(r.stdout.splitlines()[-1])
cfg=Path('config/backtest.local.json');orig=cfg.read_bytes()
try:
 cfg.write_text(json.dumps(dict(market_data_dir=str((b/'data').resolve()))))
 with concurrent.futures.ThreadPoolExecutor(5) as pool:
  list(pool.map(run,[(name,x) for name in ['vlow_tail','r011_vlow'] for x in json.loads((n/'inputs.json').read_bytes())]))
finally:cfg.write_bytes(orig)
