from pathlib import Path
import csv,json,datetime as dt
N=Path(__file__).resolve().parent
D=Path('output/backtests')
def get(p):return json.loads(p.read_text(encoding='utf8'))
def read(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def fmt(t):return dt.datetime.fromtimestamp(t/1000,dt.timezone(dt.timedelta(hours=8))).strftime('%m-%d %H:%M')
def log(d,k):return [json.loads(l) for l in open(d/f'backtest.{k}.jsonl',encoding='utf8') if k!='log' or 'budget_released' in l]
rows=[];diff=[];hashes={};base={};common={}
runs=read('output/i020/runs.csv')
assert len(runs)==4
for j in sorted(runs,key=lambda x:x['variant']):
 c,v=j['name'],j['variant'];d=D/j['run_id']
 r=get(d/'backtest.report.json');t=r['total']
 assert j['status']=='succeeded' and r['warmup_bars']==600 and not any(r['quality'][k] for k in ['errors','gaps','warmup_gaps'])
 assert hashes.setdefault(c,j['market_sha256'])==j['market_sha256']
 params=r['params'].copy();assert params.pop('release_on_new_low_signal')==(2 if v=='Q1N' else 0)
 assert common.setdefault('params',params)==params and params['budget_expiry_bars']==0 and params['first_budget_ratio']==.2 and params['round_budget_ratio']==.04
 eq=log(d,'equity')
 assert [e['tick_timestamp'] for e in eq]==list(range(r['actual_start_ms'],r['actual_end_ms'],60000))
 overlap=eq[719]['total']['equity']-100 if c=='SKYAI' else 0
 rr={x['open_ms']:x['net_pnl'] for x in log(d,'rounds')}
 assert abs(sum(rr.values())-t['net_pnl'])<1e-6
 if v=='B20':base[c]=rr
 else:
  for tm in sorted(rr.keys()|base[c].keys()):
   a,b=base[c].get(tm,0),rr.get(tm,0)
   if abs(b-a)>1e-7:diff.append(dict(coin=c,opened=fmt(tm),base=a,test=b,delta=b-a))
 a=dict(coin=c,v=v,net=t['net_pnl'],mark=t['unrealized_pnl'],dd=t['max_drawdown_rate']['rate']*100,overlap=overlap,after=t['net_pnl']-overlap,wins=t['winning_rounds'],losses=t['losing_rounds'],release=len(log(d,'log')),worst=t['worst_round_net_pnl'],best=t['best_round_net_pnl'],run=j['run_id'],market=j['market_sha256'])
 rows.append(a);print(list(a.values())[:-2])
for name,data,keys in [('results',rows,list(rows[0])),('diff',diff,['coin','opened','base','test','delta'])]:
 with open(N/('I020-'+name+'.csv'),'w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=keys,lineterminator='\n');w.writeheader();w.writerows(data)
print(diff)
