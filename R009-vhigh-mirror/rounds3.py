from pathlib import Path
import json,csv,collections,datetime
n=Path(__file__).parent
b=Path('.tmp/experiments/r009')
def time(t):return datetime.datetime.fromtimestamp(t/1000+28800,datetime.timezone.utc).strftime('%m-%d %H:%M')
def load(name,s):
 p=Path('output/backtests')/json.loads((b/f'{name}-{s}.result').read_text())['run_id']
 tr=list(map(json.loads,(p/'backtest.trade.jsonl').open(encoding='utf8')))
 return {r['open_ms']:(r['net_pnl'],tr[r['first_event_line']-1:r['last_event_line']]) for r in map(json.loads,(p/'backtest.rounds.jsonl').open(encoding='utf8'))}
rows=[]
for f in sorted(b.glob('A3-*.result')):
 s=f.stem[3:];a,c,d=[load(k,s) for k in ['A3','C3','C4']]
 assert a.keys()==c.keys()==d.keys()
 print(s,round(sum(c[t][0]-a[t][0] for t in a),2),round(sum(d[t][0]-c[t][0] for t in a),2))
 for t in a:
  aa,cc,dd=[x[t][0] for x in [a,c,d]]
  def events(x):return {(e['tick_timestamp'],e['extra']['reason_trace']['key']):e['bsize'] for e in x[t][1]}
  x,y=events(a),events(c)
  delta=[f'{time(i)} {key} {x.get((i,key),0):.4f}→{y.get((i,key),0):.4f}' for i,key in sorted(x.keys()|y.keys()) if abs(x.get((i,key),0)-y.get((i,key),0))>1e-8]
  rows.append([s,time(t-60000),aa,cc,dd,cc-aa,dd-cc,' | '.join(delta)])
for r in sorted(rows,key=lambda x:x[5]):
 if abs(r[5])>4 or abs(r[6])>.001:print(r[:2],*[round(x,2) for x in r[2:7]],r[-1][:110])
print(sum(r[5]>1e-6 for r in rows),sum(r[5]<-1e-6 for r in rows))
with (n/'I003-rounds.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['币种','开仓分钟 UTC+8','A','C独占','C并行','独占比A','并行比独占','A→C独占成交数量']);w.writerows(rows)
