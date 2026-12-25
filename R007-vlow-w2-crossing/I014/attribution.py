"""From TDealBot/research/vlow_tail run python -X utf8 ../../../ResearchNotes/R007-vlow-w2-crossing/I014/attribution.py"""
import csv,json,datetime as dt
from pathlib import Path
d=Path(__file__).resolve().parent
def rows(f):
    with (d/(f+'.csv')).open(encoding='utf8') as h:return list(csv.DictReader(h))
def save(f,items):
    with (d/(f+'.csv')).open('w',encoding='utf8',newline='') as h:
        w=csv.DictWriter(h,fieldnames=items[0]); w.writeheader(); w.writerows(items)
def tm(t):
    return dt.datetime.fromtimestamp(t/1000,dt.timezone(dt.timedelta(hours=8))).strftime('%m-%d %H:%M')
a='P4-N50'
b=a+'-B'
runs={(x['sample'],x['version']):x for x in rows('runs')}
def read(k,v,f):
    with (Path('output/backtests')/runs[k,v]['run_id']/('backtest.'+f+'.jsonl')).open('rb') as h:yield from map(json.loads,h)
episodes=[x for x in rows('episodes') if x['version']==b]
out=[]
for k in dict.fromkeys(x['sample'] for x in episodes):
    seg=[x for x in episodes if x['sample']==k]
    eq={x['time_ms']:x for x in read(k,b,'equity')}
    snaps={v:{x['tick_timestamp']:x['state']['round']['loss_streak'] for x in read(k,v,'snapshot')} for v in (a,b)}
    triggers={};risk=None
    for x in read(k,b,'log'):
        ev=x.get('event'); t=x.get('tick_timestamp'); data=x.get('data')
        if ev=='small_tail_created':start=t+60000
        if ev=='cooling_budget_exceeded':risk=data
        if ev=='small_tail_cooled':
            cooled=t
            assert data['closed_bar']+900000==t
            if risk is None or risk['closed_bar']!=data['closed_bar']:continue
            z=eq[t]['long']
            assert abs(z['round_net_pnl']+z['position_bsize']*(risk['stop']-eq[t]['close'])-risk['net'])<1e-6
            peak=max(eq[i]['long']['unrealized_pnl'] for i in range(start,t+1,60000))
            rec=dict(sample=k,cooling=tm(t),created=tm(start),position=x['position_id'],filled=risk['filled'],peak_float=peak,floating=z['unrealized_pnl'],realized=z['round_net_pnl']-z['unrealized_pnl'],round_net=z['round_net_pnl'],projected=risk['net'],price=eq[t]['close'],stop=risk['stop'],line=data['stop'],ratio=data['old_ratio'],fill='',steps='',delay_min='',episode='')
            out.append(rec)
        if ev=='frozen_tail_triggered':
            assert rec['position']==x['position_id'] and rec['line']==data['line'] and not rec['fill']
            fill=t+60000
            rec.update(fill=tm(fill),steps=data['steps'],delay_min=(fill-cooled)//60000)
            hit=[y for y in seg if int(y['first_ms'])<=fill<=int(y['to_ms'])]
            assert len(hit)==1
            rec['episode']=hit[0]['first_diff']
            triggers[fill]=rec
    for y in seg:
        first=int(y['first_ms'])
        rr=triggers.get(first)
        y['cause']='frozen' if rr else 'entry'
        y['n_fills']=sum(int(y['first_ms'])<=j<=int(y['to_ms']) for j in triggers)
        for v in (a,b):
            ss=snaps[v]
            y[v+'_streak']=ss[max(t for t in ss if t<first)]
        for key in ('cooling','filled','peak_float','floating','realized','round_net','projected','steps','delay_min'):
            y[key]=rr[key] if rr else ''
        if not rr or y['n_fills']!=1:print(k,y['first_diff'],y['n_fills'],y[a+'_streak'],y[b+'_streak'],y['delta'])
assert len(out)==69 and len(episodes)==29 and sum(bool(x['fill']) for x in out)==28
save('cooling_events',out);save('attribution',episodes)


direct=[y for y in episodes if y['cause']=='frozen']
assert len(direct)==27 and abs(sum(float(y['delta']) for y in episodes)+3.200947270184102)<1e-6
groups=[]
def group(label,subset):
    parts=[float(y['delta']) for y in subset]
    groups.append(dict(group=label,n=len(parts),positive=sum(v>0 for v in parts),delta=sum(parts),
        excluding_skyai_era=sum(float(y['delta']) for y in subset if y['sample'] not in ('SKYAI','ERA'))))
for key,cut in [('realized',0),('filled',3),('peak_float',20),('floating',10)]:
    for flag in [True,False]:
        op=('>' if flag else '<=') if key=='realized' else ('>=' if flag else '<')
        group(f'{key}{op}{cut}',[y for y in direct if ((float(y[key])>cut) if key=='realized' else (float(y[key])>=cut))==flag])
for limit in (4,6,7,8,9,10,12):
    group(f'projected < -{limit}',[y for y in direct if float(y['projected']) < -limit])
for paid in (True,False):
    for deep in (True,False):
        group(f'positive_realized={paid} deep_loss_over_8={deep}',[y for y in direct if (float(y['realized'])>0)==paid and (float(y['projected']) < -8)==deep])
save('groups',groups)
