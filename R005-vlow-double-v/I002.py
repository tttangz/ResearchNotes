import json,datetime,collections,pathlib
d=pathlib.Path('output/backtests/500417b67a8b6eb22bc1457efca5ea51')
def load(k):return list(map(json.loads,(d/('backtest.'+k+'.jsonl')).open('rb')))
def tm(t):return datetime.datetime.fromtimestamp(t/1000,datetime.timezone(datetime.timedelta(hours=8))).strftime('%d %H:%M') if t else '-'
log=load('log')
L=[l for l in log if '17 '<=tm(l.get('tick_timestamp'))<'19 ']
K={z['frame']['kline']['timestamp']:z['frame']['kline'] for z in load('snapshot')}
V=[(l['tick_timestamp'],l['data']['structure']) for l in L if l['event']=='structure_confirmed']
prev=next(l['data']['previous'] for l in L if l['event']=='first_entry_qualified')
"""Run in research/vlow_tail. Read only the R005-001 baseline."""
import csv,statistics
p=pathlib.Path(__file__).resolve().parent
report=json.loads((d/'backtest.report.json').read_bytes())
assert report['params']['pair_mode']==0 and report['status']=='succeeded' and report['symbol']=='SKYAIUSDT'
assert len(V)==11
def save(name,rows):
 with (p/name).open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
  w.writeheader(); w.writerows(rows)
T=[z for z in load('trade') if '17 '<=tm(z['tick_timestamp'])<'19 ' and z['action']=='open']
out=[];ev=[]
for i,(t,x) in enumerate(V):
 a=prev if i==0 else V[i-1][1]
 lo=x['timestamp'];v=x['price'];u=a['price']
 assert K[lo]['low']==v and lo-a['timestamp']==(x['index']-a['index'])*900000
 h=max((k for j,k in K.items() if a['timestamp']<j<lo),key=lambda k:k['high'])
 H=h['high']
 near=min(range(i),key=lambda j:abs(V[j][1]['price']-v)) if i else None
 end=V[i+1][0] if i<10 else t+2700000
 ls=[z for z in L if t<=z['tick_timestamp']<end]
 br=next((z['tick_timestamp'] for z in ls if z['event']=='structure_broken' and z['data']['low_timestamp']==lo),None)
 pair=next((z['data'] for z in ls if z['event'] in ('add_pending','first_entry_pending')),None)
 pairL=pairH=pairT=above=''
 if pair:
  assert pair['v_low_timestamp']==lo
  pairL=next(j+1 for j,(_,y) in enumerate(V) if y['timestamp']==pair['previous_v_low_timestamp'])
  pairH=pair['neckline_high'];stamp=lo+(pair['neckline_bar_index']-x['index'])*900000
  assert K[stamp]['high']==pairH
  pairT=tm(stamp)
  above=next((tm(j+900000) for j,k in K.items() if t-900000<=j<(br or end) and k['close']>pairH),'')
 for z in ls:
  if z['event'] not in ('first_entry_qualified','add_qualified'):continue
  f=z['data'];origin=f.get('v_low_timestamp') or f.get('low_timestamp') or f.get('structure',{}).get('timestamp')
  assert origin==lo or f['source']=='dynamic_window'
  ev.append(dict(id=i+1,time=tm(z['tick_timestamp']),event=z['event'],source=f['source'],price=f.get('breakout_price') or f.get('line'),steps='',binding='direct' if origin else 'time_only'))
 for z in T:
  if t<=z['tick_timestamp']<end:
   ev.append(dict(id=i+1,time=tm(z['tick_timestamp']),event='fill',source=z['extra']['reason_trace']['key'],price=z['fill_price'],steps=round(z['planned_margin']/10,5),binding='time_only' if z['extra']['reason_trace']['key']=='breakout_add' else 'direct'))
 out.append(dict(id=i+1,low_time=tm(lo),confirm=tm(t),price=v,strong_left=x['strong_left'],strong_right=x['strong_right'],sources='+'.join(x['confirm_sources']),bars=x['index']-a['index'],delta=round(v-u,5),pct=round((v/u-1)*100,4),delta_atr=round((v-u)/a['atr20'],3),peak_time=tm(h['timestamp']),peak=H,left_height=round((H-u)/a['atr20'],3),right_height=round((H-v)/x['atr20'],3),nearest=near+1 if i else '',nearest_pct=round(100*(v/V[near][1]['price']-1),4) if i else '',nearest_bars=x['index']-V[near][1]['index'] if i else '',pair_left=pairL,pair_peak_time=pairT,pair_peak=pairH,first_close_above_pair=above,broken=tm(br)))
