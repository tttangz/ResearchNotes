from run import *
import csv,hashlib,collections,itertools
commits=['6e77b6c2b535dda3d2f302f1db0e7a62028c0a8b','ce4e4e52b8a001b0906309d4400e88e0146012a7']
def save(file,rows):
 with (p/file).open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
  w.writeheader()
  w.writerows(rows)
def load(name,m):
 out=read(d/f'{name}-{m}.out')
 root=Path('output/backtests')/out['run_id']
 r=read(root/'backtest.report.json')
 q=r['quality']
 base=m=='base'
 assert r['status']=='succeeded' and r['git_commit']==commits[not base] and r['run_id']==out['run_id']
 assert not(q['errors'] or q['gaps'] or q['warmup_gaps'] or q['missing_signal_reasons']) and r['warmup_bars']==600 and r['processed_bars']==r['planned_bars'],(name,q)
 assert (r['usdt_num'],r['leverage'],r['max_steps'],r['raw_interval'],r['signal_interval'])==(100,10,10,'1m','15m')
 expected=read(p/'base.json')['params']
 if not base:expected['initial_core_ratio']=int(m)/100
 assert r['params']==expected
 return root,r
def events(root,k):
 with (root/f'backtest.{k}.jsonl').open('rb') as f:
  for l in f:
   x=json.loads(l)
   for key in ['strategy_name','run_id','log_timestamp']:x.pop(key,None)
   yield x
def verify():
 rows=[]
 for name,_ in samples():
  x,a=load(name,'base')
  y,b=load(name,'40')
  for k in ['total','quality','actual_start_ms','actual_end_ms','warmup_start_ms']:
   assert a[k]==b[k],(name,k)
  row=dict(sample=name,base=x.name,C40=y.name)
  for k in ['rounds','equity']:
   data=(x/f'backtest.{k}.jsonl').read_bytes()
   assert data==(y/f'backtest.{k}.jsonl').read_bytes(),(name,k)
   row[k]=data.count(b'\n')
  for k in ['trade','snapshot']:
   u,v=list(events(x,k)),list(events(y,k))
   assert u==v,(name,k)
   row[k]=len(u)
  rows.append(row)
 save('equivalence.csv',rows)
 print(len(rows),[sum(r[k] for r in rows) for k in ['rounds','equity','trade','snapshot']])
if __name__=='__main__':verify()
