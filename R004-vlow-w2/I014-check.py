from pathlib import Path
import csv,json,datetime as dt,collections
N=Path(__file__).resolve().parent
def read(f):return list(csv.DictReader(open(f,encoding='utf-8-sig')))
def save(f,rows):
 with open(N/f,'w',encoding='utf8',newline='') as fp:
  w=csv.DictWriter(fp,fieldnames=rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
def stamp(t):return dt.datetime.fromtimestamp(t/1000,dt.timezone(dt.timedelta(hours=8))).strftime('%m-%d %H:%M')
def lines(d,k):return [json.loads(l) for l in open(d/f'backtest.{k}.jsonl',encoding='utf8') if k!='log' or 'budget_released' in l or 'budget_risk_reference' in l]
runs=read('output/i014/runs.csv')
assert len(runs)==34
base={x['sample']:x for x in read(N/'I013-results.csv')}
out=[];events=[];diff=[];counts=collections.Counter()
for n,z in base.items():
 a,b=[x for x in runs if x['name']==n]
 assert a['variant']=='Q1N' and b['variant']=='Q1N-S'
 assert a['market_sha256']==b['market_sha256']==z['market']
 da,db=[Path('output/backtests')/x['run_id'] for x in (a,b)]
 ra,rb=[json.loads((d/'backtest.report.json').read_text(encoding='utf8')) for d in (da,db)]
 assert {**ra['params'],'scale_normal_add':1}==rb['params'] and ra['params']['scale_normal_add']==0
 x,y=ra['total'],rb['total']
 net=lambda t:t['net_pnl']
 dd=lambda t:t['max_drawdown_rate']['rate']*100
 assert abs(net(x)-float(z['Q1N']))<1e-7 and abs(dd(x)-float(z['b_dd']))<1e-7,n
 old=Path('output/backtests')/z['b_id']
 for file in ('trade','equity','rounds'):
  f='backtest.'+file+'.jsonl'
  assert (old/f).read_bytes()==(da/f).read_bytes(),(n,file)

 ta,tb=lines(da,'trade'),lines(db,'trade')
 ar,br=lines(da,'rounds'),lines(db,'rounds')
 u,v=[{j['open_ms']:j for j in l} for l in (ar,br)]
 trim=[json.loads(l) for l in open(db/'backtest.log.jsonl',encoding='utf8') if '"ordinary_budget_trim"' in l]
 tags=collections.defaultdict(list)
 for l in trim:
  data=l['data']
  t=next((t for t in tb if t['tick_timestamp']==l['tick_timestamp'] and t['action']=='open' and t['extra']['reason_trace']['key']==data['tag']),None)
  if not t:continue
  k=next(z['open_ms'] for z in br if z['position_id']==t['position_id'])
  tags[k].append(data['tag'])
  events.append(dict(sample=n,opened=stamp(k),time=stamp(t['tick_timestamp']),tag=data['tag'],planned=data['planned'],limit=data['steps'],margin=t['planned_margin'],price=t['fill_price']))
 for k in sorted(u.keys()|v.keys()):
  i,j=u.get(k,{}),v.get(k,{})
  delta=j.get('net_pnl',0)-i.get('net_pnl',0)
  if abs(delta)<1e-7 and not tags.get(k):continue
  diff.append(dict(sample=n,opened=stamp(k),base=i.get('net_pnl'),test=j.get('net_pnl'),delta=delta,first=tags[k][0] if tags[k] else '-',trims=len(tags[k]),test_open=j.get('status')=='open',float_delta=j.get('unrealized_pnl',0)-i.get('unrealized_pnl',0)))
 row=dict(group=a['group'],sample=n,Q1N=net(x),Q1NS=net(y),delta=net(y)-net(x),float_delta=y['unrealized_pnl']-x['unrealized_pnl'],a_dd=dd(x),b_dd=dd(y),dd=dd(y)-dd(x),trim_plans=len(trim),fills=sum(map(len,tags.values())),adds=sum(j['open_count']-1 for j in br)-sum(i['open_count']-1 for i in ar),trades_changed=ta!=tb,a_id=a['run_id'],b_id=b['run_id'],market=z['market'],commit=a['commit'])
 out.append(row)
 print(n,*[round(row[k],3) for k in 'Q1N Q1NS delta float_delta a_dd b_dd fills adds'.split()])
save('I014-results.csv',out);save('I014-trims.csv',events);save('I014-rounds.csv',diff)
print(collections.Counter(x['tag'] for x in events))
print({k:sum(x[k] for x in out) for k in 'Q1N Q1NS delta float_delta trim_plans fills adds trades_changed'.split()})
for t in sorted(diff,key=lambda r:-abs(r['delta']))[:10]:print(t['sample'],t['opened'],round(t['delta'],3),t['first'])
