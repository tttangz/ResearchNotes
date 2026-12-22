from pathlib import Path
import csv,json,datetime as dt,collections
N=Path(__file__).resolve().parent
def read(f):return list(csv.DictReader(open(f,encoding='utf-8-sig')))
def save(name,rows):
 with open(N/('I016-'+name+'.csv'),'w',encoding='utf8',newline='') as fp:
  w=csv.DictWriter(fp,fieldnames=rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
def fmt(t):return dt.datetime.fromtimestamp(t/1000,dt.timezone(dt.timedelta(hours=8))).strftime('%m-%d %H:%M')
def load(d,k):return [json.loads(l) for l in open(d/f'backtest.{k}.jsonl',encoding='utf8') if k!='log' or any(z in l for z in ['budget_released','ordinary_budget_trim','audit_candidate'])]
old=set()
for r in read(N.parent/'R003-vlow-trend/I127-cleanup.csv'):
 if r['symbol'] in ['PHAUSDT','BLESSUSDT','SKYAIUSDT']:old.add((r['symbol'],int(r['start_ms']),int(r['end_ms'])))
def fresh(t):return not any(s==coin+'USDT' and a<=t<b for s,a,b in old)
def root(r):return Path('output/backtests')/r['run_id']
runs=read('output/i016/runs.csv')
aud={(r['name'],r['variant']):r for r in read('output/i016-audit/runs.csv')}
res=[];segs=[];trims=[];adds=[];diff=[];params={};hashes={};rounds={}
assert len(runs)==9 and len(aud)==6
for row in runs:
 coin,v=row['name'],row['variant'];d=root(row)
 r=json.loads((d/'backtest.report.json').read_text(encoding='utf8'))
 assert row['status']=='succeeded' and r['warmup_bars']==600 and not any(r['quality'][k] for k in ['errors','gaps','warmup_gaps'])
 assert hashes.setdefault(coin,row['market_sha256'])==row['market_sha256']
 p=r['params'].copy()
 assert p.pop('scale_normal_add')==(v=='Q1N-S') and p.pop('release_on_new_low_signal')==(0 if v=='B20' else 2)
 assert params.setdefault('common',p)==p and p['first_budget_ratio']==.2 and p['round_budget_ratio']==.04 and p['disable_new_low_add']==0
 eq=load(d,'equity');t=r['total'];initial=t['initial_capital']
 assert [e['tick_timestamp'] for e in eq]==list(range(r['actual_start_ms'],r['actual_end_ms'],60000))
 start=r['actual_start_ms'];prev=initial;new=0;mins=0
 for flag,group in __import__('itertools').groupby(eq,lambda x:fresh(x['tick_timestamp'])):
  a=list(group);end=a[-1]['time_ms'];balance=a[-1]['total']['equity']
  segs.append(dict(coin=coin,v=v,start=fmt(start),end=fmt(end),new=flag,minutes=len(a),delta=balance-prev))
  if flag:new+=balance-prev;mins+=len(a)
  start=end;prev=balance
 assert abs(prev-initial-t['net_pnl'])<1e-7
 rr=load(d,'rounds');rounds[coin,v]={q['open_ms']:q for q in rr}
 log=load(d,'log');rel=[l for l in log if l['event']=='budget_released']
 cand={};aid=''
 if v!='B20':
  au=aud[coin,v];ad=root(au);aid=au['run_id']
  assert au['market_sha256']==row['market_sha256']
  for k in ['trade','rounds','equity']:
   f='backtest.'+k+'.jsonl';assert (ad/f).read_bytes()==(d/f).read_bytes()
  cand={l['tick_timestamp']:l['data'] for l in load(ad,'log') if l['event']=='audit_candidate'}
 if v=='Q1N':
  # 同信号可连续多个分钟，统计检查次数，不当成独立交易。
  blocked=[c for tm,c in cand.items() if fresh(tm) and c['tag'] in ('new_v_low_add','breakout_add') and c['full']>0 and not c['allowed']]
  print('blocked ticks',coin,len(blocked))
  assert all(c['net']<=-4+1e-8 for c in blocked)
 trade=load(d,'trade')
 for l in log:
  if l['event']=='ordinary_budget_trim':
   time=l['tick_timestamp'];assert any(z['tick_timestamp']==time and z['action']=='open' for z in trade)
   trims.append(dict(coin=coin,time=fmt(time),new=fresh(time),**l['data']))
 if aid:
  for q in rr:
   lots=[]
   for z in trade[q['first_event_line']-1:q['last_event_line']]:
    time=z['tick_timestamp'];price=z['fill_price']
    if z['action']=='open':
     c=cand.get(time)
     lots.append(dict(coin=coin,v=v,opened=fmt(q['open_ms']),time=fmt(time),new=fresh(time),tag=z['extra']['reason_trace']['key'],state='off' if not c else 'trim' if c['allowed']<c['full']-1e-9 else 'on',price=price,qty=z['bsize'],net=-z.get('fee',0)))
    else:
     qty=sum(i['qty'] for i in lots)
     for i in lots:
      f=i['qty']/qty
      i['net']+=f*(z['bsize']*(price-i['price'])-z.get('fee',0));i['qty']-=f*z['bsize']
   for i in lots:
    i['net']+=i['qty']*(eq[-1]['close']-i['price'])
    if i['tag']=='new_v_low_add':adds.append(i)
   assert abs(sum(i['net'] for i in lots)-q['net_pnl'])<1e-6
 out=dict(coin=coin,v=v,net=t['net_pnl'],mark=t['unrealized_pnl'],dd=100*t['max_drawdown_rate']['rate'],streak=t['max_consecutive_losses'],worst=t['worst_round_net_pnl'],best=t['best_round_net_pnl'],exbest=t['net_pnl']-t['best_round_net_pnl'],new=new,minutes=mins,release=len(rel),newrel=sum(fresh(l['tick_timestamp']) for l in rel),run=row['run_id'],audit=aid,market=row['market_sha256'])
 res.append(out);print(coin,v,*[round(y,3) for y in list(out.values())[2:-3]])
save('results',res);save('segments',segs);save('trims',trims);save('adds',adds)
for coin in hashes:
 for v,b in [('Q1N','B20'),('Q1N-S','Q1N')]:
  x,y=rounds[coin,v],rounds[coin,b]
  for k in sorted(x.keys()|y.keys()):
   a=x.get(k,{}).get('net_pnl',0);c=y.get(k,{}).get('net_pnl',0)
   if abs(a-c)>1e-7:diff.append(dict(coin=coin,v=v,opened=fmt(k),base=c,test=a,delta=a-c))
save('diff',diff)
for v in ['B20','Q1N','Q1N-S']:
 print(v,[round(sum(x[k] for x in res if x['v']==v),4) for k in ['net','mark','new','exbest']])
for v in ['Q1N','Q1N-S']:
 for k in ['off','on','trim']:
  a=[x['net'] for x in adds if x['state']==k and x['v']==v];print(v,k,len(a),round(sum(a),3),sum(z>0 for z in a))
