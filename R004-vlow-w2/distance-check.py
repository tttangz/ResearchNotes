"""From research/vlow_tail after the distance batch."""
import json,csv
from pathlib import Path
from collections import Counter
p=Path(__file__).resolve().parent
def read(f):return list(csv.DictReader(f.open(encoding='utf8')))
def save(f,rows):
 with (p/f).open('w',newline='',encoding='utf8') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def path(i,k):return Path('output/backtests')/i/('backtest.'+k+('.json' if k=='report' else '.jsonl'))
def load(i,k):return [json.loads(l) for l in path(i,k).open(encoding='utf8')]
def equal(i,j):return all(path(i,k).read_bytes()==path(j,k).read_bytes() for k in ['trade','rounds','equity'])
old={(x['sample'],x['variant']):x['run_id'] for x in read(p/'results.csv')}
cfg=json.loads((p/'distance-template.json').read_bytes())
vs={x['name']:x['params'] for x in json.loads((p/'distance.json').read_bytes())['variants']}
rows=[];ref={}; init=[];moves=[]
runs=read(Path('output/distance/runs.csv'))
assert len(runs)==102
def key(x):return (x['tick_time'],x['extra']['reason_trace']['key'],x['usize'])
for r in runs:
 n,v,i=r['name'],r['variant'],r['run_id']
 rep=json.loads(path(i,'report').read_bytes());t=rep['total'];q=rep['quality']
 assert r['status']==rep['status']=='succeeded' and not(q['gaps'] or q['warmup_gaps'] or q['errors']) and rep['warmup_bars']==600 and rep['processed_bars']==rep['planned_bars']
 assert rep['params']==dict(cfg['params'],**vs[v]) and rep['usdt_num']==100 and rep['leverage']==10
 assert rep['git_commit']==r['commit']
 if v in ['D12','B16'] and (n,'A') in old:assert equal(i,old[n,'A' if v=='D12' else 'B16'])
 trades=load(i,'trade');rounds=load(i,'rounds')
 first=[trades[z['first_event_line']-1] for z in rounds]
 adds=[x for x in trades if x['action']=='open' and x['extra']['reason_trace']['phase']!='first']
 assert len(adds)==sum(z['open_count']-1 for z in rounds)
 if n=='INITfull':
  for x,z in zip(first,rounds):
   init.append(dict(variant=v,time=x['tick_time'],reason=z['entry_reason_key'],price=x['fill_price'],size=x['usize'],risk=x['usize']*(1-x['stop_loss']/.97*.9988/x['fill_price']),net=z['net_pnl'],adds=z['open_count']-1,id=i))
 ref[n,v]=(r,t,first,adds,trades)
 b,u,f,a,tr=ref[n,'D12'];assert b['market_sha256']==r['market_sha256']
 for target in ['D12']+(['G'+v[1:]] if v.startswith('F') else []):
  if target==v:continue
  br,bt,bf,ba,bs=ref[n,target];same=equal(i,br['run_id'])
  div=next(((x,y) for x,y in zip(bs,trades) if key(x)!=key(y)),(None,None))
  if div==(None,None) and len(bs)!=len(trades):
   m=min(len(bs),len(trades));div=(bs[m] if len(bs)>m else None,trades[m] if len(trades)>m else None)
  moves.append(dict(sample=n,base=target,test=v,identical=same,net_delta=t['net_pnl']-bt['net_pnl'],dd_delta=100*(t['max_drawdown_rate']['rate']-bt['max_drawdown_rate']['rate']),base_first_diff=key(div[0]) if div[0] else '',test_first_diff=key(div[1]) if div[1] else '',base_id=br['run_id'],test_id=i))
 def keys(xs):return set(map(key,xs))
 rows.append(dict(sample=n,variant=v,net=t['net_pnl'],dd=100*t['max_drawdown_rate']['rate'],max_dd=t['max_drawdown']['amount'],worst=t['worst_round_net_pnl'],first=len(first),adds=len(adds),orig_first_changed=len(keys(f)-keys(first)),orig_add_changed=len(keys(a)-keys(adds)),fees=t['fees'],unreal=t['unrealized_pnl'],nonpositive=t['first_nonpositive_ms'],warning='|'.join(q['warnings']),run_id=i,commit=r['commit'],market=r['market_sha256']))
save('distance-results.csv',rows);save('distance-pairs.csv',moves);save('distance-init.csv',init)
print(len(rows),set(x['warning'] for x in rows),set(x['nonpositive'] for x in rows))
for v in vs:
 for base in ['D12','G'+v[1:]]:
  d=[x for x in moves if x['base']==base and x['test']==v and not x['identical']]
  if d:print(v,base,[(x['sample'],round(x['net_delta'],2),round(x['dd_delta'],2)) for x in d])
print([(x['variant'],round(x['net'],2),round(x['dd'],2),x['first'],x['adds'],x['orig_first_changed'],x['orig_add_changed']) for x in rows if x['sample']=='INITfull'])
