import csv,sys,collections,datetime as dt,pathlib as p
a=p.Path(__file__).parent
def rd(n):return list(csv.DictReader(open(a/(n+'.csv'),encoding='utf-8-sig')))
def total(r,k):return round(sum(float(t[k]) for t in r),4)
for per in ['15m','1h','all']:
 r=[x for x in rd('results') if per=='all' or x['period'].lower()==per]
 print(per,len(r),[total(r,k) for k in ('A_net','B_net','A_realized_after_fee','B_realized_after_fee','A_float','B_float','delta')],sum(float(t['B_dd_pct'])>float(t['A_dd_pct']) for t in r))
 for typ in ['首仓','加仓']:
  ss=[x for x in rd('signals') if x['type']==typ and (per=='all' or x['period'].lower()==per)]
  u=[x for x in ss if x['fill']]
  print(typ,len(ss),len(u),sum(x['same_A']=='True' for x in u),[(len(y),total(y,'lot_net')) for y in [[x for x in u if float(x['lot_net'])>0],[x for x in u if float(x['lot_net'])<=0],u,[x for x in u if x['sample']!='BLESS']]])
for t in rd('paths')[:13]:
 print(t['sample'],t['first'],round(float(t['delta']),2),t['A_path'].count('|'),t['B_path'].count('|'))
for t in rd('signals'):
 if t['fill'] and (t['sample'] in ['INIT','RIVER'] or abs(float(t['lot_net']))>4):print(t['sample'],t['type'],t['bars'],t['fill'],round(float(t['lot_net']),2),t['minutes'])
for t in ['首仓','加仓']:
 for long in [True,False]:
  r=[x for x in rd('audit') if x['period']=='15m' and x['type']==t and (int(x['bars'])>10)==long and x['below_L']!='']
  print(t,long,len(r),total(r,'below_L'),total(r,'below_line'),sum(float(x['net'])<0 for x in r),sum(x['same_order']=='True' for x in r))
print('overlap',[(x['sample'],x['signal']) for x in rd('signals') if x['A_same_signal']=='True'])
print('same',[(x['sample'],x['fill']) for x in rd('audit') if int(x['bars'])>10 and x['same_order']=='True'])
print('ages',[(x['sample'],x['age_L'],x['below_L'],x['below_line'],round(float(x['net']),2)) for x in rd('audit') if int(x['bars'])>10 and x['type']=='首仓'])
