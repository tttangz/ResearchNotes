from pathlib import Path
import csv,json,hashlib,re,collections
n=Path(__file__).resolve().parent
b=Path('.tmp/experiments/r009')
prior={r[1]:r[-1] for r in list(csv.reader((n/'runs.csv').open(encoding='utf-8-sig')))[1:]}
windows={};groups=collections.defaultdict(collections.Counter);detail=[]
rows=[];totals=[];prices={}
for name in 'Base5 Half6 Free7'.split():
 files=sorted(b.glob(name+'-*.result'))
 import time
 for _ in range(90):
  if len(files)==15:break
  time.sleep(1)
  files=sorted(b.glob(name+'-*.result'))
 assert len(files)==15
 changes=collections.defaultdict(float);pnl={};dd=[];events=rounds=0
 for f in files:
  id=json.loads(f.read_text())['run_id'];p=Path('output/backtests')/id
  d=json.loads((p/'backtest.report.json').read_bytes());t=d['total'];s=d['symbol'][:-4]
  assert d['git_commit'].startswith('6851854' if name=='Free7' else '56b7cfb' if name=='Half6' else '73e95a0') and d['processed_bars']==d['planned_bars'] and d['warmup_bars']==600 and not d['quality']['gaps'] and not d['quality']['errors'] and not d['quality']['warmup_gaps']
  pnl[s]=t['net_pnl'];dd.append(t['max_drawdown_rate']['rate']*100);events+=d['trade_event_count'];rounds+=t['completed_rounds']
  h=hashlib.sha256();prev=0
  data=(p/'backtest.equity.jsonl').read_bytes()
  points=re.findall(rb'"time_ms":(\d+),"close":([^,]+),"total":\{[^\n]*?"net_pnl":([^,]+)',data)
  assert len(points)==d['processed_bars']
  for ts,pr,z in points:
   h.update(ts+b','+pr+b'\n');v=float(z);changes[int(ts)]+=v-prev;prev=v
  assert abs(prev-pnl[s])<1e-7 and prices.setdefault(s,h.hexdigest())==h.hexdigest()
  assert h.hexdigest()==prior[s]
  cfg=d['params'];c=0;g=0;mode=2
  assert cfg['restore_mode']==(0 if name=='Base5' else 6 if name=='Free7' else 4)
  assert [cfg[k] for k in ['first_budget_enabled','disable_platform','disable_breakout','disable_cooling','small_tail_cooling_risk_ratio','profit_guard_enabled','profit_guard_start_ratio','profit_guard_keep_ratio','tail_float_margin_ratio']]==[0,0,1,mode,(c or 8)/100,g,.02,.5,.30]
  assert d['leverage']==10 and d['usdt_num']==100 and d['signal_interval']=='15m'
  assert b'platform_breakout_add' not in (p/'backtest.trade.jsonl').read_bytes()
  logs=(p/'backtest.log.jsonl').read_bytes().count(b'small_tail_protection_retained')
  assert c or logs==0
  log=(p/'backtest.log.jsonl').read_bytes()
  cooled=log.count(b'small_tail_cooled')
  assert mode<2 or not cooled
  groups[name]['cooled']+=cooled
  groups[name]['shared']+=(p/'backtest.snapshot.jsonl').read_bytes().count(b'"window_allowed":true')
  for tr in map(json.loads,(p/'backtest.trade.jsonl').open(encoding='utf8')):
   k=tr['extra']['reason_trace']['key']
   if k in ('ema_deviation_reduction','four_window_breakout_reduction'):groups[name][k]+=1
  for k in ['restore_armed','restore_issued','restore_expired']:
   groups[name][k]+=log.count(k.encode())
  for e in map(json.loads,(p/'backtest.trade.jsonl').open(encoding='utf8')):
   if e['extra']['reason_trace']['key'] in ['round_low_restore','new_v_high_restore']:
    groups[name]['fills']+=1
    groups[name]['margin']+=e['planned_margin']
  if name=='Base5':
   old=Path('output/backtests')/json.loads((b/f'C3-{s}USDT.result').read_text())['run_id']
   for path in ['trade','rounds','equity']:
    file='backtest.'+path+'.jsonl'
    assert (p/file).read_bytes()==(old/file).read_bytes()

  groups[name]['retained']+=logs
  series=[float(x[2]) for x in points]
  if name=='Base5':
   px=[float(x[1]) for x in points];next_i=0;windows[s]=[]
   for r in map(json.loads,(p/'backtest.rounds.jsonl').open(encoding='utf8')):
    i=(r['open_ms']-int(points[0][0]))//60000
    if i<next_i or i+1440>=len(px):continue
    hit=next((k for k in range(1,1441) if px[i+k]<=.95*px[i]),None)
    label='未达' if hit is None else ('早达' if hit<=240 else '迟达')
    windows[s].append((i,label));next_i=i+1441
  for i,label in windows[s]:
   before=series[i-1] if i else 0
   delta=series[i+1440]-before
   groups[name][label]+=delta;groups[name][label+'4h']+=series[i+240]-before
   detail.append([name,s,int(points[i][0]),label,series[i+240]-before,delta])
  rows.append([name,s,id,pnl[s],dd[-1],d['trade_event_count'],t['completed_rounds'],t['unrealized_pnl'],prices[s]])
 eq=peak=1500;draw=0
 for ts,z in sorted(changes.items()):
  eq+=z;peak=max(peak,eq);draw=max(draw,100*(1-eq/peak))
 if name=='Base5':base=pnl
 three=[pnl[s] for s in ['SKYAI','BLESS','INIT']]
 row=[name,sum(pnl.values()),draw,max(dd),events,rounds,*three,sum(pnl.values())-sum(three),sum(pnl[k]>base[k]+1e-7 for k in pnl),sum(pnl[k]<base[k]-1e-7 for k in pnl)]
 print(*[round(x,2) if isinstance(x,float) else x for x in row],flush=True);totals.append(row)
