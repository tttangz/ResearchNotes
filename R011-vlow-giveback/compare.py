from pathlib import Path
import json,csv,hashlib,re,collections
n=Path(__file__).resolve().parent
b=Path('.tmp/experiments/r011')
def out(file,rows):
 with (n/(file+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
def path(f):return Path('output/backtests')/json.loads(f.read_bytes())['run_id']
import time,itertools
ref={r['symbol']:r['hash'] for r in csv.DictReader((n.parent/'R010-vhigh-giveback/runs.csv').open(encoding='utf-8-sig')) if r['mode']=='Heavy'}
runs=[['group','symbol','run_id','hash','net']]
summary=[['版本','净收益 U','最大权益回撤']]
params={k:x['value'] for k,x in json.loads(Path('strategy/builtin/vlow_tail/params/默认.json').read_bytes()).items()}
for name in ['vlow_tail','r011_vlow']:
 files=sorted(b.glob(name+'-*.result'))
 assert len(files)==15,name
 changes=collections.defaultdict(float);net=0
 for f in files:
  s=f.stem.split('-')[1];p=path(f)
  def read(k):return (p/('backtest.'+k)).read_bytes()
  d=json.loads(read('report.json'));t=d['total']
  assert d['git_commit'].startswith('be2a3ce') and d['processed_bars']==d['planned_bars'] and not any(d['quality'][k] for k in ['gaps','errors','warmup_gaps'])
  assert d['params']==params and d['strategy_name']==name and d['leverage']==10 and d['usdt_num']==100 and d['signal_interval']=='15m'
  h=hashlib.sha256();prev=0
  points=re.findall(rb'"time_ms":(\d+),"close":([^,]+),"total":\{[^\n]*?"net_pnl":([^,]+)',read('equity.jsonl'))
  assert len(points)==d['processed_bars']
  for ts,pr,val in points:
   h.update(ts+b','+pr+b'\n');v=float(val);changes[int(ts)]+=v-prev;prev=v
  assert h.hexdigest()==ref[s] and abs(prev-t['net_pnl'])<1e-6
  net+=t['net_pnl']
  runs.append([name,s,p.name,ref[s],t["net_pnl"]])
 eq=peak=1500;draw=0
 for ts,delta in sorted(changes.items()):
  eq+=delta;peak=max(peak,eq);draw=max(draw,100*(1-eq/peak))
 assert abs(eq-1500-net)<1e-6
 summary.append([name,net,draw]);print(summary[-1])
assert len(set(x[2] for x in runs[1:]))==30
out('summary',summary)
out('runs',runs)
