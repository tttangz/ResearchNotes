"""Run from TDealBot/research/vlow_tail with the local batch output."""
import csv,json,datetime,statistics
from pathlib import Path
out=Path(__file__).resolve().parent
root=Path("output")
def write(name,rows):
 with (out/name).open("w",encoding="utf8",newline="") as f:
  w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
def file(id,k):
 return root/"backtests"/id/("backtest."+k+(".json" if k=="report" else ".jsonl"))
def lines(id,k):return [json.loads(x) for x in file(id,k).open(encoding="utf8")]
def date(t):return datetime.datetime.fromtimestamp(t/1000,datetime.timezone(datetime.timedelta(hours=8))).strftime("%m-%d %H:%M")
rows=[];base={};risks=[];stages=[]
for batch in ['original','control','single','combo','edge']:
 if not (root/batch/'runs.csv').exists():continue
 for r in csv.DictReader((root/batch/'runs.csv').open(encoding='utf8')):
  i=r['run_id'];n=r['name'];v=r['variant'];rep=json.loads(file(i,'report').read_bytes());t=rep['total'];q=rep['quality']
  assert r['status']==rep['status']=='succeeded' and not(q['gaps'] or q['warmup_gaps'] or q['errors']) and rep['warmup_bars']==600 and rep['processed_bars']==rep['planned_bars']
  assert rep['usdt_num']==100 and rep['leverage']==10 and rep['params']['round_budget_ratio']==.04
  if v=='master':base[n]=r
  assert base[n]['market_sha256']==r['market_sha256']
  if v=='A':
   for k in ['trade','rounds','equity']:
    assert file(i,k).read_bytes().replace(b'"strategy_name":"r004_vlow_w2"',b'"strategy_name":"vlow_tail"')==file(base[n]['run_id'],k).read_bytes()
  trades=lines(i,'trade'); rounds=lines(i,'rounds');first=[trades[x['first_event_line']-1] for x in rounds]
  risk=[x['usize']*(1-x['stop_loss']/.97*.9988/x['fill_price']) for x in first]
  if rep['params'].get('first_budget_enabled'):assert max(risk)<=100*rep['params']['first_budget_ratio']+.00001
  if n=='INITfull':
   for x,y,z in zip(first,rounds,risk):
    risks.append(dict(variant=v,time=x['tick_time'],reason=y['entry_reason_key'],size=x['usize'],risk=z,adds=y['open_count']-1,net=y['net_pnl'],id=i))
   if v=='A':print('risk',min(risk),statistics.median(risk),max(risk),[sum(z>j for z in risk) for j in range(2,11,2)])
   prev=0
   for j,line in enumerate(file(i,'equity').open(encoding='utf8'),1):
    if j in (20160,40320,59460):
     e=json.loads(line);net=e['total']['net_pnl'];stages.append(dict(variant=v,end=date(e['time_ms']),change=net-prev,price=e['close']));prev=net
  dd=t['max_drawdown_rate']
  rows.append(dict(sample=n,variant=v,net=t['net_pnl'],fees=t['fees'],unreal=t['unrealized_pnl'],dd_pct=100*dd['rate'],max_dd=t['max_drawdown']['amount'],peak=date(dd['peak_ms']),trough=date(dd['trough_ms']),first=len(first),adds=sum(x['open_count']-1 for x in rounds),worst=t['worst_round_net_pnl'],max_risk=max(risk),nonpositive=t['first_nonpositive_ms'],warning='|'.join(q['warnings']),run_id=i,commit=r['commit'],market=r['market_sha256']))
write('results.csv',rows);write('init-rounds.csv',risks);write('stages.csv',stages)
for r in rows:
 if r['sample']=='INITfull':print(r['variant'],*[round(r[k],2) for k in ['net','dd_pct','max_dd','first','adds','worst','max_risk']])
print(len(rows),set(x['warning'] for x in rows),set(x['nonpositive'] for x in rows))
