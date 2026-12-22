from pathlib import Path
import csv,json,datetime as dt
N=Path(__file__).resolve().parent
def read(f):return list(csv.DictReader(open(f,encoding='utf-8-sig')))
def save(name,rows):
 with open(N/('I017-'+name+'.csv'),'w',encoding='utf8',newline='') as fp:
  w=csv.DictWriter(fp,fieldnames=rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
def fmt(t):return dt.datetime.fromtimestamp(t/1000,dt.timezone(dt.timedelta(hours=8))).strftime('%m-%d %H:%M')
def load(d,k):return [json.loads(l) for l in open(d/f'backtest.{k}.jsonl',encoding='utf8')]
def fresh(t):return any(x['coin']==coin and x['start']<=fmt(t)<x['end'] for x in windows)
windows=[x for x in read(N/'I016-segments.csv') if x['new']=='True' and x['v']=='Q1N']
rows=[];fills=[];bridge=[]
def lots(t,r):
 out={}
 for z in t:
  if z['action']=='open':
   k=(z['tick_timestamp'],key(z));assert k not in out
   out[k]=[z['bsize'],z['bsize'],z['fill_price'],-z.get('fee',0)]
  else:
   total=sum(i[1] for i in out.values())
   for i in out.values():
    f=i[1]/total;i[3]+=f*((z['fill_price']-i[2])*z['bsize']-z.get('fee',0));i[1]-=f*z['bsize']
 assert abs(sum(i[3] for i in out.values())-r['net_pnl'])<1e-7
 return out
runs={(r['coin'],r['v']):Path('output/backtests')/r['run'] for r in read(N/'I016-results.csv')}
for coin in ['PHA','BLESS','SKYAI']:
 d=runs[coin,'Q1N'];b=runs[coin,'B20']
 log=[json.loads(l) for l in open(d/'backtest.log.jsonl',encoding='utf8') if 'budget_released' in l or 'budget_risk_reference' in l]
 tr=load(d,'trade');bt=load(b,'trade')
 br={r['open_ms']:r for r in load(b,'rounds')}
 def events(t,r):return t[r['first_event_line']-1:r['last_event_line']]
 def key(z):return z['extra']['reason_trace']['key']
 for r in load(d,'rounds'):
  a=events(tr,r);o=r['open_ms'];end=r['last_ms']
  ll=[l for l in log if o-60000<=l['tick_timestamp']<end]
  rel=[l for l in ll if l['event']=='budget_released']
  if not any(fresh(l['tick_timestamp']) for l in rel) and not (coin=='BLESS' and fmt(o)=='12-04 19:54'):continue
  c=events(bt,br[o])
  assert br[o]['last_ms']==end
  x,y=lots(a,r),lots(c,br[o]);delta=r['net_pnl']-br[o]['net_pnl']
  current=[]
  for l in rel:
   t=l['tick_timestamp']
   if not fresh(t):continue
   u=next((j['tick_timestamp'] for j in ll if j['tick_timestamp']>t and j['event']=='budget_risk_reference'),end)
   assert not any(j['tick_timestamp']==t and j!=l for j in ll)
   assert not any(z['action']=='open' and z['tick_timestamp']==u for z in a)
   row=dict(coin=coin,opened=fmt(o),release=fmt(t),source=l['data']['source'],until=fmt(u),fills=0,extra=0,direct=0.)
   for k,i in x.items():
    if not t<=k[0]<u:continue
    row['fills']+=1
    base=y.get(k,[0])[0];extra=i[0]-base
    assert extra>=-1e-8
    net=i[3]*extra/i[0]
    if extra>1e-8:row['extra']+=1;row['direct']+=net
    fills.append(dict(coin=coin,release=fmt(t),fill=fmt(k[0]),tag=k[1],b20=base,q1n=i[0],extra_net=net))
   current.append(row);rows.append(row)
  direct=sum(j['direct'] for j in current)
  bridge.append(dict(coin=coin,opened=fmt(o),base=br[o]['net_pnl'],test=r['net_pnl'],delta=delta,direct=direct,other=delta-direct))
assert len(rows)==13
for name,data in [('releases',rows),('fills',fills),('bridge',bridge)]:
 save(name,data)
 for j in data:print(*[round(i,4) if isinstance(i,float) else i for i in j.values()])
for source in set(j['source'] for j in rows):
 print(source,sum(j['direct'] for j in rows if j['source']==source))
for coin in ['PHA','BLESS','SKYAI']:
 print(coin,sum(j['direct'] for j in rows if j['coin']==coin))
