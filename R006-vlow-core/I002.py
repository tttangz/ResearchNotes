"""Run from research/vlow_tail after the three batch plans, one output directory per group."""
from check import *

def table(path):
 with path.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))

prior={(z['sample'],z['version']):z for z in table(p/'runs.csv')}
rows=[]
for group in ['recent','history','continuous']:
 for z in table(Path('output')/('r006-i002-'+group)/'runs.csv'):
  name=group+'-'+z['name']
  m=z['variant'][1:]
  old=prior[name,m]
  _,b=load(name,m)
  root=Path('output/backtests')/z['run_id']
  r=read(root/'backtest.report.json')
  assert r['status']==z['status']=='succeeded' and r['run_id']==z['run_id']
  for k in ['git_commit','strategy_name','symbol','exchange','raw_interval','signal_interval','usdt_num','leverage','max_steps','warmup_start_ms','warmup_bars','processed_bars','actual_start_ms','actual_end_ms']:
   assert b[k]==r[k],(name,k)
  assert b['params']['add_budget_enabled']==1 and r['params']==dict(b['params'],add_budget_enabled=0)
  q=r['quality']
  assert not(q['errors'] or q['gaps'] or q['warmup_gaps'] or q['missing_signal_reasons'])
  h=hashlib.sha256()
  with (root/'backtest.equity.jsonl').open('rb') as f:
   for l in f:h.update(l.split(b',"total":')[0])
  assert h.hexdigest()==old['market'],name
  t=r['total']
  rows.append(dict(group=group,sample=name,version=m,run_id=z['run_id'],reference=old['id'],market=z['market_sha256'],net=t['net_pnl'],delta=t['net_pnl']-float(old['net']),realized=t['realized_pnl']-t['fees'],floating=t['unrealized_pnl'],fees=t['fees'],capital_dd=t['drawdown'],equity_dd=100*t['max_drawdown_rate']['rate'],nonpositive=t['first_nonpositive_ms'],quality=q['status'],held=t['open_rounds']))
assert len(rows)==len(prior)==len(set((r['sample'],r['version']) for r in rows))==110
save('I002-runs.csv',rows)
summary=[]
for group in ['history','continuous','recent']:
 for m in ['40','30','20','10','0']:
  subset=[r for r in rows if r['group']==group and r['version']==m]
  totals={k:sum(r[k] for r in subset) for k in ['net','delta','realized','floating','fees','held']}
  summary.append(dict(group=group,version=m,**totals))
  print(group,m,*[round(totals[k],3) for k in ['net','delta','realized','floating']])
print('nonpositive',[(r['sample'],r['version']) for r in rows if r['nonpositive']])
save('I002-groups.csv',summary)