assert len(ev)==40 and len(T)==11
save('I002-structures.csv',out);save('I002-events.csv',sorted(ev,key=lambda z:z['time']))
print('medians',statistics.median(z['bars'] for z in out[1:]),statistics.median(abs(z['pct']) for z in out[1:]))

# 低点 K、可用确认时间和真实开仓分别绘制。
begin=V[0][1]['timestamp']-3*900000
X=lambda t:85+(t-begin)/900000*6.4
Y=lambda v:90+(.053-v)*69000
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1430" height="596" viewBox="0 0 1430 596" font-family="Microsoft YaHei, sans-serif" font-size="14"><rect width="100%" height="100%" fill="#fff"/>']
def text(x,y,s,color='#182e44',anchor='middle',size=14):
 svg.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{s}</text>')
def line(x,y,u,v,c,w=1):
 svg.append(f'<path d="M{x:.1f} {y:.1f}L{u:.1f} {v:.1f}" stroke="{c}" stroke-width="{w}"/>')
text(24,34,'SKYAIUSDT   /   15 分钟     2026.12.17–18  ·  北京时间',anchor='start',size=21)
text(24,61,'阴影为 11 个低点的价格范围，按事后极值绘制。圆点标记低点 K，底部编号标记策略收到确认的时刻。',anchor='start')
svg.append(f'<rect x="85" y="{Y(.04935)}" width="1275" height="{Y(.04802)-Y(.04935)}" fill="#eef1fc"/>')
for i in range(48,54):
 y=Y(i/1000);line(85,y,1360,y,'#dce4ec');text(76,y+5,f'{i/1000:.3f}',anchor='end')
for j,k in K.items():
 if j<begin or tm(j)>='19 ':continue
 x=X(j);c='#06796a' if k['close']>=k['open'] else '#c6503b'
 if (j+28800000)%14400000==0:
  line(x,85,x,493,'#e8ebef');text(x,560,tm(j).replace(' ','日 ') if tm(j).endswith('00:00') else tm(j)[3:])
 line(x,Y(k['high']),x,Y(k['low']),c)
 line(x,Y(k['open']),x,Y(k['close'])+.35,c,4)
for i,(t,k) in enumerate(V,1):
 x=X(k['timestamp']);y=Y(k['price'])
 line(x,y,x,y+15,'#4559a4')
 svg.append(f'<circle cx="{x}" cy="{y+23}" r="11" fill="#364d9d"/>')
 text(x,y+27,i,'white',size=12)
 text(X(t),486,'V'+str(i),'#364d9d')
text(76,486,'确认',anchor='end');text(76,520,'成交',anchor='end')
for z in T:
 tag=z['extra']['reason_trace']['key'];s='首' if 'first_entry' in tag else '形' if 'shape' in tag else '颈' if 'neckline' in tag else '滑'
 x=X(z['tick_timestamp']);text(x,520,s,'#993710' if s=='首' else '#075e62')
text(85,586,'首 = 首仓    形 = 双 V 形态加仓    颈 = 双 V 颈线加仓    滑 = 滑窗加仓      ·      横轴左端包含 16 日晚的第一个低点。',anchor='start')
(p/'I002-SKYAI.svg').write_text('\n'.join(svg+['</svg>']),encoding='utf8')
