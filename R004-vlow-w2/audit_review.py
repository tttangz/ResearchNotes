"""Run in research/vlow_tail with audit_plans.py and completed output/audit-* batches."""
from audit_plans import *
import datetime,sys,statistics,math
def fmt(t):return datetime.datetime.fromtimestamp(t/1000,datetime.timezone(datetime.timedelta(hours=8))).strftime('%Y-%m-%d %H:%M')
def at(i,t):
 needle=b'"tick_timestamp":'+str(t).encode()+b','
 with path(i,'equity').open('rb') as h:
  for line in h:
   if needle in line:return json.loads(line)['total']['net_pnl']
 raise ValueError((i,t))
def assess(start,history,prices,opening,now):
 # Only completed structural confirmations seen before the decision, from lows after the risk.
 updates=[z for z in history if z['event']=='audit_upgrade' and start<z['data']['low_ms'] and z['data']['low']>z['data']['previous']]
 raised=any(z['data']['stop']>z['data']['old'] for z in updates)
 prior=max((prices[t] for t in range(opening,start,60000)),default=None)
 br=bool(updates and prior and any(prices[t]>prior for t in range(updates[0]['tick_timestamp'],now+1,60000)))
 group='multiple' if len(updates)>1 else 'breakout' if br else 'raised' if raised else 'upgrade' if updates else 'none'
 return dict(group=group,upgrades=len(updates),raised=raised,breakout=br,prior=prior,first_confirmation=fmt(updates[0]['tick_timestamp']) if updates else '')
def describe(ref,cc):
 i=ref['baseline'];n=ref['sample']
 logs=load(i,'log');trades=load(i,'trade');rr={x['position_id']:x for x in load(i,'rounds')}
 prices={};values={}
 for z in load(i,'equity'):
  t=z['tick_timestamp'];prices[t]=z['close'];values[t]=z['total']['net_pnl']
 bypos=collections.defaultdict(list);risks=collections.defaultdict(dict);seen=set()
 for z in logs:
  pos=z.get('position_id');ev=z.get('event')
  if ev=='audit_break' and (pos,z['data']['signal']) not in seen:
   seen.add((pos,z['data']['signal']));risks[pos][z['tick_timestamp']]='four'
  if ev in ('audit_upgrade','audit_candidate'):bypos[pos].append(z)
 for z in trades:
  if z['action']=='close' and z['position_bsize']>0:
   risks[z['position_id']][z['tick_timestamp']]='tail' if z['extra']['reason_trace']['key']=='ema_deviation_reduction' else 'four'
 ref['risk_rounds']=len(risks);ref['blocked_rounds']=len(set(x['position'] for x in cc))
 for c in cc:
  pos=c['position'];t=int(c['ms']);price=float(c['price']);stop=float(c['stop'])
  assert prices[t]==price and t%60000==0
  rnd=rr[pos];opening=rnd['open_ms']-60000;end=rnd['last_ms']-60000
  past=[a for a in risks[pos] if a<=t]
  hist=bypos[pos];idx=next(k for k,z in enumerate(hist) if z['event']=='audit_candidate' and z['tick_timestamp']==t)
  latest=assess(max(past),hist[:idx],prices,opening,t);first=assess(min(past),hist[:idx],prices,opening,t)
  fwd=[prices[u] for u in range(t+60000,end+1,60000)]
  signal=key(hist[idx]);later=[z['tick_timestamp'] for z in hist[idx+1:] if z['event']=='audit_candidate' and key(z)==signal and z['data']['allowed']>0]
  later_fill=any(z['action']=='open' and z['position_id']==pos and z['tick_timestamp'] in later for z in trades)
  c.update(time=fmt(t),kind='skip' if float(c['allowed'])==0 else 'trim',event=risks[pos][max(past)],last_risk=fmt(max(past)),first_risk=fmt(min(past)),first_group=first['group'],**latest,later_fill=later_fill,base_round=rnd['net_pnl'],base_end=fmt(end),closed=rnd['status']=='closed',bars=len(fwd),mfe=100*(max(fwd+[price])/price-1),mae=100*(min(fwd+[price])/price-1),touch=any(y<=stop for y in fwd))
  c['window_end_ms']=end;c['base_window']=values[end]
 return trades,rr
def compare(ref,c,run,trades,rr):
 i=ref['baseline'];j=run['run_id'];pos=c['position'];t=int(c['ms']);a=report(i);b=report(j)
 assert run['market_sha256']==ref['market'] and b['params']==dict(a['params'],pass_minute=t//60000)
 assert all(b[k]==a[k] for k in ['assumptions','actual_start_ms','actual_end_ms','leverage','usdt_num','signal_interval','raw_interval','git_commit','warmup_bars','processed_bars'])
 q=b['quality'];assert b['status']=='succeeded' and not(q['errors'] or q['gaps'] or q['warmup_gaps']) and b['warmup_bars']==600 and b['processed_bars']==b['planned_bars']
 alt=load(j,'trade')
 assert [z for z in trades if z['tick_timestamp']<t]==[z for z in alt if z['tick_timestamp']<t]
 def size(tr):return sum(z['usize'] for z in tr if z['tick_timestamp']==t and z['position_id']==pos and z['action']=='open')
 assert math.isclose(size(trades),100*float(c['allowed']),abs_tol=1e-6) and math.isclose(size(alt),100*float(c['full']),abs_tol=1e-6),(c,size(trades),size(alt))
 d=next(z for z in load(j,'rounds') if z['position_id']==pos)
 delta=d['net_pnl']-c['base_round'];total=b['total']['net_pnl']-a['total']['net_pnl']
 dd=100*(b['total']['max_drawdown_rate']['rate']-a['total']['max_drawdown_rate']['rate'])
 closed=c['closed'] and d['status']=='closed'
 c.update(run_id=j,passed_round=d['net_pnl'],passed_end=fmt(d['last_ms']-60000),both_closed=closed,extra=size(alt)-size(trades),delta=delta,window_delta=at(j,c['window_end_ms'])-c['base_window'],total_delta=total,dd_change=dd,good=closed and delta>=1 and total>0 and dd<=1,warning='|'.join(q['warnings']),nonpositive=b['total']['first_nonpositive_ms'])
def main():
 refs=read(p/'audit-baselines.csv');cases=read(p/'audit-cases.csv')
 for r in refs:
  cc=[c for c in cases if c['sample']==r['sample']]
  trades,rr=describe(r,cc)
  if 'compare' in sys.argv and cc:
   runs={x['variant']:x for x in read(Path('output','audit-'+r['sample'],'runs.csv'))}
   assert len(runs)==len(cc)
   for c in cc:compare(r,c,runs[c['case']],trades,rr)
 print('rounds',sum(x['risk_rounds'] for x in refs),sum(x['blocked_rounds'] for x in refs))
 for name in ['kind','group','first_group','event','later_fill','tag']:print(name,collections.Counter(c[name] for c in cases))
 save('audit-samples.csv',refs);save('audit-evaluated.csv' if 'compare' in sys.argv else 'audit-structure.csv',cases)
if __name__=='__main__':main()
