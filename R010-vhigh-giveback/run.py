from pathlib import Path
import json,concurrent.futures,subprocess
b=Path('.tmp/experiments/r010')
b.mkdir(exist_ok=True,parents=True)
inputs=json.loads((Path(__file__).resolve().parent.parent/'R009-vhigh-mirror/inputs.json').read_bytes())['new']
jobs=[inputs[k] for k in sorted(inputs) if k.startswith('run-15m')]
assert len(jobs)==15
keys=json.loads(Path('strategy/builtin/vhigh_tail/params/默认.json').read_bytes())
def run(pair):
 (i,name),p=pair
 d=dict(p);d.update(strategy_name='r010_vhigh',research_version='VHigh-011')
 d['params']={k:d['params'][k] for k in keys}
 d['params']['giveback_mode']=i
 f=b/(name+'-'+d['market']['symbol']+'.json')
 f.write_text(json.dumps(d))
 dest=f.with_suffix('.result')
 if dest.exists():return
 r=subprocess.run(['bin/r010.exe','-config',str(f)],capture_output=True)
 if r.returncode:raise Exception(r.stdout.decode()[-300:],r.stderr[-150:])
 dest.write_bytes(r.stdout.splitlines()[-1])
with concurrent.futures.ThreadPoolExecutor(5) as pool:
 list(pool.map(run,[(a,p) for a in enumerate(['Base','Light','Heavy','Both']) for p in jobs]))
