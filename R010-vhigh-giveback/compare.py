from pathlib import Path
import json,csv,hashlib,re,collections
n=Path(__file__).resolve().parent
b=Path('.tmp/experiments/r010')
def out(file,rows):
 with (n/(file+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
def path(f):return Path('output/backtests')/json.loads(f.read_bytes())['run_id']
runs=[['mode','symbol','id','net','dd%','trades','tail','restore','hash']]
summary=[['mode','net','dd%','worst%','trades','rounds','tail','restore']]
pn={};rr={}
for i,name in enumerate(['Base','Light','Heavy','Both']):
 pn[name]={};rr[name]={}
 changes=collections.defaultdict(float);worst=0;counts=collections.Counter();ev=nr=0
 for f in sorted(b.glob(name+'-*.result')):
  s=f.stem.split('-')[1];p=path(f);old=path(b.parent/'r009'/('Free7-'+s+'.result'))
  def read(k):return (p/('backtest.'+k)).read_bytes()
  d=json.loads(read('report.json'));t=d['total']
  assert d['git_commit'].startswith('5ae2f8e') and d['params']['giveback_mode']==i and d['processed_bars']==d['planned_bars'] and not any(d['quality'][k] for k in ['gaps','errors','warmup_gaps'])
  if not i:
   for k in ['trade.jsonl','rounds.jsonl','equity.jsonl']: assert read(k)==(old/('backtest.'+k)).read_bytes().replace(b'r009_vhigh',b'r010_vhigh'),(s,k)
  h=hashlib.sha256();prev=0
  points=re.findall(rb'"time_ms":(\d+),"close":([^,]+),"total":\{[^\n]*?"net_pnl":([^,]+)',read('equity.jsonl'))
  assert len(points)==d['processed_bars']
  for ts,pr,z in points:
   h.update(ts+b','+pr+b'\n');v=float(z);changes[int(ts)]+=v-prev;prev=v
  if i:assert h.hexdigest()==next(a[-1] for a in runs if a[1]==s)
  net=t['net_pnl'];pn[name][s]=net;assert abs(prev-net)<1e-6
  c=collections.Counter(x['extra']['reason_trace']['key'] for x in map(json.loads,read('trade.jsonl').splitlines()))
  counts.update(c);dd=t['max_drawdown_rate']['rate']*100;worst=max(dd,worst);ev+=d['trade_event_count'];nr+=t['completed_rounds']
  for x in map(json.loads,read('rounds.jsonl').splitlines()):rr[name][s,x['open_ms']]=x['net_pnl']
  runs.append([name,s,p.name,net,dd,d['trade_event_count'],c['ema_deviation_reduction'],c['new_v_high_restore'],h.hexdigest()])
 assert len(pn[name])==15
 eq=peak=1500;draw=0
 for ts,z in sorted(changes.items()):
  eq+=z;peak=max(peak,eq);draw=max(draw,100*(1-eq/peak))
 row=[name,sum(pn[name].values()),draw,worst,ev,nr,counts['ema_deviation_reduction'],counts['new_v_high_restore']]
 summary.append(row);print(row)
out('runs',runs);out('summary',summary)
diff=[['symbol','Base','Light','Heavy','Both','delta']]
for s in pn['Base']:
 a=[v[s] for v in pn.values()];diff.append([s,*a,a[-1]-a[0]])
 if max(a)-min(a)>1e-6:print(s,*[round(x-a[0],3) for x in a[1:]])
out('diff',diff)
for name in ['Light','Heavy','Both']:
 a=rr['Base'];z=rr[name];delta=sorted((z[k]-a[k],k) for k in a.keys()&z.keys() if abs(z[k]-a[k])>1e-6)
 print(name,len(a.keys()^z.keys()),len(delta),sum(x>0 for x,k in delta),delta[:1],delta[-1:])