for file,header,vals in [('runs','版本 币种 run_id 净额 最大回撤% 成交 已平轮次 浮盈 行情指纹',rows),('summary','版本 净额 组合回撤% 最差单币回撤% 成交 已平轮次 SKYAI BLESS INIT 其余12币 改善数 恶化数',totals)]:
 with (n/('I007-'+file+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows(vals)

print(collections.Counter(x[3] for x in detail if x[0]=='Base5'))
for name,g in groups.items():print(name,{k:round(v,2) for k,v in g.items()})
with (n/'I007-windows.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['组合','币种','首仓成交ms','首次跌5%','前4小时净额','24小时净额']);w.writerows(detail)
for name in ['Base5','Half6','Free7']:
 p=Path('output/backtests')/json.loads((b/f'{name}-SKYAIUSDT.result').read_text())['run_id']
 def lines(k):return map(json.loads,(p/f'backtest.{k}.jsonl').open(encoding='utf8'))
 pid='1797779820000-28'
 es=[e for e in lines('trade') if e['position_id']==pid and e['tick_timestamp']<=1797870180000]
 x=next(x for x in lines('snapshot') if x['tick_timestamp']>1797870180000)
 e=es[-1];a=e['avg_price'];q=e['position_bsize'];P=e['fill_price'];r=sum(t.get('pnl',0)-t['fee'] for t in es)
 S=x['state']['stop']['effective_close']
 print(name,x['positions']['short']['filled_steps'],q,a,q*P,S,q*(S-P),r+q*(a-S)-S*q*.0006,next(t['net_pnl'] for t in lines('rounds') if t['position_id']==pid))

diffs=[]
for f in sorted(b.glob('Free7-*.result')):
 def get(version,kind):
  path=Path('output/backtests')/json.loads(f.with_name(f.name.replace('Free7',version)).read_text())['run_id']
  return list(map(json.loads,(path/f'backtest.{kind}.jsonl').open(encoding='utf8')))
 def stats(version):
  a={e['position_id']:e['net_pnl'] for e in get(version,'rounds')}
  z={(e['position_id'],e['tick_timestamp']) for e in get(version,'trade') if e['extra']['reason_trace']['key']=='new_v_high_restore'}
  return a,z
 a,x=stats('Half6');d,y=stats('Free7')
 print(f.stem,len(y-x),len(x-y),a.keys()==d.keys(),[(i,round(d[i]-a[i],4)) for i in d if i in a and abs(d[i]-a[i])>1e-7])

 assert x<=y and a.keys()==d.keys()
 old={(e['position_id'],e['tick_timestamp']):e['extra']['reason_trace']['key'] for e in get('Half6','trade')}
 for i in sorted({t[0] for t in y-x}):
  additions=[old.get(t) for t in y-x if t[0]==i]
  diffs.append([f.stem,i,len(additions),str(additions),a[i],d[i],d[i]-a[i]])
with (n/'I007-diff.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('币种 持仓ID 新增接回 原因原版 原净额 新净额 差额'.split());w.writerows(diffs)
print(len(diffs),sum(i[-1] for i in diffs),collections.Counter(i[3] for i in diffs))
