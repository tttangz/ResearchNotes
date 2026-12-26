from pathlib import Path
import json,csv,collections,datetime
n=Path(__file__).parent
b=Path('.tmp/experiments/r009')
def time(t):return datetime.datetime.fromtimestamp(t/1000+28800,datetime.timezone.utc).strftime('%m-%d %H:%M')
def root(m,s):return Path('output/backtests')/json.loads((b/f'{m}-{s}.result').read_text())['run_id']
def lines(p,k):return map(json.loads,(p/f'backtest.{k}.jsonl').open(encoding='utf8'))
def key(e):return e['extra']['reason_trace']['key']
tail='ema_deviation_reduction'
rows=[];tests=[];big=[]
for f in sorted(b.glob('C3-*.result')):
 s=f.stem[3:];p=root('C3',s);a=root('A3',s)
 lg={x['tick_timestamp']:x['data'] for x in lines(p,'log') if x.get('event')=='small_tail_triggered'}
 prices={x['tick_timestamp']:x['close'] for x in lines(p,'equity')}
 cold={};last=0;snaps=list(lines(p,'snapshot'));j=0
 for x in lines(p,'log'):
  if x.get('event')=='small_tail_created':
   last=x['tick_timestamp']//900000*900000;bars=0;ever=False
  if x.get('event')!='small_tail_triggered':continue
  tt=x['tick_timestamp']
  while j<len(snaps) and snaps[j]['tick_timestamp']<=tt:
   z=snaps[j];j+=1
   if z['candle_timestamp']<=last:continue
   v=z['frame']['indicators'];edge=min(v['ema_20'],v['ema_25'])
   bars=bars+1 if edge-z['frame']['kline']['low']<max(.03*edge,2*v['capped_atr_20_3']) else 0
   ever|=bars>=2
  cold[tt]=ever
 old={r['open_ms']:r for r in lines(a,'rounds')}
 tr=list(lines(p,'trade'));at=list(lines(a,'trade'))
 for r in lines(p,'rounds'):
  o=old[r['open_ms']];l=tr[r['first_event_line']-1:r['last_event_line']];al=at[o['first_event_line']-1:o['last_event_line']]
  if o['net_pnl']>30:big.append([s,time(r['open_ms']-60000),o['net_pnl'],r['net_pnl'],r['net_pnl']-o['net_pnl']])
  for idx,e in enumerate(l):
   if key(e)!=tail:continue
   t=e['tick_timestamp'];price=e['fill_price'];ex=lg[t]['extreme']
   assert abs(price-prices[t])<1e-8
   ahead=l[idx+1:];stop=next((u for u in ahead if u['event_type']=='close'),None)
   end=stop['tick_timestamp'] if stop else r['last_ms']-60000
   until=r['last_ms']-60000
   def pct(i):return 100*(1-prices[i]/price)
   def tm(i):return time(i) if i!=None else ''
   path=range(t+60000,end,60000)
   full=range(t+60000,until+1,60000)
   cross=next((i for i in full if prices[i]<ex),None)
   adds=[u for u in ahead if u['event_type']=='open' and u['tick_timestamp']<end]
   new=next((u['tick_timestamp'] for u in adds if key(u)=='new_v_high_add'),None)
   extra=not any(key(u)==tail and u['tick_timestamp']==t for u in al)
   loss=o['net_pnl']>30 and o['net_pnl']>r['net_pnl'] and extra
   start=r['open_ms']-60000
   row=[s,time(start),time(t),price,ex,e['bsize'],e['position_bsize'],extra,loss,tm(cross),tm(new),time(end),prices[end],round(pct(end),3),max([0]+[pct(i) for i in path]),max([0]+[-pct(i) for i in path]),max([0]+[pct(i) for i in full]),sum(u['bsize'] for u in adds),round(r['net_pnl']-o['net_pnl'],3)]
   rows.append(row+[cold[t]])
   if loss:print(cold[t],s,time(t),price,ex,tm(cross),tm(new),time(end),*[round(z,3) for z in row[12:17]])
   for rule,enter in [('前低',cross),('新V',new),('重跌减仓价',next((i for i in path if prices[i]<price),None))]:
    if enter==None or enter>=end:continue
    q=min(e['bsize'],50/prices[enter])
    net=q*(prices[enter]-prices[end]-.0006*(prices[enter]+prices[end]))
    tests.append([s,time(t),rule,time(enter),prices[enter],time(end),prices[end],q,net,loss,extra,stop is None,cold[t]])
for name,header,vals in [('paths','合约 开仓 减仓 减仓价 会话低点 减仓量 剩余量 A同刻无小鱼尾 属六轮额外减仓 首次收破低点 下次退出前新V 下次减平或末价 对应价 届时跌幅% 期间最大跌幅% 期间最大反弹% 至轮末最大跌幅% 下次退出前已加数量 整轮C减A 会话曾连续退热',rows),('shadow','合约 减仓 假设 触发 触发价 退出 退出价 数量 模拟净差 属六轮额外减仓 A同刻无小鱼尾 末价估值 会话曾连续退热',tests),('big','合约 开仓 A净额 C净额 差额',big)]:
 with (n/f'I004-{name}.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows(vals)
print('paths',sum(x[-1] for x in rows),len(rows),sum(bool(x[9]) for x in rows),sum(bool(x[10]) for x in rows))
for rule in ['前低','新V','重跌减仓价']:
 for filt in [lambda x:True,lambda x:x[9],lambda x:x[10],lambda x:x[-1],lambda x:x[-1] and x[0]!='SKYAIUSDT']:
  z=[x[8] for x in tests if x[2]==rule and filt(x)]
  print(len(z),sum(v>0 for v in z),round(sum(z),3))
