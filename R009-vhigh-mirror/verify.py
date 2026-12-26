from pathlib import Path
import csv,json
n=Path(__file__).resolve().parent
b=Path('.tmp/experiments/r009')
def root(id):return Path('output/backtests')/id
for r in list(csv.reader((n/'comparison.csv').open(encoding='utf-8-sig')))[1:]:
 if r[0]!='15m':continue
 for name,i in [('full',25),('old',14)]:
  a=root(r[i]);c=root(json.loads((b/(name+'-'+r[1]+'.result')).read_text())['run_id'])
  for f in ['trade','rounds','equity']:
   file='backtest.'+f+'.jsonl'
   x=(a/file).read_bytes().replace(b'"strategy_name":"vhigh_tail"',b'"strategy_name":"r009_vhigh"')
   y=(c/file).read_bytes()
   assert x==y,(name,r[1],f,len(x),len(y))
