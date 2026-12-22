from pathlib import Path
import csv,json,collections
n=Path(__file__).resolve().parent
def rows(f):return list(csv.DictReader(open(f,encoding='utf-8-sig')))
orig={x['sample']:x for x in rows(n/'I012-results.csv')}
aud=rows(n/'audit-evaluated.csv')
out=[]
for v in rows('output/i012-qa/runs.csv'):
 name=v['name']
 a,b=[Path('output/backtests')/i for i in [orig[name]['b_id'],v['run_id']]]
 for k in ['trade','rounds','equity']:
  f='backtest.'+k+'.jsonl'
  assert (a/f).read_bytes()==(b/f).read_bytes()
 def key(t):return (int(t['position_id'].split('-')[0]),t['tick_timestamp'])
 candidates={key(l):l['data'] for s in open(b/'backtest.log.jsonl',encoding='utf8') if '"audit_candidate"' in s for l in [json.loads(s)]}
 fills={key(t):t['extra']['reason_trace']['key'] for t in map(json.loads,open(b/'backtest.trade.jsonl',encoding='utf8')) if t['action']=='open'}
 for x in aud:
  if x['sample']!=name or x['kind']!='skip' or x['later_fill']!='False':continue
  k=int(x['position'].split('-')[0]),int(x['ms'])
  c=candidates.get(k)
  match=c and x['tag']==c['tag'] and int(x['signal'])==c['signal']
  flag='other'
  if match and not c['allowed'] and c['full']>0:flag='blocked'
  elif fills.get(k)==x['tag']:flag='filled'
  group='open' if x['both_closed']!='True' else 'loss' if float(x['delta'])<0 else 'good' if x['good']=='True' else 'other_gain'
  out.append(dict(sample=name,time=x['time'],tag=x['tag'],group=group,status=flag,case=x['case'],run_id=v['run_id']))
assert len(out)==101
for group in ['loss','good','other_gain','open','all']:
 print(group,collections.Counter(z['status'] for z in out if group=='all' or z['group']==group))
with open(n/'I012-blocks.csv','w',encoding='utf8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=out[0],lineterminator='\n');w.writeheader();w.writerows(out)
