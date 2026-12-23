"""Compare C50 against same-switch C40. Run from the VLow research worktree."""
from check import *

def table(path):
 with path.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
base={z['sample']:z for z in table(p/'runs.csv') if z['version']=='40'}
off={z['sample']:z for z in table(p/'I002-runs.csv') if z['version']=='40'}
rows=[]
for g in ['recent','history','continuous']:
 for z in table(Path('output')/('r006-i003-'+g)/'runs.csv'):
  name=g+'-'+z['name']
  w=z['variant'].split('-')[1]
  assert w in ['on','off']
  ref=base[name]['id'] if w=='on' else off[name]['run_id']
  x=Path('output/backtests')/ref
  y=x.parent/z['run_id']
  b,r=[read(d/'backtest.report.json') for d in (x,y)]
  assert z['status']==r['status']=='succeeded' and r['run_id']==z['run_id']
  assert r['git_commit']=='5b27bc64d7444d6139bd50d64b31137bba58d9b5' and b['git_commit']==commits[1]
  for k in ('strategy_name','symbol','exchange','raw_interval','signal_interval','usdt_num','leverage','max_steps','warmup_start_ms','warmup_bars','processed_bars','actual_start_ms','actual_end_ms'):
   assert b[k]==r[k],(name,k)
  assert b['params']['initial_core_ratio']==.4 and r['params']==dict(b['params'],initial_core_ratio=.5) and r['params']['add_budget_enabled']==int(w=='on')
  q=r['quality']
  assert not(q['errors'] or q['gaps'] or q['warmup_gaps'] or q['missing_signal_reasons'])
  h=hashlib.sha256()
  with (y/'backtest.equity.jsonl').open('rb') as f:
   for l in f:h.update(l.split(b',"total":')[0])
  assert h.hexdigest()==base[name]['market'] and z['market_sha256']==off[name]['market']
  t,a=r['total'],b['total']
  changed=list(events(x,'trade'))!=list(events(y,'trade'))
  rows.append(dict(group=g,sample=name,W2=w,run_id=y.name,C40_id=ref,net=t['net_pnl'],delta=t['net_pnl']-a['net_pnl'],floating=t['unrealized_pnl'],fees=t['fees'],realized=t['realized_pnl']-t['fees'],capital_dd=t['drawdown'],equity_dd=100*t['max_drawdown_rate']['rate'],dd_delta=100*(t['max_drawdown_rate']['rate']-a['max_drawdown_rate']['rate']),changed=changed,nonpositive=t['first_nonpositive_ms'],quality=q['status'],market=z['market_sha256']))
assert len(rows)==len({(r['sample'],r['W2']) for r in rows})==44
save('I003-runs.csv',rows)
for g in ['history','continuous','recent']:
 for w in ['on','off']:
  s=[r for r in rows if (r['group'],r['W2'])==(g,w)]
  print(g,w,*[round(sum(r[k] for r in s),5) for k in ['net','delta','realized','floating','changed']],sum(r['dd_delta']>1e-6 for r in s),round(max(r['equity_dd'] for r in s),3))
  print([(r['sample'],round(r['delta'],3)) for r in s if abs(r['delta'])>.001])
print('nonpositive',[r['sample'] for r in rows if r['nonpositive']])
