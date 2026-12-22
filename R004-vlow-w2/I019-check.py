from pathlib import Path
import json,csv,datetime as dt
N=Path(__file__).resolve().parent
def read(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def ms(t):return int(dt.datetime.strptime('2026-'+t+'+0800','%Y-%m-%d %H:%M%z').timestamp()*1000)
old={(j['coin'],j['v']):j for j in read(N/'I016-results.csv')}
segments=read(N/'I016-segments.csv')
runs=read('output/i019/runs.csv');out=[]
assert len(runs)==15 and len(set((i['name'],i['variant']) for i in runs))==15
for j in runs:
 c,v=j['name'],j['variant'];d=Path('output/backtests')/j['run_id']
 r=json.loads((d/'backtest.report.json').read_text(encoding='utf8'));t=r['total']
 assert j['status']=='succeeded' and r['warmup_bars']==600 and not any(r['quality'][k] for k in ['errors','gaps','warmup_gaps'])
 assert j['market_sha256']==old[c,'B20']['market']
 ref=d.parent/old[c,v if v=='Q1N' else 'B20']['run']
 bars=int(v[1:]) if v.startswith('T') else 0
 assert r['params']==dict(json.loads((ref/'backtest.report.json').read_text(encoding='utf8'))['params'],budget_expiry_bars=bars)
 if not bars:
  for f in ['backtest.'+k+'.jsonl' for k in ['trade','rounds','equity']]:assert (ref/f).read_bytes()==(d/f).read_bytes(),(v,c,f)
 eq={e['time_ms']:e['total']['equity'] for e in map(json.loads,open(d/'backtest.equity.jsonl',encoding='utf8'))}
 assert len(eq)*60000==r['actual_end_ms']-r['actual_start_ms']
 fresh=sum(eq[ms(i['end'])]-eq[ms(i['start'])] for i in segments if i['coin']==c and i['v']=='B20' and i['new']=='True')
 count=0;deadline={}
 for l in open(d/'backtest.log.jsonl',encoding='utf8'):
  if not bars or not ('budget_risk_reference' in l or 'budget_expired' in l):continue
  x=json.loads(l);pos=x['position_id'];tm=x['tick_timestamp']
  if x['event']=='budget_risk_reference':
   assert x['data']['expires_at']==tm+bars*900000
   deadline[pos]=x['data']['expires_at']
  elif x['event']=='budget_expired':
   assert deadline.pop(pos)==tm
   count+=1
 a=dict(v=v,coin=c,net=t['net_pnl'],mark=t['unrealized_pnl'],dd=t['max_drawdown_rate']['rate']*100,new=fresh,worst=t['worst_round_net_pnl'],best=t['best_round_net_pnl'],wins=t['winning_rounds'],losses=t['losing_rounds'],expiry=count,run=j['run_id'],market=j['market_sha256'])
 out.append(a);print(v,c,*[round(a[k],3) for k in list(a)[2:-2]])
with open(N/'I019-results.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=out[0],lineterminator='\n');w.writeheader();w.writerows(out)
for v in ['B20','Q1N','T4','T8','T12']:
 print(v,*[round(sum(a[k] for a in out if a['v']==v),4) for k in ['net','mark','new','expiry']])
