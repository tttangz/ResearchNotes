"""Run from TDealBot/research/vlow_tail with distance and sizing batch outputs."""
from pathlib import Path
import csv,json,math
p=Path(__file__).resolve().parent
def read(f):return list(csv.DictReader(f.open(encoding='utf8')))
def save(name,rows):
 with (p/name).open('w',encoding='utf8',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def path(i,k):return Path('output/backtests')/i/('backtest.'+k+('.json' if k=='report' else '.jsonl'))
def load(i,k):return [json.loads(l) for l in path(i,k).open(encoding='utf8')]
def equal(i,j):return all(path(i,k).read_bytes()==path(j,k).read_bytes() for k in ('trade','rounds','equity'))
variants=['D12','B12','B16','B20']
cfg=json.loads((p/'distance-template.json').read_bytes())
runs={(x['name'],x['variant']):x for batch in ['distance','sizing'] for x in read(Path('output',batch,'runs.csv')) if x['variant'] in variants}
history={(x['sample'],x['variant']):x['run_id'] for x in read(p/'results.csv')}
assert len(runs)==68
rows=[];changes=[]
for sample in json.loads((p/'distance-samples.json').read_bytes()):
 n=sample['id']
 for v in variants:
  x=runs[n,v];i=x['run_id']
  r=json.loads(path(i,'report').read_bytes());q=r['quality'];t=r['total']
  assert r['status']==x['status']=='succeeded' and not(q['errors'] or q['gaps'] or q['warmup_gaps']) and r['processed_bars']==r['planned_bars'] and r['warmup_bars']==600
  assert r['usdt_num']==100 and r['leverage']==10 and r['signal_interval']=='15m' and r['raw_interval']=='1m'
  assert r['git_commit']==x['commit']=='30c00c1f25aabdadb992eaebf7de419817743af4'
  assert r['params']==dict(cfg['params'],**({} if v=='D12' else dict(first_budget_enabled=1,first_budget_ratio=int(v[1:])/100)))
  assert x['market_sha256']==runs[n,'D12']['market_sha256']
  if n in ('INITfull','xSKY12','RIVERext','BLESSext','xUSELESS'):
   assert equal(i,history[n,'A' if v=='D12' else v])
  trades=load(i,'trade');rr=load(i,'rounds')
  assert abs(sum(z['net_pnl'] for z in rr)-t['net_pnl'])<1e-6
  entries={}
  for z in rr:
   a=trades[z['first_event_line']-1]
   risk=a['usize']*(1-a['stop_loss']/.97*.9988/a['fill_price'])
   if v!='D12':assert risk<=int(v[1:])+1e-6
   entries[a['tick_time']]=dict(size=a['usize'],reason=z['entry_reason_key'],net=z['net_pnl'],risk=risk,adds=z['open_count']-1)
  assert len(entries)==len(rr)
  if v=='D12':base=entries;b=t;ref=r
  assert all(r[k]==ref[k] for k in ('assumptions','actual_start_ms','actual_end_ms','warmup_start_ms','warmup_end_ms','symbol','exchange'))
  common=base.keys() & entries.keys()
  reduced=sum(entries[k]['size']<base[k]['size']-1e-7 for k in common)
  for k in sorted(entries.keys()|base.keys()):
   a=base.get(k,{});c=entries.get(k,{})
   if a==c:continue
   changes.append(dict(sample=n,variant=v,time=k,reason=a.get('reason'),new_reason=c.get('reason'),size=a.get('size'),new_size=c.get('size'),risk=a.get('risk'),new_risk=c.get('risk'),adds=a.get('adds'),new_adds=c.get('adds'),net=a.get('net'),new_net=c.get('net'),delta=c.get('net',0)-a.get('net',0)))
  dd=t['max_drawdown_rate']['rate']*100
  rows.append(dict(sample=n,symbol=sample['symbol'],variant=v,net=t['net_pnl'],delta=t['net_pnl']-b['net_pnl'],dd=dd,dd_delta=dd-b['max_drawdown_rate']['rate']*100,max_dd=t['max_drawdown']['amount'],worst=t['worst_round_net_pnl'],max_first_risk=max(z['risk'] for z in entries.values()),first=len(rr),reduced=reduced,missing=len(base)-len(common),new=len(entries)-len(common),adds=sum(z['adds'] for z in entries.values()),fees=t['fees'],unreal=t['unrealized_pnl'],warning='|'.join(q['warnings']),nonpositive=t['first_nonpositive_ms'],unchanged=equal(i,runs[n,'D12']['run_id']),run_id=i,commit=x['commit'],market=x['market_sha256']))
save('sizing-results.csv',rows);save('sizing-rounds.csv',changes)
print(set(x['warning'] for x in rows),set(x['nonpositive'] for x in rows))
for v in variants:
 a=[x for x in rows if x['variant']==v];d=[x for x in changes if x['variant']==v]
 print(v,'totals',*[sum(x[k] for x in a) for k in ['first','adds','reduced','missing','new']],'net delta, no INIT, gross positive, negative',*[round(y,3) for y in (sum(x['delta'] for x in a),sum(x['delta'] for x in a if x['sample']!='INITfull'),sum(max(0,x['delta']) for x in d),sum(min(0,x['delta']) for x in d))])
 for x in a:
  if not x['unchanged'] or x['sample']=='INITfull':print(x['sample'],*[round(x[k],3) if x[k]!=None else None for k in ['net','delta','dd','dd_delta','max_dd','worst','reduced','adds']])
