"""Run in research/vlow_tail. Read completed batch manifests and raw reports."""
import json,csv,datetime,collections
from pathlib import Path
p=Path(__file__).resolve().parent
def csvread(f):return list(csv.DictReader(f.open(encoding='utf8')))
def save(f,rows):
 with (p/f).open('w',newline='',encoding='utf8') as h:
  w=csv.DictWriter(h,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
def path(i,k):return Path('output/backtests')/i/('backtest.'+k+('.json' if k=='report' else '.jsonl'))
def read(i,k):return [json.loads(l) for l in path(i,k).open(encoding='utf8')]
def dt(t):return datetime.datetime.fromtimestamp(t/1000,datetime.timezone(datetime.timedelta(hours=8))).strftime('%Y-%m-%d %H:%M')
def equal(i,j):return all(path(i,k).read_bytes()==path(j,k).read_bytes() for k in ('trade','equity','rounds'))
old={(x['sample'],x['variant']):x for f in ['results.csv','skip-results.csv'] for x in csvread(p/f)}
rows=[];events=[];refs={}
for batch in ['stage','stage-more']:
 if not Path('output',batch,'runs.csv').exists():continue
 plan=json.loads((p/(batch+'.json')).read_bytes())
 template=json.loads((p/'stage-template.json').read_bytes())
 for r in csvread(Path('output',batch,'runs.csv')):
  n,v,i=r['name'],r['variant'],r['run_id'];base,m=v.split('-')
  rep=json.loads(path(i,'report').read_bytes());q=rep['quality'];t=rep['total']
  assert r['status']==rep['status']=='succeeded' and not(q['gaps'] or q['warmup_gaps'] or q['errors']) and rep['warmup_bars']==600 and rep['processed_bars']==rep['planned_bars']
  assert rep['params']==dict(template['params'],**next(x['params'] for x in plan['variants'] if x['name']==v))
  assert rep['leverage']==10 and rep['usdt_num']==100 and rep['git_commit']==r['commit']
  if batch=='stage' and m=='O':
   o=old[n,base]
   assert equal(i,o['run_id']) and r['market_sha256']==o['market']
  refs[n,v]=r
  a=refs[n,base+'-O']
  assert a['market_sha256']==r['market_sha256']
  trades=read(i,'trade');rounds=read(i,'rounds')
  adds={(z['tick_timestamp'],z['position_id']):z for z in trades if z['action']=='open' and z['extra']['reason_trace']['phase']!='first'}
  assert len(adds)==sum(x['open_count']-1 for x in rounds)
  logs=read(i,'log');tail=[];normal=[];phaseadds=collections.Counter()
  for z in logs:
   if z.get('event')!='stage_candidate':continue
   d=z['data'];ph=d['phase'];ms=z['tick_timestamp'];pos=z['position_id'];hit=adds.get((ms,pos))
   assert d['ratio']==dict(normal=.20,tail=rep['params']['after_tail_ratio'],**{'break':.04})[ph]
   if hit:phaseadds[ph]+=1
   if ph=='tail':tail.append(z)
   if ph=='normal':normal.append(z)
   if (ph=='tail' and d['fit4']!=d['fit20']) or (ph=='normal' and d['fit20']!=d['planned']):
    events.append(dict(sample=n,variant=v,time=dt(ms),position=pos,**d,filled_notional=hit['usize'] if hit else 0,id=i))
  if m!='O':assert sum(phaseadds.values())==len(adds)
  rows.append(dict(sample=n,variant=v,net=t['net_pnl'],dd=100*t['max_drawdown_rate']['rate'],max_dd=t['max_drawdown']['amount'],worst=t['worst_round_net_pnl'],rounds=len(rounds),adds=len(adds),tail_fills=sum(z['extra']['reason_trace']['key']=='ema_deviation_reduction' for z in trades),break_events=sum(z.get('event')=='four_add_guard_started' for z in logs),normal_limit_ticks=sum(z['data']['fit20']!=z['data']['planned'] for z in normal),tail_ticks=len(tail),tail_rounds=len(set(z['position_id'] for z in tail)),tail_diff_rounds=len(set(z['position_id'] for z in tail if z['data']['fit4']!=z['data']['fit20'])),normal_adds=phaseadds['normal'] if m!='O' else '',tail_adds=phaseadds['tail'] if m!='O' else '',break_adds=phaseadds['break'] if m!='O' else '',same_O=equal(i,a['run_id']),same_A=equal(i,refs[n,base+'-A']['run_id']) if m in 'BC' else '',fees=t['fees'],unreal=t['unrealized_pnl'],warning='|'.join(q['warnings']),nonpositive=t['first_nonpositive_ms'],run_id=i,commit=r['commit'],market=r['market_sha256']))
save('stage-results.csv',rows);save('stage-events.csv',events)
print(len(rows),set(x['warning'] for x in rows),set(x['nonpositive'] for x in rows))
for v in ['S20','B16']:
 for n in dict.fromkeys(x['sample'] for x in rows):
  print(v,n,[(round(x['net'],2),round(x['dd'],2),x['adds'],x['tail_adds']) for x in rows if x['variant'].startswith(v) and x['sample']==n])

# 分合约剔除，只统计差额敏感性，各段不拼接账户净值。
samples={x['id']:x['symbol'] for f in ['samples.json','stage-more-samples.json'] for x in json.loads((p/f).read_bytes())}
idx={(x['sample'],x['variant'][-1]):x for x in rows if x['variant'].startswith('S20-')}
checks=[]
for a,b in [('O','A'),('A','B'),('A','C'),('C','B')]:
 for drop in ['none']+sorted(set(samples.values())):
  names=[n for n,sym in samples.items() if sym!=drop]
  delta=[idx[n,b]['net']-idx[n,a]['net'] for n in names]
  checks.append(dict(pair=b+'-'+a,excluded=drop,n=len(names),higher=sum(d>1e-8 for d in delta),lower=sum(d< -1e-8 for d in delta),sum_delta=sum(delta),changed=sum(not equal(idx[n,a]['run_id'],idx[n,b]['run_id']) for n in names) if drop=='none' else ''))
save('stage-sensitivity.csv',checks)
for x in checks:
 if x['excluded'] in ('none','INITUSDT','RIVERUSDT'): print(x)
