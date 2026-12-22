"""Run from research/vlow_tail. Generate one batch plan per sample."""
from pathlib import Path
import csv,json,collections,sys
p=Path(__file__).resolve().parent
def read(f):return list(csv.DictReader(f.open(encoding='utf8')))
def save(f,rows):
 with (p/f).open('w',encoding='utf8',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def path(i,k):return Path('output/backtests')/i/('backtest.'+k+('.json' if k=='report' else '.jsonl'))
def load(i,k):return [json.loads(l) for l in path(i,k).open(encoding='utf8')]
def report(i):return json.loads(path(i,'report').read_bytes())
def key(z):return (z['position_id'],z['data']['tag'],z['data']['signal'])
def blocked(z):return z['data']['full']>z['data']['allowed']+1e-9
def batch(sample=None):
 if '--archive' not in sys.argv:
  return read(Path('output','audit' if sample is None else 'audit-'+sample,'runs.csv'))
 return [dict(name=x['sample'],variant=x['case'] or 'audit',run_id=x['run_id'],market_sha256=x['market_sha256'])
         for x in read(p/'I011-archive.csv')
         if (x['group']=='audit' if sample is None else x['group']=='pass' and x['sample']==sample)]
def collect():
 base={x['sample']:x for x in read(p/'I010-runs.csv') if x['variant']=='B20'}
 plans=json.loads((p/'audit.json').read_bytes())
 runs=batch();assert len(runs)==17
 allcases=[];refs=[]
 for r in runs:
  n=r['name'];i=r['run_id'];j=base[n]['run_id']
  assert r['market_sha256']==base[n]['market'] and report(i)['params']==dict(report(j)['params'],audit_w2=1,pass_minute=0)
  for k in ['trade','rounds','equity']:assert path(i,k).read_bytes()==path(j,k).read_bytes()
  q=[z for z in load(i,'log') if z.get('event')=='audit_candidate']
  seen=set();vs=[]
  for z in q:
   if not blocked(z) or key(z) in seen:continue
   seen.add(key(z));t=z['tick_timestamp'];assert t%60000==0
   name='w'+str(t//60000);v=plans['variants'][0]
   vs.append(dict(v,name=name,params=dict(v['params'],pass_minute=t//60000)))
   allcases.append(dict(sample=n,case=name,baseline=i,ms=t,position=z['position_id'],**z['data']))
  refs.append(dict(sample=n,original=j,baseline=i,market=r['market_sha256'],candidate_ticks=len(q),restricted_ticks=sum(map(blocked,q)),restricted=len(seen),all_signals=len(set(map(key,q))),rounds=len(load(i,'rounds'))))
  if vs:(p/('audit-'+n+'.json')).write_text(json.dumps(dict(plans,select=dict(ids=[n]),variants=vs),indent=2),encoding='utf8')
 save('audit-baselines.csv',refs);save('audit-cases.csv',allcases)
 print(len(allcases),collections.Counter(x['tag'] for x in allcases))
if __name__=='__main__':collect()
