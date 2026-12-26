from pathlib import Path
import json,csv,collections,datetime
n=Path(__file__).parent
b=Path('.tmp/experiments/r009')
def time(t):return datetime.datetime.fromtimestamp(t/1000+28800,datetime.timezone.utc).strftime('%m-%d %H:%M')
def root(m,s):return Path('output/backtests')/json.loads((b/f'{m}-{s}.result').read_text())['run_id']
def lines(p,k):return map(json.loads,(p/f'backtest.{k}.jsonl').open(encoding='utf8'))
def key(e):return e['extra']['reason_trace']['key']
tail='ema_deviation_reduction'
out=[]
for m in ['U5','Ut5','Uf5','R25','R35']:
 dif=[];cnt=collections.Counter();fills=collections.Counter()
 for f in b.glob(m+'-*.result'):
  s=f.stem.split('-')[1]
  def rr(k):return {x['open_ms']:x['net_pnl'] for x in lines(root(k,s),'rounds')}
  a,c,old=rr('Base5'),rr(m),rr('A3')
  for t in a.keys()|c.keys():
   z=c.get(t,0)-a.get(t,0)
   dif.append((z,s,time(t-60000),old.get(t,0)>30))
   out.append([m,s,time(t-60000),a.get(t),c.get(t),z,old.get(t,0)>30])
  p=root(m,s)
  for e in lines(p,'trade'):
   if 'restore' in key(e): fills[e['planned_margin']]+=1
  if m!='U5':continue
  snap={x['tick_timestamp']:x['state']['v_high']['latest_confirmed_v_high'] for x in lines(p,'snapshot')}
  for x in lines(p,'log'):
   if x.get('event')!='restore_issued':continue
   t=x['tick_timestamp'];v=snap[t];h=v['high_price'];low=h-min(.12*h,max(.06*h,6*v['atr_at_high']))
   cnt['blocked' if x['data']['line']<=low else 'ok']+=1
   if s=='SKYAIUSDT' and time(t)>'12-21 15':print(time(t),h,low)
 print(m,cnt,fills,'top',max(dif),'worst',min(dif),'big',round(sum(x[0] for x in dif if x[3]),3),'exbest',round(sum(x[0] for x in dif)-max(dif)[0],3))
with (n/'I005-rounds.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['方案','币种','开仓分钟','C独占','接回版','净差','原11轮']);w.writerows(out)