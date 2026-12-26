from pathlib import Path
import csv,json,hashlib,re,collections
n=Path(__file__).resolve().parent
b=Path('.tmp/experiments/r009')
rows=[];totals=[];prices={}
for name in 'full old no05 no67 no07 no09 no10 first30 first40 cool15 cool20'.split():
 files=sorted(b.glob(name+'-*.result'))
 if len(files)!=15:continue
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
  rows.append([name,s,id,pnl[s],dd[-1],d['trade_event_count'],t['completed_rounds'],t['unrealized_pnl'],prices[s]])
 eq=peak=1500;draw=0
 for ts,z in sorted(changes.items()):
  eq+=z;peak=max(peak,eq);draw=max(draw,100*(1-eq/peak))
 if name=='full':base=pnl
 three=[pnl[s] for s in ['SKYAI','BLESS','INIT']]
 row=[name,sum(pnl.values()),draw,max(dd),events,rounds,*three,sum(pnl.values())-sum(three),sum(pnl[k]>base[k]+1e-7 for k in pnl),sum(pnl[k]<base[k]-1e-7 for k in pnl)]
 print(*[round(x,2) if isinstance(x,float) else x for x in row],flush=True);totals.append(row)
for file,header,vals in [('runs','版本 币种 run_id 净额 最大回撤% 成交 已平轮次 浮盈 行情指纹',rows),('summary','版本 净额 组合回撤% 最差单币回撤% 成交 已平轮次 SKYAI BLESS INIT 其余12币 改善数 恶化数',totals)]:
 with (n/(file+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows(vals)
