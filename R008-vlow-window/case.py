import csv,json,pathlib as p
for root in [p.Path('.tmp/original')]+[p.Path(next(csv.DictReader(open(f)))['result_dir']) for f in p.Path('output/batches').glob('*-case/runs.csv')]:
 z=[json.loads(l) for l in open(root/'backtest.snapshot.jsonl')]
 j=next(i for i,x in enumerate(z) if x['frame']['kline']['time'].endswith('23:15:00'))
 x=z[j];s=x['state']['normal_entry']
 print(root.name,s['dynamic_window'],s['signals'],s['blockers'])
 for n in [10,11]:
  k=[u['frame']['kline'] for u in z[j-n+1:j+1]]
  l=min(range(n),key=lambda i:k[i]['low'])
  print(n,k[l]['time'],max(((max(r['open'],r['close'])-k[l]['low'])/(k[-1]['close']-k[l]['low']),r['time']) for r in k[:l+1]))
 for l in open(root/'backtest.trade.jsonl'):
  t=json.loads(l);print(t['tick_time'],t['fill_price'],t['extra']['reason_trace']['key'])
