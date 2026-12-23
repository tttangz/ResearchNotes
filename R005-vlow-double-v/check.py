"""Run in research/vlow_tail after run.py. Compare complete independent replays."""
from run import d,p,a,read,samples
from pathlib import Path
import json,csv,hashlib,itertools,collections,sys
def table(path):
 with path.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def save(name,rows):
 with (p/name).open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
  w.writeheader();w.writerows(rows)
def lines(root,k,needle=b''):
 with (root/f'backtest.{k}.jsonl').open('rb') as f:
  for l in f:
   if needle in l:yield json.loads(l)
def action(t):
 if t is None:return ''
 return t['extra']['reason_trace']['key']
def sig(t):
 if t:return (t['tick_timestamp'],action(t),t['fill_price'],t['bsize'],t['position_bsize'])
def first(tr,base):
 for l,r in itertools.zip_longest(base,tr):
  if sig(l)!=sig(r):
   when=min(t['tick_time'] for t in (l,r) if t)
   return when,action(l) if l and l['tick_time']==when else '',action(r) if r and r['tick_time']==when else ''
 return '','',''
def inspect(name,m):
 out=read(d/f'{name}-{m}.out')
 root=Path(out['result_dir'])
 r=read(root/'backtest.report.json')
 assert r['run_id']==out['run_id'] and r['status']=='succeeded' and r['git_commit']=='89409694f009d3c9f15d57b081a75a8d3d53e294'
 q=r['quality']
 assert not(q['errors'] or q['gaps'] or q['warmup_gaps'] or q['missing_signal_reasons']) and r['warmup_bars']==600 and r['processed_bars']==r['planned_bars']
 assert r['params']==dict(read(a/'I024-template.json')['params'],pair_mode=m)
 tr=list(lines(root,'trade'));rr=list(lines(root,'rounds'))
 fills=list(lines(root,'log',b'"event":"r005_fill"'))
 assert [(z['tick_timestamp'],z['data']['tag']) for z in fills]==[(t['tick_timestamp'],action(t)) for t in tr if action(t) in ('double_v_shape_add','double_v_neckline_add')]
 used=set();lefts=set();counts=collections.Counter()
 for z in fills:
  f=z['data'];key=(f['left'],f['peak'],f['tag'])
  stage='shape' if 'shape' in f['tag'] else 'neck'
  counts[stage]+=1
  repeat=key in used
  extra=stage=='shape' and f['left'] in lefts
  if repeat:counts[stage+'_repeat']+=1
  if extra:counts['left_repeat']+=1
  assert not (m==3 and extra or m==4 and stage=='shape' and repeat or m==6 and repeat)
  if stage=='shape':lefts.add(f['left'])
  used.add(key)
  if m==0 and (repeat or extra):
   t=next(t for t in tr if t['tick_timestamp']==z['tick_timestamp'] and action(t)==f['tag'])
   dup.append(dict(sample=name,time=t['tick_time'],position=t['position_id'],same_peak=repeat,**f))
 h=hashlib.sha256()
 for t in lines(root,'equity'):h.update(f"{t['tick_timestamp']} {t['close']}\n".encode())
 row=dict(sample=name,mode=m,run_id=r['run_id'],commit=r['git_commit'],price_sha256=h.hexdigest(),net=out['net_pnl'],dd=100*out['max_drawdown_rate'],trades=len(tr),rounds=len(rr),warning='|'.join(q['warnings']),**{k:counts[k] for k in ['shape','neck','shape_repeat','neck_repeat','left_repeat']})
 return row,tr,rr,r
ref={x['group']+'-'+x['sample']:x for x in table(a/'I021-results.csv')}
rows=[];dup=[];changes=[]
for name,_ in samples():
 if not all((d/f'{name}-{m}.out').exists() for m in [0,4,6,3]):
  if 'partial' in sys.argv:continue
  raise ValueError(name)
 for m in [0,4,6,3]:
  row,tr,rr,r=inspect(name,m)
  if m==0:
   base,bt,br,b=row,tr,rr,r
   assert abs(row['net']-float(ref[name]['Q1W']))<1e-8 and abs(row['dd']-float(ref[name]['Q1W_dd']))<1e-8,name
  assert row['price_sha256']==base['price_sha256'] and all(r[k]==b[k] for k in ['assumptions','leverage','usdt_num','signal_interval','actual_start_ms','actual_end_ms'])
  if m==4:four_tr,four_rr,four_root=tr,rr,Path('output/backtests')/row['run_id']
  if m==6:assert tr==four_tr and rr==four_rr and (four_root/'backtest.equity.jsonl').read_bytes()==(Path('output/backtests')/row['run_id']/'backtest.equity.jsonl').read_bytes()
  when,old,new=first(tr,bt)
  row['same_as_4']= (tr==four_tr and rr==four_rr) if m in (3,6) else ''
  if m in (3,6) and not row['same_as_4']: print('vs 4',name,m,first(tr,four_tr))
  row.update(delta=row['net']-base['net'],dd_change=row['dd']-base['dd'],first_diff=when,original=old,replacement=new)
  rows.append(row)
  if not when:assert br==rr and b['total']==r['total']
  if when:
   print(name,m,round(row['delta'],4),round(row['dd_change'],4),when,old,new)
   for x,y in itertools.zip_longest(br,rr):
    if x and y and x["position_id"]==y["position_id"] and x["net_pnl"]==y["net_pnl"]:continue
    changes.append(dict(sample=name,mode=m,base_position=x and x['position_id'],position=y and y['position_id'],base_net=x and x['net_pnl'],net=y and y['net_pnl']))
print(len(rows),len(dup),collections.Counter((z['tag'],z['same_peak']) for z in dup))
if 'partial' not in sys.argv:
 assert len(rows)==88
 save('I001-runs.csv',rows);save('I001-repeats.csv',dup);save('I001-rounds.csv',changes)
