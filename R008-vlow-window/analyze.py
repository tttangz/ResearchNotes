import pathlib as p,json,csv,datetime as dt,collections as c
a=p.Path(__file__).parent
def read(f):return list(csv.DictReader(open(f,encoding='utf-8-sig')))
def save(name,rs):
 with open(a/(name+'.csv'),'w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rs[0]);w.writeheader();w.writerows(rs)
def tm(t):return dt.datetime.utcfromtimestamp(t/1000+28800).isoformat(' ')
def seq(d,k):
 for l in open(d/('backtest.'+k+'.jsonl'),encoding='utf8'):yield json.loads(l)
def key(t):return t['extra']['reason_trace']['key']
A,B=[{r['name']:r for r in read(a/(v+'-runs.csv'))} for v in 'AB']
lots=read('.tmp/all.csv')
audit=[];signals=[];paths=[];results=[];pairs=[]
for name in sorted(A):
 assert A[name]['market_sha256']==B[name]['market_sha256']
 ids=[x[name]['run_id'] for x in (A,B)]
 pairs.append(dict(group='hour' if '1H' in name else 'quarter',name=name,a=ids[0],b=ids[1]))
 ds=[p.Path('output/backtests')/i for i in ids]
 rr=[json.load(open(d/'backtest.report.json')) for d in ds]
 for k in 'params exchange symbol product_type leverage usdt_num raw_interval signal_interval warmup_start_ms warmup_bars actual_start_ms actual_end_ms processed_bars'.split():assert rr[0][k]==rr[1][k],k
 row=dict(sample=name,period=rr[0]['signal_interval'])
 for v,r in zip('AB',rr):
  t=r['total']
  for k,x in zip(['net','realized_after_fee','float','dd_pct','fees'],[t['net_pnl'],t['realized_pnl']-t['fees'],t['unrealized_pnl'],100*t['max_drawdown_rate']['rate'],t['fees']]):row[v+'_'+k]=x
 row['delta']=row['B_net']-row['A_net']
 ll=[l for l in lots if l['ID']==ids[1]]
 assert abs(sum(float(l['净贡献']) for l in ll)-row['B_net'])<1e-6
 bytime={(l['原始K时间'],l['原因']):l for l in ll}
 issued={};live={};wins={};closes={};old=set()
 for x in seq(ds[0],'snapshot'):
  ts=x['candle_timestamp'];s=x['state']
  for typ,q in [('首仓',s['normal_entry']['signals']['dynamic_window_breakout']),('加仓',s['adds']['window_signal'])]:
   if q and q['timestamp']==ts:old.add((ts,typ))
 for x in seq(ds[1],'snapshot'):
  ts=x['candle_timestamp'];s=x['state'];closes[ts]=x['frame']['kline']['close'];n=s['normal_entry'];b=s['adds']
  for typ,q,w in [('首仓',n['signals']['dynamic_window_breakout'],n['dynamic_window']),('加仓',b['window_signal'],b['window'])]:
   if not q:continue
   live[ts+x['strategy_interval_ms'],typ]=q['timestamp']
   if q['timestamp']!=ts or not w:continue
   wins[ts,typ]=w
   if w['buckets']<=10:continue
   assert .55<w['recovery_ratio']<1 and w['buckets']<=15
   issued[ts,typ]=dict(sample=name,period=row['period'],type=typ,A_same_signal=(ts,typ) in old,signal=tm(ts),bars=w['buckets'],H=tm(w['left_timestamp']),L=tm(w['extreme_timestamp']),ratio=w['recovery_ratio'],line=q['line'],fill='',price='',lot_net='',realized='',floating='',mae='',mfe='',minutes='',same_A='')
 step=900000 if row['period']=='15m' else 3600000
 ev=c.defaultdict(lambda:[[],[]])
 for i,d in enumerate(ds):
  for t in seq(d,'trade'):
   tick=t['tick_timestamp'];ev[tick][i].append(t)
   if i!=1 or key(t) not in ['v_low_first_entry_breakout','breakout_add']:continue
   typ='加仓' if key(t)=='breakout_add' else '首仓'
   sig=live[tick//step*step,typ]
   w=wins[sig,typ]
   future=[closes.get(tick//step*step+j*step) for j in range(4)]
   l=bytime[t['tick_time'],key(t)]
   audit.append(dict(sample=name,period=row['period'],type=typ,fill=tm(tick),bars=w['buckets'],low=w['low'],threshold=w['threshold'],age_L=(sig-w['extreme_timestamp'])//step,close4=future,below_L=int(min(future)<w['low']) if None not in future else '',below_line=int(min(future)<w['threshold']) if None not in future else '',net=l['净贡献'],same_order=any(key(z)==key(t) and z['bsize']==t['bsize'] and z['fill_price']==t['fill_price'] for z in ev[tick][0])))
   if (sig,typ) not in issued:continue
   u=issued[sig,typ];l=bytime[t['tick_time'],key(t)]
   assert not u['fill']
   u.update(fill=tm(tick),price=t['fill_price'],lot_net=float(l['净贡献']),realized=float(l['已实现净额']),floating=float(l['期末浮盈']),mae=l['MAE%'],mfe=l['MFE%'],minutes=l['持有分钟'],same_A=any(key(z)==key(t) for z in ev[tick][0]))
 signals.extend(issued.values())
 for typ in ['首仓','加仓']:
  us=[u for u in issued.values() if u['type']==typ]
  row[typ+'资格']=len(us);row[typ+'成交']=sum(bool(u['fill']) for u in us)
 results.append(row)
 pos=[0,0];pnl=[0,0];trace=[[],[]];first='';start=None;delta=0
 for tick,(aa,bb) in sorted(ev.items()):
  if not start:start=tm(tick)
  for i,tt in enumerate([aa,bb]):
   for t in tt:
    pos[i]=t['position_bsize'];pnl[i]+=t.get('pnl',0)-t['fee']
    trace[i].append(f"{tm(tick)} {key(t)} {t['fill_price']} x{t['bsize']:.6f}")
  if not first and trace[0]!=trace[1]:first=tm(tick)
  if not any(pos) or tick==max(ev):
   if any(pos):
    for i,r in enumerate(rr):pnl[i]+=r['total']['unrealized_pnl']
   diff=pnl[1]-pnl[0];delta+=diff
   if first:paths.append(dict(sample=name,start=start,first=first,end='期末' if any(pos) else tm(tick),A=pnl[0],B=pnl[1],delta=diff,A_path=' | '.join(trace[0]),B_path=' | '.join(trace[1])))
   start=None;first='';trace=[[],[]];pnl=[0,0]
 assert abs(delta-row['delta'])<1e-6,(name,delta,row)
 print(name,round(row['delta'],3),len(issued),flush=True)
save('audit',audit);save('results',results);save('signals',signals);save('paths',sorted(paths,key=lambda r:-abs(r['delta'])));save('pairs',pairs)

