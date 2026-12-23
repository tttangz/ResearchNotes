from check import *
def key(t):return t['extra']['reason_trace']['key']
def sig(t):return (t['tick_timestamp'],key(t),t['bsize'],t['position_bsize'],t['fill_price'])
def result(name,m):
 x,r=load(name,m)
 t=r['total']
 tr=list(events(x,'trade'))
 tail=[i for i,z in enumerate(tr) if key(z)=='ema_deviation_reduction']
 full=[i for i in tail if not tr[i]['position_bsize']]
 assert not any(not z['position_bsize'] and key(z)=='four_window_breakdown_reduction' for z in tr)
 a=dict(sample=name,version=m,id=x.name,quality=r['quality']['status'],net=t['net_pnl'],realized=t['realized_pnl']-t['fees'],floating=t['unrealized_pnl'],fees=t['fees'],capital_dd=t['drawdown'],equity_dd=100*t['max_drawdown_rate']['rate'],nonpositive=t['first_nonpositive_ms'],trades=len(tr),tail=len(tail),tail_exit=len(full),four=sum(key(z)=='four_window_breakdown_reduction' for z in tr),rounds=t['completed_rounds'],held=t['open_rounds'])
 for i in full:
  z=tr[i];n=tr[i+1] if i+1<len(tr) else None
  exits.append(dict(sample=name,version=m,time=z['tick_time'],price=z['fill_price'],next_time=n and n['tick_time'],next_price=n and n['fill_price'],next_key=n and key(n),change_pct=n and 100*(n['fill_price']/z['fill_price']-1)))
 return a,tr
def moves(name,m):
 x,_=load(name,m)
 h=hashlib.sha256()
 for l in (x/'backtest.equity.jsonl').open('rb'):
  h.update(l.split(b',"total":')[0])
 return h.hexdigest()
exits=[];rows=[];deltas=[]
for name,_ in samples():
 b,bt=result(name,'40')
 for m in ['40','30','20','10','0']:
  if not (d/f'{name}-{m}.out').exists():continue
  a,tr=result(name,m)
  if 'verify' in sys.argv:
   a['market']=moves(name,m)
   if m=='40':fingerprint=a['market']
   assert a['market']==fingerprint,(name,m)
  rows.append(a)
  if m=='40':continue
  delta={k:a[k]-b[k] for k in ['net','realized','floating','fees','capital_dd','equity_dd','trades']}
  z=dict(sample=name,version=m,**delta,first='',old='',new='')
  for u,v in itertools.zip_longest(bt,tr):
   if u is None or v is None or sig(u)!=sig(v):
    when=min(t['tick_time'] for t in (u,v) if t)
    def detail(t):return key(t)+' '+str(t['bsize']) if t and t['tick_time']==when else ''
    z.update(first=when,old=detail(u),new=detail(v))
    break
  deltas.append(z)
if 'verify' in sys.argv:
 assert len(rows)==110
 save('runs.csv',rows);save('deltas.csv',deltas)
 if exits:save('tail-exits.csv',exits)
for g in ['history','continuous','recent']:
 for m in ['40','30','20','10','0']:
  rr=[x for x in rows if x['sample'].startswith(g) and x['version']==m]
  if not rr:continue
  print(g,m,len(rr),*[round(sum(x[k] for x in rr),3) for k in ['net','realized','floating','fees','tail_exit']],round(max(x['equity_dd'] for x in rr),2))
print('exits',len(exits))
for z in deltas:
 if z['version']=='10' and z['first']:print(z['sample'],round(z['net'],3),round(z['equity_dd'],2),z['first'],z['new'].split(' ')[0])
