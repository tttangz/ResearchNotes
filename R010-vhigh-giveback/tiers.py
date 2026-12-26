from pathlib import Path
import json,csv,collections
n=Path(__file__).resolve().parent
b=Path('.tmp/experiments/r010')
rows=[]
for f in sorted(b.glob('Heavy-*.result')):
 def path(m):return Path('output/backtests')/json.loads(f.with_name(f.name.replace('Heavy',m)).read_bytes())['run_id']
 def data(m,k):return map(json.loads,(path(m)/('backtest.'+k+'.jsonl')).open(encoding='utf8'))
 def trades(m):
  t=collections.defaultdict(list)
  for x in data(m,'trade'):t[x['position_id']].append((x['tick_timestamp'],x['bsize'],x['extra']['reason_trace']['key']))
  return t
 a,z=trades('Base'),trades('Heavy')
 old={x['position_id']:x['net_pnl'] for x in data('Base','rounds')}
 times={}
 for x in data('Heavy','rounds'):
  k=x['position_id'];delta=x['net_pnl']-old[k]
  if abs(delta)<1e-6:continue
  i=next(i for i,(u,v) in enumerate(zip(a[k],z[k])) if u!=v)
  t=min(a[k][i][0],z[k][i][0]);times[k]=(t,delta)
 if not times:continue
 prev={}
 for x in data('Heavy','snapshot'):
  q=x['positions']['short'];k=q['position_id']
  if k in times and x['tick_timestamp']<times[k][0]:prev[k]=(x['tick_timestamp'],q['filled_steps'])
 for k,(t,d) in times.items():
  ts,v=prev[k];assert not any(ts<=u[0]<t for u in a[k]),(k,ts,t);rows.append([f.stem,k,t,ts,v,d]);print(f.stem,round(v,3),t-ts,round(d,3))
assert len(rows)==17
with (n/'tiers.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow('symbol position first_diff_ms prior_snapshot_ms steps delta'.split());w.writerows(rows)
