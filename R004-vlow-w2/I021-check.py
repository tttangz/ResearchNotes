from pathlib import Path
import csv,json
N=Path(__file__).resolve().parent
def read(f):return list(csv.DictReader(open(f,encoding='utf-8-sig')))
rows=[];common={};vs=['B20','Q1N','Q1W']
for g,count in [('recent',2),('continuous',3),('history',17)]:
 runs=read(f'output/i021-{g}/runs.csv');assert len(runs)==count*3
 if g=='history':
  old={(r['sample'],v):(float(r[v]),r['market']) for v,k in [('B20',12),('Q1N',13)] for r in read(N/f'I0{k}-results.csv')}
 else:
  old={(r['coin'],r['v']):(float(r['net']),r['market']) for r in read(N/('I020-results.csv' if g=='recent' else 'I019-results.csv'))}
 group=[]
 for c in dict.fromkeys(j['name'] for j in runs):
  a=dict(group=g,sample=c);market=old[c,'B20'][1]
  for v in vs:
   j,=[z for z in runs if z['name']==c and z['variant']==v]
   d=Path('output/backtests')/j['run_id'];r=json.loads((d/'backtest.report.json').read_text(encoding='utf8'));t=r['total']
   assert j['status']=='succeeded' and j['market_sha256']==market and not any(r['quality'][k] for k in ['errors','gaps','warmup_gaps']),(c,v,r['quality'])
   p=r['params'].copy();assert p.pop('release_on_new_low_signal')==vs.index(v)*2 and common.setdefault('p',p)==p and p['budget_expiry_bars']==0
   if v!='Q1W':assert abs(old[c,v][0]-t['net_pnl'])<1e-7 and old[c,v][1]==market,(c,v)
   rel=[json.loads(l)['data']['source'] for l in open(d/'backtest.log.jsonl',encoding='utf8') if 'budget_released' in l]
   if v=='Q1W':assert not set(rel)-{'breakout_add'}
   a[v]=t['net_pnl'];a[v+'_dd']=100*t['max_drawdown_rate']['rate'];a[v+'_mark']=t['unrealized_pnl'];a[v+'_release']=len(rel);a[v+'_id']=j['run_id']
  a.update(delta=a['Q1W']-a['Q1N'],dd=a['Q1W_dd']-a['Q1N_dd'],market=market)
  group.append(a);rows.append(a)
  if abs(a['delta'])>1e-7 or c=='INITfull' or g!='history':print(c,*[round(a[k],3) for k in vs+['delta']+[v+'_dd' for v in vs]])
 print(g,[round(sum(a[k] for a in group),4) for k in vs+['delta']+[v+'_mark' for v in vs]],[(sum(a[k]>1e-7 for a in group),sum(a[k]<-1e-7 for a in group)) for k in ('delta','dd')])
with open(N/'I021-results.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
