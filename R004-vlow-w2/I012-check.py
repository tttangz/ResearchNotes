from pathlib import Path
import csv,json,datetime as dt,collections
N=Path(__file__).resolve().parent
def read(f):return list(csv.DictReader(open(f,encoding='utf-8-sig')))
def save(f,rows):
 with open(N/f,'w',encoding='utf8',newline='') as fp:
  w=csv.DictWriter(fp,fieldnames=rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
def stamp(t):return dt.datetime.fromtimestamp(t/1000,dt.timezone(dt.timedelta(hours=8))).strftime('%m-%d %H:%M')
def lines(d,k):return [json.loads(l) for l in open(d/f'backtest.{k}.jsonl',encoding='utf8') if k!='log' or 'budget_released' in l or 'budget_risk_reference' in l]
runs=read('output/i012/runs.csv')
assert len(runs)==34
base={x['sample']:x for x in read(N/'I010-runs.csv') if x['variant']=='B20'}
out=[];events=[];diff=[];counts=collections.Counter()
for n,z in base.items():
 a,b=[x for x in runs if x['name']==n]
 assert a['variant']=='B20' and b['variant']=='Q1'
 assert a['market_sha256']==b['market_sha256']==z['market']
 da,db=[Path('output/backtests')/x['run_id'] for x in (a,b)]
 ra,rb=[json.loads((d/'backtest.report.json').read_text(encoding='utf8')) for d in (da,db)]
 assert {**ra['params'],'release_on_new_low_signal':1}==rb['params'] and ra['params']['release_on_new_low_signal']==0
 x,y=ra['total'],rb['total']
 net=lambda t:t['net_pnl']
 dd=lambda t:t['max_drawdown_rate']['rate']*100
 assert abs(net(x)-float(z['net']))<1e-7 and abs(dd(x)-float(z['dd']))<1e-7,n
 e=lines(db,'log')
 releases=[l for l in e if l['event']=='budget_released']
 for l in releases:events.append(dict(sample=n,time=stamp(l['tick_timestamp']),pos=l['position_id'],**l['data']))
 ta,tb=lines(da,'trade'),lines(db,'trade')
 # 从解除到下一次风险前，按同一轮查首笔实际加仓，不能等同于相对基准新增。
 for idx,event in enumerate(e):
  if event['event']!='budget_released':continue
  end=e[idx+1]['tick_timestamp'] if idx+1<len(e) else float('inf')
  adds=[t for t in tb if t['position_id']==event['position_id'] and t['action']=='open' and event['tick_timestamp']<=t['tick_timestamp']<end]
  counts[event['data']['source'],adds[0]['extra']['reason_trace']['key'] if adds else '-']+=1
 def byround(d):return {j['open_ms']:j for j in lines(d,'rounds')}
 u,v=byround(da),byround(db)
 for k in sorted(u.keys()|v.keys()):
  i,j=u.get(k,{}),v.get(k,{})
  delta=j.get('net_pnl',0)-i.get('net_pnl',0)
  if abs(delta)<1e-7:continue
  side=[t for t in tb if t['position_id']==j.get('position_id')]
  left=[t for t in ta if t['position_id']==i.get('position_id')]
  key=lambda t:tuple(t.get(q) for q in ('tick_timestamp','action','bsize','fill_price','stop_loss'))
  extra=next((t for t in side if key(t) not in {key(z) for z in left}),None)
  rel=[l for l in releases if l['position_id']==j.get('position_id') and extra and l['tick_timestamp']<=extra['tick_timestamp']]
  diff.append(dict(sample=n,opened=stamp(k),base=i.get('net_pnl'),test=j.get('net_pnl'),delta=delta,release=stamp(rel[-1]['tick_timestamp']) if rel else '',source=rel[-1]['data']['source'] if rel else '',first_change=extra['tick_time'] if extra else '',reason=extra['extra']['reason_trace']['key'] if extra else ''))
 row=dict(group=a['group'],sample=n,B20=net(x),Q1=net(y),delta=net(y)-net(x),float_delta=y['unrealized_pnl']-x['unrealized_pnl'],a_dd=dd(x),b_dd=dd(y),dd=dd(y)-dd(x),releases=len(releases),rearmed=sum(bool(l['data'].get('rearmed')) for l in e),adds=sum(t['action']=='open' for t in tb)-sum(t['action']=='open' for t in ta),trades_changed=ta!=tb,a_id=a['run_id'],b_id=b['run_id'],market=z['market'],commit=a['commit'])
 out.append(row)
 print(n,*[round(row[k],2) for k in 'B20 Q1 delta float_delta a_dd b_dd releases rearmed adds'.split()])
save('I012-results.csv',out);save('I012-events.csv',events);save('I012-rounds.csv',diff)
print(collections.Counter(x['source'] for x in events),sum(x['risk_low']==None for x in events))
print({k:sum(x[k] for x in out) for k in 'B20 Q1 delta float_delta releases rearmed trades_changed'.split()})
for d in sorted(diff,key=lambda x:-abs(x['delta']))[:9]:print(d['sample'],d['opened'],round(d['delta'],2),d['source'],d['reason'])
print(counts)
