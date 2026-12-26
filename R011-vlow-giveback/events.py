import csv,json,datetime as dt
from pathlib import Path
n=Path(__file__).resolve().parent
def time(t):return dt.datetime.fromtimestamp(t/1000,dt.timezone(dt.timedelta(hours=8))).strftime('%m-%d %H:%M')
def data(s,m,k):
 row=next(x for x in csv.DictReader((n/'runs.csv').open(encoding='utf-8-sig')) if x['symbol']==s+'USDT' and x['group']==m)
 return list(map(json.loads,(Path('output/backtests')/row['run_id']/('backtest.'+k+'.jsonl')).read_bytes().splitlines()))
out=[['币种','首仓时间 UTC+8','成交时间 UTC+8','事件','价格','正式数量','Heavy数量','正式余仓','Heavy余仓','正式已实现净额','Heavy已实现净额']]
labels=dict(v_low_first_entry_double_v='双V首仓',v_low_first_entry_higher_three_bar='三根K首仓',v_low_first_entry_breakout='突破首仓',breakout_add='滑窗加仓',new_v_low_add='新V加仓',double_v_shape_add='双V形态加仓',double_v_neckline_add='颈线加仓',ema_deviation_reduction='小鱼尾减仓',four_window_breakdown_reduction='四滑窗减仓',v_low_stop='全平')
for s in ['EIGEN','RIVER']:
 versions=['vlow_tail','r011_vlow']
 a,b=[{x['open_ms']:x for x in data(s,m,'rounds')} for m in versions]
 assert a.keys()==b.keys()
 for t in sorted(a):
  delta=b[t]['net_pnl']-a[t]['net_pnl']
  if abs(delta)<1e-7:continue
  es=[]
  for m,z in zip(versions,[a,b]):
   rows=[e for e in data(s,m,'trade') if e['position_id']==z[t]['position_id']]
   es.append({(e['tick_timestamp'],e['extra']['reason_trace']['key'],e['fill_price']):e for e in rows})
   assert len(rows)==len(es[-1])
  hold=[0,0];cash=[0,0];first=None
  for ts,k,price in sorted(es[0].keys()|es[1].keys()):
   pair=[u.get((ts,k,price)) for u in es]
   size=[];net=[]
   for i,e in enumerate(pair):
    if e:
     hold[i]=e['position_bsize'];cash[i]+=(1 if e['event_type']=='close' else -1)*price*e['bsize']-e['fee']
    size.append(e['bsize'] if e else 0);net.append(e.get('pnl',0)-e['fee'] if e else 0)
   if abs(size[0]-size[1])>1e-7:
    if not first:first=ts
    print(s,time(ts),round(net[1]-net[0],6))
   out.append([s,time(min(es[0])[0]),time(ts),labels[k],price,*[round(v,6) for v in size+hold+net]])
  assert abs(hold[0]-hold[1])<1e-7 and abs(cash[1]-cash[0]-delta)<1e-6
  print(a[t]['status'],delta)
  for m in versions:
   prev=max((x for x in data(s,m,'snapshot') if x['tick_timestamp']<first),key=lambda x:x['tick_timestamp'])
   print(m,prev['positions']['long']['filled_steps'],prev['state']['small_tail'].get('stop_price'))
with (n/'I002-events.csv').open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(out)
