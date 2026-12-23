from check import *
rows=[]
for name,entry in [('history-INITfull','2026-12-17 01:47:00'),('history-N4','2026-10-05 01:48:00')]:
 for m in ['40','30','20','10','0']:
  if not (d/f'{name}-{m}.out').exists():continue
  x,r=load(name,m)
  tr=list(events(x,'trade'))
  rr,=[z for z in events(x,'rounds') if tr[z['first_event_line']-1]['tick_time']==entry]
  seq=tr[rr['first_event_line']-1:rr['last_event_line']]
  last=next(z for z in seq if z['extra']['reason_trace']['key']=='ema_deviation_reduction')
  first=seq[0]
  prior=first['all_pnl']-first['all_fee']+first['fee']
  sold=next(z['data'] for z in events(x,'log') if z.get('event')=='small_tail_triggered' and z['tick_timestamp']==last['tick_timestamp'])
  row=dict(sample=name,version=m,entry=entry,tail=last['tick_time'],protected=sold['reserved_steps'],sold=sold['steps'],left=sold['filled_steps']-sold['steps'],net=rr['net_pnl'],exit=seq[-1]['tick_time'],stop='',projected_after_one='',added='')
  if name=='history-INITfull':
   stop=next(z['data']['full_close_price'] for z in events(x,'log') if z.get('event')=='stop_anchor_updated' and z['tick_timestamp']==1797492600000)
   assert next(z for z in events(x,'snapshot') if z['tick_timestamp']==1797492600000)['state']['round']['budget_active']
   assert not any(last['tick_time']<z['tick_time']<'2026-12-17 15:39:00' for z in seq)
   before=last['all_pnl']-last['all_fee']-prior+last['position_bsize']*(stop-first['fill_price'])
   after=before-100*(1-stop/.20316)
   row.update(stop=stop,projected_after_one=after,added=any(t['tick_time']=='2026-12-17 15:39:00' for t in seq))
   assert (after>=-4)==row['added']
  rows.append(row)
  print(name,m,*[round(row[k],3) for k in ['protected','left','net']],row['projected_after_one'])
save('cases.csv',rows)
