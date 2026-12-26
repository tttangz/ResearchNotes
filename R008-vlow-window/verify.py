import csv,pathlib as p,json,sys
a=p.Path(__file__).parent
def rows(f):return list(csv.DictReader(open(f,encoding='utf-8-sig')))
hist={x['sample']:x for x in rows(a.parent/'R007-vlow-w2-crossing/I020/results.csv') if x['version']=='P4-N50-A8plus'}
for v in sys.argv[1:]:
 rs=sum([rows(f/'runs.csv') for f in p.Path('output/batches').glob(v+'-*')],[])
 assert len(rs)==len(hist)==19
 for r in rs:
  d=p.Path(r['result_dir']);h=hist[r['name']]
  t=json.load(open(d/'backtest.report.json'))
  assert r['status']==t['status']=='succeeded' and t['run_id']==r['run_id'] and t['git_commit']==r['commit'] and len(list(d.glob('backtest.*')))==6
  if h['market_sha256']!=r['market_sha256'] or abs(float(h['net'])-float(r['net_pnl']))>1e-7: print(r['name'],h['market_sha256']==r['market_sha256'],h['net'],r['net_pnl'])
  r.pop('result_dir')
 with open(a/(v+'-runs.csv'),'w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rs[0]);w.writeheader();w.writerows(rs)
