from pathlib import Path
import csv,json,hashlib,re,collections
n=Path(__file__).resolve().parent
b=Path('.tmp/experiments/r009')
prior={r[1]:r[-1] for r in list(csv.reader((n/'runs.csv').open(encoding='utf-8-sig')))[1:]}
windows={};groups=collections.defaultdict(collections.Counter);detail=[]
rows=[];totals=[];prices={}
for name in 'c0g0 c0g1 c8g0 c8g1 c15g0 c15g1 c20g0 c20g1'.split():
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
  assert d['git_commit'].startswith('8eed853') and d['processed_bars']==d['planned_bars'] and d['warmup_bars']==600 and not d['quality']['gaps'] and not d['quality']['errors'] and not d['quality']['warmup_gaps']
  pnl[s]=t['net_pnl'];dd.append(t['max_drawdown_rate']['rate']*100);events+=d['trade_event_count'];rounds+=t['completed_rounds']
  h=hashlib.sha256();prev=0
  data=(p/'backtest.equity.jsonl').read_bytes()
  points=re.findall(rb'"time_ms":(\d+),"close":([^,]+),"total":\{[^\n]*?"net_pnl":([^,]+)',data)
  assert len(points)==d['processed_bars']
  for ts,pr,z in points:
   h.update(ts+b','+pr+b'\n');v=float(z);changes[int(ts)]+=v-prev;prev=v
  assert abs(prev-pnl[s])<1e-7 and prices.setdefault(s,h.hexdigest())==h.hexdigest()
  assert h.hexdigest()==prior[s]
  cfg=d['params'];c,g=map(int,name[1:].split('g'))
  assert [cfg[k] for k in ['first_budget_enabled','disable_platform','disable_breakout','disable_cooling','small_tail_cooling_risk_ratio','profit_guard_enabled','profit_guard_start_ratio','profit_guard_keep_ratio','tail_float_margin_ratio']]==[0,0,1,int(c==0),(c or 8)/100,g,.02,.5,.30]
  assert d['leverage']==10 and d['usdt_num']==100 and d['signal_interval']=='15m'
  assert b'platform_breakout_add' not in (p/'backtest.trade.jsonl').read_bytes()
  logs=(p/'backtest.log.jsonl').read_bytes().count(b'small_tail_protection_retained')
  assert c or logs==0
  groups[name]['retained']+=logs
  series=[float(x[2]) for x in points]
  if name=='c0g0':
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
 if name=='c0g0':base=pnl
 three=[pnl[s] for s in ['SKYAI','BLESS','INIT']]
 row=[name,sum(pnl.values()),draw,max(dd),events,rounds,*three,sum(pnl.values())-sum(three),sum(pnl[k]>base[k]+1e-7 for k in pnl),sum(pnl[k]<base[k]-1e-7 for k in pnl)]
 print(*[round(x,2) if isinstance(x,float) else x for x in row],flush=True);totals.append(row)
for file,header,vals in [('runs','版本 币种 run_id 净额 最大回撤% 成交 已平轮次 浮盈 行情指纹',rows),('summary','版本 净额 组合回撤% 最差单币回撤% 成交 已平轮次 SKYAI BLESS INIT 其余12币 改善数 恶化数',totals)]:
 with (n/('I002-'+file+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows(vals)

print(collections.Counter(x[3] for x in detail if x[0]=='c0g0'))
for name,g in groups.items():print(name,{k:round(v,2) for k,v in g.items()})
with (n/'I002-windows.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['组合','币种','首仓成交ms','首次跌5%','前4小时净额','24小时净额']);w.writerows(detail)
import csv
big=[]
for row in list(csv.reader((n/'I002-runs.csv').open(encoding='utf-8-sig')))[1:]:
 if row[0]!='c0g0':continue
 p=Path('output/backtests')/row[2]
 pts={x['time_ms']:x for x in map(json.loads,(p/'backtest.equity.jsonl').open(encoding='utf8'))}
 for x in map(json.loads,(p/'backtest.rounds.jsonl').open(encoding='utf8')):
  if x['net_pnl']<=30:continue
  t=x['open_ms'];end=min(t+14400000,x['last_ms'])
  drop=100*(1-min(pts[i]['close'] for i in range(t,end+1,60000))/pts[t]['close'])
  gain=pts[end]['total']['net_pnl']-pts[t-60000]['total']['net_pnl']
  big.append([row[1],t,drop,gain,x['net_pnl'],(x['last_ms']-t)/3600000])
with (n/'I002-big.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['币种','首仓ms','前4小时最大收盘跌幅%','前4小时权益增量','轮次净额','小时']);w.writerows(big)
print(len(big),sum(a[3] for a in big),sum(a[4] for a in big),sum(a[3] for a in big if a[2]>=5),sum(a[4] for a in big if a[2]>=5))
