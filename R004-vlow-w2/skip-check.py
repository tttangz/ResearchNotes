"""Run from research/vlow_tail after check.py and batch skip."""
from pathlib import Path
import csv,json,datetime
p=Path(__file__).resolve().parent
def read(f):return list(csv.DictReader(f.open(encoding='utf8')))
def write(name,rows):
 with (p/name).open('w',newline='',encoding='utf8') as f:
  w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
def path(i,k):return Path('output/backtests')/i/('backtest.'+k+('.json' if k=='report' else '.jsonl'))
def load(i,k):return [json.loads(line) for line in path(i,k).open(encoding='utf8')]
def report(i):return json.loads(path(i,'report').read_bytes())
def fmt(ms):return datetime.datetime.fromtimestamp(ms/1000,datetime.timezone(datetime.timedelta(hours=8))).strftime('%Y-%m-%d %H:%M')
def entries(i):
 trades=load(i,'trade')
 return [(trades[x['first_event_line']-1],x) for x in load(i,'rounds')]
old={(x['sample'],x['variant']):x for x in read(p/'results.csv')}
rows=[];events=[]
for x in read(Path('output/skip/runs.csv')):
 n=x['name'];v=x['variant'];i=x['run_id'];b=old[n,'B'+v[1:] if v.startswith('S') else 'B16'];j=b['run_id']
 rep=report(i);q=rep['quality'];t=rep['total'];ctrl=report(j)
 assert x['status']==rep['status']=='succeeded' and not(q['gaps'] or q['warmup_gaps'] or q['errors']) and rep['warmup_bars']==600 and rep['processed_bars']==rep['planned_bars']
 assert b['market']==x['market_sha256'] and rep['params']==dict(ctrl['params'],skip_normal_first=int(v.startswith('S')))
 assert all(rep[k]==ctrl[k] for k in ['leverage','usdt_num','raw_interval','signal_interval','planned_start_ms','planned_end_ms'])
 if v=='repeat16':
  for k in ['trade','equity','rounds']:assert path(i,k).read_bytes()==path(j,k).read_bytes()
 skips={z['tick_timestamp']:z['data'] for z in load(i,'log') if z.get('event')=='first_budget_skip'}
 budget=100*rep['params']['first_budget_ratio']
 assert all(z['skip_risk']>budget and 'double_v' not in z['skip_reason'] and 'reentry' not in z['skip_reason'] for z in skips.values())
 es=entries(i)
 for a,_ in es:assert a['usize']*(1-a['stop_loss']/.97*.9988/a['fill_price'])<=budget+.00001
 if n=='INITfull' and skips:
  for a,r in entries(j):
   u=a['tick_timestamp']
   if u not in skips:continue
   z=skips[u]
   # 仅匹配同一分钟原本缩量成交的信号。窗口截至该轮退出，不推定是相同结构。
   same=z['skip_reason']==r['entry_reason_key']
   nxt=next(((h,w) for h,w in es if h['tick_timestamp']>u and h['tick_timestamp']+60000<=(r.get('close_ms') or r['last_ms'])),None)
   events.append(dict(variant=v,skip=fmt(u),reason=z['skip_reason'],risk=z['skip_risk'],same_reason=same,original_price=a['fill_price'],B_net=r['net_pnl'],end=fmt(r.get('close_ms') or r['last_ms']),next_entry=nxt[0]['tick_time'] if nxt else '',next_price=nxt[0]['fill_price'] if nxt else '',next_reason=nxt[1]['entry_reason_key'] if nxt else '',next_risk=nxt[0]['usize']*(1-nxt[0]['stop_loss']/.97*.9988/nxt[0]['fill_price']) if nxt else ''))
 rows.append(dict(sample=n,variant=v,net=t['net_pnl'],B_delta=t['net_pnl']-float(b['net']),dd_pct=100*t['max_drawdown_rate']['rate'],B_dd_delta=100*t['max_drawdown_rate']['rate']-float(b['dd_pct']),max_dd=t['max_drawdown']['amount'],first=len(es),adds=sum(y['open_count']-1 for _,y in es),rejected_ticks=len(skips),worst=t['worst_round_net_pnl'],fees=t['fees'],unreal=t['unrealized_pnl'],warning='|'.join(q['warnings']),nonpositive=t['first_nonpositive_ms'],run_id=i,control=j,commit=x['commit'],market=x['market_sha256']))
assert len(rows)==40
write('skip-results.csv',rows);write('skip-init.csv',events)
print(set(x['warning'] for x in rows),set(x['nonpositive'] for x in rows))
for x in rows:
 if x['sample']=='INITfull':
  a=[z for z in events if z['variant']==x['variant']]
  print(x['variant'],*[round(x[k],2) for k in ['net','dd_pct','B_delta','B_dd_delta','max_dd','first','rejected_ticks','worst']],len(a),sum(bool(z['next_entry']) for z in a))
