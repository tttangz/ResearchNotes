from pathlib import Path
import csv,json,datetime as dt,collections
N=Path(__file__).resolve().parent
def read(f):return list(csv.DictReader(open(f,encoding='utf-8-sig')))
def save(f,rows):
 with open(N/f,'w',encoding='utf8',newline='') as fp:
  w=csv.DictWriter(fp,fieldnames=rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
def stamp(t):return dt.datetime.fromtimestamp(t/1000,dt.timezone(dt.timedelta(hours=8))).strftime('%m-%d %H:%M')
def lines(d,k):return [json.loads(l) for l in open(d/f'backtest.{k}.jsonl',encoding='utf8') if k!='log' or 'budget_released' in l or 'budget_risk_reference' in l]
runs=read('output/i015/runs.csv')
assert len(runs)==34
base={x['sample']:x for x in read(N/'I014-results.csv')}
out=[];events=[];diff=[];counts=collections.Counter()
for n,z in base.items():
 a,b=[x for x in runs if x['name']==n]
 assert a['variant']=='Q1N' and b['variant']=='NoNew'
 assert a['market_sha256']==b['market_sha256']==z['market']
 da,db=[Path('output/backtests')/x['run_id'] for x in (a,b)]
 ra,rb=[json.loads((d/'backtest.report.json').read_text(encoding='utf8')) for d in (da,db)]
 assert {**ra['params'],'disable_new_low_add':1}==rb['params'] and ra['params']['disable_new_low_add']==0
 x,y=ra['total'],rb['total']
 net=lambda t:t['net_pnl']
 dd=lambda t:t['max_drawdown_rate']['rate']*100
 assert abs(net(x)-float(z['Q1N']))<1e-7 and abs(dd(x)-float(z['a_dd']))<1e-7,n
 old=Path('output/backtests')/z['a_id']
 for file in ('trade','equity','rounds'):
  f='backtest.'+file+'.jsonl'
  assert (old/f).read_bytes()==(da/f).read_bytes(),(n,file)


 def tag(t):return t['extra']['reason_trace']['key']
 key='new_v_low_add'
 def groups(d):
  t=lines(d,'trade')
  return {r['open_ms']:(r,t[r['first_event_line']-1:r['last_event_line']]) for r in lines(d,'rounds')}
 u,v=groups(da),groups(db)
 other=collections.Counter()
 c=0
 for k in sorted(u.keys()|v.keys()):
  i,ta=u.get(k,({},[]));j,tb=v.get(k,({},[]))
  assert not any(tag(t)==key for t in tb)
  for trades,sign in [(ta,-1),(tb,1)]:
   for t in trades[1:]:
    if t['action']=='open' and tag(t)!=key:other[tag(t)]+=sign
  lots=[]
  for t in ta:
   if t['action']=='open':
    lots.append(dict(sample=n,opened=stamp(k),time=t['tick_time'],reason=tag(t),price=t['fill_price'],margin=t['planned_margin'],qty=t['bsize'],real=-t.get('fee',0)))
   else:
    total=sum(l['qty'] for l in lots)
    for l in lots:
     part=l['qty']/total
     q=part*t['bsize']
     l['real']+=q*(t['fill_price']-l['price'])-t.get('fee',0)*part
     l['qty']-=q
  qty=sum(l['qty'] for l in lots)
  for l in lots:
   l['mark']=l['qty']*(i['avg_price']+i['unrealized_pnl']/qty-l['price']) if i['status']!='closed' and qty else 0
   l['net']=l['real']+l['mark']
  assert abs(sum(l['net'] for l in lots)-i.get('net_pnl',0))<1e-6,(n,k,i)
  adds=[l for l in lots if l['reason']==key]
  c+=len(adds);events.extend(adds)
  delta=i.get('net_pnl',0)-j.get('net_pnl',0)
  if not adds and abs(delta)<1e-7:continue
  diff.append(dict(sample=n,opened=stamp(k),enabled=i.get('net_pnl'),disabled=j.get('net_pnl'),delta=delta,adds=len(adds),both_closed=i.get('status')==j.get('status')=='closed',direct=sum(t['net'] for t in adds),exit_off=j.get('exit_reason_key'),exit_on=i.get('exit_reason_key')))
 row=dict(group=a['group'],sample=n,Q1N=net(x),off=net(y),delta=net(x)-net(y),float_delta=x['unrealized_pnl']-y['unrealized_pnl'],dd_on=dd(x),dd_off=dd(y),dd=dd(x)-dd(y),adds=c,extra_window_off=other['breakout_add'],extra_double_off=other['double_v_shape_add']+other['double_v_neckline_add'],a_id=a['run_id'],b_id=b['run_id'],market=z['market'],commit=a['commit'])
 out.append(row)
 print(n,*[round(row[k],2) for k in 'Q1N off delta float_delta dd adds extra_window_off extra_double_off'.split()])
save('I015-results.csv',out);save('I015-adds.csv',events);save('I015-rounds.csv',diff)
print({k:sum(x[k] for x in out) for k in 'Q1N off delta float_delta adds extra_window_off extra_double_off'.split()})
for label,subset,col in [('direct',events,'net'),('replay',diff,'delta')]:
 a=[t[col] for t in subset];print(label,len(a),sum(a),sum(x>0 for x in a),sum(x for x in a if x>0),sum(x for x in a if x<0))
for d in sorted(diff,key=lambda x:-abs(x['delta']))[:9]:print(d['sample'],d['opened'],round(d['delta'],3),d['adds'])

assert all(d['enabled'] is not None and d['disabled'] is not None and d['adds'] for d in diff)
for label,select in [('盈利',lambda d:d['both_closed'] and d['disabled']>0),('亏损',lambda d:d['both_closed'] and d['disabled']<0),('未平',lambda d:not d['both_closed'])]:
 ds=[d for d in diff if select(d)]
 print(label,len(ds),sum(d['delta']>0 for d in ds),sum(d['delta'] for d in ds),sum(d['disabled'] for d in ds))
print('剔除最大三段',sum(sorted(t['delta'] for t in out)[:-3]))
