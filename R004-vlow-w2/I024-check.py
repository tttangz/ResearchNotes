from pathlib import Path
import csv,json,itertools
N=Path(__file__).resolve().parent
def read(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def report(d):return json.loads((d/'backtest.report.json').read_text(encoding='utf8'))
def compare(a,b,k):
 f=f'backtest.{k}.jsonl'
 if k in ('equity','rounds'):
  data=(a/f).read_bytes()
  assert data==(b/f).read_bytes(),(a,b,k)
  return len(data.splitlines())
 with open(a/f,encoding='utf8') as x, open(b/f,encoding='utf8') as y:
  count=0
  for u,v in itertools.zip_longest(x,y):
   l,r=json.loads(u),json.loads(v)
   count+=1
   for key in (['strategy_name'] if k=='trade' else ['run_id','log_timestamp','strategy_name']):
    l.pop(key,None);r.pop(key,None)
   if k=='snapshot':l['state']['round'].pop('tail_filled',None)
   assert l==r,(a,b,k,count,[z for z in l if l[z]!=r.get(z)])
  return count
old=read(N/'I021-results.csv')
rows=[]
for g in ['recent','continuous','history']:
 for j in read(f'output/i024-{g}/runs.csv'):
  c=j['name']
  ref,=[x for x in old if x['group']==g and x['sample']==c]
  assert j['status']=='succeeded' and j['market_sha256']==ref['market']
  a=Path('../research/vlow_tail/output/backtests')/ref['Q1W_id']
  b=Path('output/backtests')/j['run_id']
  x,y=report(a),report(b)
  assert y['total']==x['total'] and y['quality']==x['quality'] and y['warmup_bars']==x['warmup_bars'],(g,c,x['total']['net_pnl'],y['total']['net_pnl'])
  assert all(x['params'][k]==v for k,v in y['params'].items())
  assert x['params']['release_on_new_low_signal']==4
  counts={k:compare(a,b,k) for k in ['trade','rounds','equity','snapshot']}
  rows.append(dict(group=g,sample=c,master=j['run_id'],reference=ref['Q1W_id'],commit=j['commit'],market=ref['market'],net=y['total']['net_pnl'],quality=j['quality'],**counts))
assert len(rows)==len(old)==22
print(len(rows),{k:sum(r[k] for r in rows) for k in counts})
with open(N/'I024-verified.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
