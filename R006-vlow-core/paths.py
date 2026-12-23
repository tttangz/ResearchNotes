"""Group rounds until both versions flat. First changed fill labels a path, not its causal PnL."""
from check import *
import datetime
def label(t):return t['extra']['reason_trace']['key']
def grouped(name,m):
 sides=[]
 for v in ['40',m]:
  x,_=load(name,v)
  tr=list(events(x,'trade'))
  sides.append((tr,list(events(x,'rounds'))))
 groups=[]
 for i,(tr,rr) in enumerate(sides):
  for r in rr:
   seq=tr[r['first_event_line']-1:r['last_event_line']]
   groups.append((r['open_ms'],r['last_ms'],i,r,seq))
 windows=[]
 for start,end,i,r,seq in sorted(groups,key=lambda u:u[:3]):
  if not windows or windows[-1][0]<start:
   windows.append([end,[[],[]],[[],[]]])
  w=windows[-1];w[0]=max(w[0],end);w[1][i].append(r);w[2][i].extend(seq)
 for _,rs,ts in windows:
  def sig(t):return (t['tick_timestamp'],label(t),t['bsize'],t['position_bsize'],t['fill_price']) if t else None
  for u,v in itertools.zip_longest(*ts):
   if sig(u)!=sig(v):break
  else:continue
  first=min((z for z in (u,v) if z),key=lambda z:z['tick_timestamp'])
  begin=min(t[0]['tick_timestamp'] for t in ts if t)
  def total(i):return sum(a['net_pnl'] for a in rs[i])
  def left(z):return z['position_bsize'] if z and z['tick_timestamp']==first['tick_timestamp'] else None
  yield dict(sample=name,version=m,entry=min(t[0]['tick_time'] for t in ts if t),first=first['tick_time'],minutes=(first['tick_timestamp']-begin)/60000,reason=label(first),old_qty=left(u),new_qty=left(v),old_rounds=len(rs[0]),new_rounds=len(rs[1]),old_net=total(0),new_net=total(1),delta=total(1)-total(0))
allrows=[]
for m in sys.argv[1:]:
 for name,_ in samples():
  rows=list(grouped(name,m))
  assert abs(sum(r['delta'] for r in rows)-(load(name,m)[1]['total']['net_pnl']-load(name,'40')[1]['total']['net_pnl']))<1e-6,name
  allrows.extend(rows)
 for g in ['history','recent','continuous']:
  s=[r for r in allrows if r['version']==m and r['sample'].startswith(g)]
  for k in sorted(set(r['reason'] for r in s)):
   z=[r for r in s if r['reason']==k]
   print(m,g,k,len(z),sum(r['delta']>1e-6 for r in z),round(sum(r['delta'] for r in z),3))
  if g=='history':
   for r in sorted(s,key=lambda r:-abs(r['delta']))[:4]:
    print(r['sample'],r['first'],round(r['delta'],3))
save('paths.csv',allrows)
