from pathlib import Path
import csv,json,subprocess,concurrent.futures
n=Path(__file__).resolve().parent
tmp=Path('.tmp/experiments/r010/check').resolve()
root=tmp/'master'
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=root).decode().startswith('40029f4')
market=Path(json.loads(Path('config/backtest.local.json').read_bytes())['market_data_dir'])
if not market.is_absolute() or not (market/'market-bitget.db').is_file():raise ValueError('请检查工作树行情配置')
(root/'config/backtest.local.json').write_text(json.dumps(dict(market_data_dir=str(market))))
def run(pair):
 side,row=pair
 high=side=='vhigh_tail';ref=Path('.') if high else Path('../vlow_tail')
 old=ref/'output/backtests'/row['id' if high else 'run_id']
 src=ref/'.tmp/experiments'/('r010' if high else 'r011')/(('Heavy-' if high else 'vlow_tail-')+row['symbol']+'.json')
 d=json.loads(src.read_bytes());d.update(strategy_name=side,research_version='VHigh-013' if high else 'VLow-095')
 params=json.loads((root/'strategy/builtin'/side/'params/默认.json').read_bytes())
 d['params']={k:d['params'][k] for k in params}
 assert d['params']=={k:x['value'] for k,x in params.items()}
 f=tmp/(side+row['symbol']+'.json');f.write_text(json.dumps(d))
 dst=f.with_suffix('.result')
 if not dst.exists():
  r=subprocess.run([str(tmp/'verify.exe'),'-config',str(f)],cwd=root,capture_output=True)
  if r.returncode:raise ValueError(r.stdout.decode()[-300:],r.stderr[-150:])
  dst.write_bytes(r.stdout.splitlines()[-1])
 p=root/'output/backtests'/json.loads(dst.read_bytes())['run_id']
 rep=json.loads((p/'backtest.report.json').read_bytes())
 assert rep['git_commit'].startswith('40029f4') and rep['processed_bars']==rep['planned_bars'] and rep['params']==d['params'] and not any(rep['quality'][k] for k in ['gaps','errors','warmup_gaps'])
 for k in ['trade','rounds','equity']:
  file='backtest.'+k+'.jsonl'
  assert (old/file).read_bytes().replace(b'r010_vhigh',b'vhigh_tail')==(p/file).read_bytes(),(k,side,row['symbol'])
 return [side,row['symbol'],old.name,p.name,rep['git_commit'],rep['trade_event_count'],rep['total']['net_pnl']]
jobs=[(s,r) for s,folder in [('vhigh_tail',n),('vlow_tail',n.parent/'R011-vlow-giveback')] for r in csv.DictReader((folder/'runs.csv').open(encoding='utf-8-sig')) if r.get('mode',r.get('group')) in ['Heavy','vlow_tail']]
assert len(jobs)==30
with concurrent.futures.ThreadPoolExecutor(5) as pool:rows=list(pool.map(run,jobs))
for s,folder in [('vhigh_tail',n),('vlow_tail',n.parent/'R011-vlow-giveback')]:
 part=[r for r in rows if r[0]==s]
 print(s,len(part),sum(r[-2] for r in part),sum(r[-1] for r in part))
 with (folder/'acceptance.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow('strategy symbol prior_run master_run commit trades net'.split());w.writerows(part)
