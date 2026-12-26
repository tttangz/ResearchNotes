from pathlib import Path
import json,csv,hashlib,re,collections
n=Path(__file__).resolve().parent
b=Path('.tmp/experiments/r010')
def out(file,rows):
 with (n/(file+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
def path(f):return Path('output/backtests')/json.loads(f.read_bytes())['run_id']
import time,itertools
ref={r['symbol']:r['hash'] for r in csv.DictReader((n/'runs.csv').open(encoding='utf-8-sig')) if r['mode']=='Heavy'}
runs=[['group','symbol','run_id','hash']]
summary=[['开始收紧档位','封顶档位','最大收紧幅度','组合净收益 U','最大权益回撤','标记']]
for a,z,pct in itertools.product([2,3,4],[5,6,7],[15,25,35]):
 name=f"G{a}{z}_{pct}"
 for _ in range(300):
  files=sorted(b.glob(name+'-*.result'))
  if len(files)==15:break
  time.sleep(1)
 assert len(files)==15,name
 changes=collections.defaultdict(float);net=0
 for f in files:
  s=f.stem.split('-')[1];p=path(f)
  def read(k):return (p/('backtest.'+k)).read_bytes()
  d=json.loads(read('report.json'));t=d['total']
  assert d['git_commit'].startswith('98497b9') and d['processed_bars']==d['planned_bars'] and not any(d['quality'][k] for k in ['gaps','errors','warmup_gaps'])
  assert [d['params'][k] for k in ('giveback_mode','tight_from','tight_to','tight_pct')]==[2,a,z,pct]
  if name=='G35_25':assert read('equity.jsonl')==(path(b/('Heavy-'+s+'.result'))/'backtest.equity.jsonl').read_bytes()
  h=hashlib.sha256();prev=0
  points=re.findall(rb'"time_ms":(\d+),"close":([^,]+),"total":\{[^\n]*?"net_pnl":([^,]+)',read('equity.jsonl'))
  assert len(points)==d['processed_bars']
  for ts,pr,val in points:
   h.update(ts+b','+pr+b'\n');v=float(val);changes[int(ts)]+=v-prev;prev=v
  assert h.hexdigest()==ref[s] and abs(prev-t['net_pnl'])<1e-6
  net+=t['net_pnl']
  runs.append([name,s,p.name,ref[s]])
 eq=peak=1500;draw=0
 for ts,delta in sorted(changes.items()):
  eq+=delta;peak=max(peak,eq);draw=max(draw,100*(1-eq/peak))
 assert abs(eq-1500-net)<1e-6
 summary.append([a,z,str(pct)+'%',round(net,4),f'{draw:.4f}%','Heavy 基准' if name=='G35_25' else ''])
 print(name,round(net,3),round(draw,4),flush=True)
assert len(set(x[2] for x in runs[1:]))==405
out('I002-summary',summary)
out('I002-runs',runs)
