from pathlib import Path
from collections import Counter
import json,csv,statistics as st
root=Path(__file__).resolve().parent
def data(k):
 return [r for r in csv.DictReader((root/(k+'.csv')).open(encoding='utf8')) if r['version']=='P4']
out=[]
for r in data('runs'):
 s=r['sample']
 d=Path('output/backtests')/r['run_id']
 ks=[];vs={};ix={}
 for z in map(json.loads,(d/'backtest.snapshot.jsonl').open('rb')):
  k=z['frame']['kline']
  ix[k['timestamp']]=len(ks);ks.append(k)
  v=z['state']['v_low']['latest_confirmed_v_low']
  if v:vs.setdefault(v['low_timestamp'],v)
 step=ks[1]['timestamp']-ks[0]['timestamp']
 for p in data('platforms'):
  if p['sample']!=s:continue
  t=int(p['start_ms']);i=ix[t];b=int(p['bars']);end=i+b;lo,hi,atr=map(float,[p['low'],p['high'],p['atr']])
  c=next(v for v in vs.values() if v['confirm_timestamp']==t and v['low_price']>=lo and v['neckline_high']!=None)
  def prior(v):
   u=v['previous_v_low_timestamp']
   if u in vs:return vs[u]
   assert s=='INITfull' and p['observed']=='11-20 13:15' and u in ix
   return dict(low_price=ks[ix[u]]['low'],low_timestamp=u)
  m=prior(c)
  if 'previous_v_low_timestamp' not in m:
   u=max(u for u,v in vs.items() if u<m['low_timestamp'] and v['confirm_timestamp']<=t)
   m.update(previous_v_low_timestamp=u,neckline_high=max(k['high'] for k in ks[ix[u]+1:ix[m['low_timestamp']]]))
  a=prior(m)
  if s=="INITfull" and p["observed"]=="11-20 13:15":
   assert a["low_timestamp"]==1795126500000
  ll=[v['low_price'] for v in (a,m,c)];hh=[v['neckline_high'] for v in (m,c)]
  assert min(ll)==lo and max(hh)==hi
  x,y,z=[ix[v['low_timestamp']] for v in (a,m,c)]
  h1,h2=[max(range(u+1,w),key=lambda j:ks[j]['high']) for u,w in [(x,y),(y,z)]]
  assert hh==[ks[h]['high'] for h in (h1,h2)]
  def pos(c):return (c-lo)/(hi-lo)
  def turns(k):
   sides=[int(pos(v['close'])>=.75) for v in k if abs(pos(v['close'])-.5)>=.25]
   return sum(l!=r for l,r in zip(sides,sides[1:]))
  pre=ks[x:i+1];post=ks[i+1:end]
  ds=[z for z in data('decisions') if z['sample']==s and t+step<=int(z['tick'])<t+(1+b)*step]
  es=[z for z in data('episodes') if z['sample']==s and t+step<int(z['first_ms'])<=t+(1+b)*step]
  j=max(0,x-6)
  out.append(dict(**p,lows=ll,highs=hh,lowspread=round((max(ll)-lo)/atr,3),highspread=round(abs(hh[1]-hh[0])/atr,3),build=i-x,delay=i-z,loc=round(pos(ks[i]['close']),3),pre=turns(pre),post=turns(post),inside=round(st.mean(lo<=k['close']<=hi for k in pre),3),dec=len(ds),eps=len(es),delta=round(sum(float(e['delta']) for e in es),3),marks=[q-j for q in (x,h1,y,h2,z,i,end)],candles=[[k['time'][5:16],k['open'],k['high'],k['low'],k['close']] for k in ks[j:end+10]],events=[[i-j+(int(e['first_ms'])-t-step+step-1)//step,e['first_diff'],round(float(e['delta']),2)] for e in es]))
def summary(items):
 print(len(items),Counter(a['reason'] for a in items),sum(a['dec']>0 for a in items),sum(a['eps']>0 for a in items),sum(a['eps'] for a in items),round(sum(a['delta'] for a in items),3))
u=out[:-1]
summary(u)
for f in ['low','high','open']:summary([a for a in u if a['reason']==f])
print(st.median(a['build'] for a in u),st.median(int(a['bars']) for a in u),sum(int(a['bars'])<=8 for a in u))
for a in u:
 l=a['lows'];h=a['highs']
 a['trend']='升' if l[0]<l[1]<l[2] else '降' if l[0]>l[1]>l[2] else '混'
for v in '升降混':summary([a for a in u if a['trend']==v])

from datetime import datetime,timedelta,timezone
def tm(t):return datetime.fromtimestamp(int(t)/1000,timezone(timedelta(hours=8))).strftime('%m-%d %H:%M')
assert sum(a['eps'] for a in out)==len(data('episodes'))
assert sum(a['dec'] for a in out)==len(data('decisions'))
html=['''<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>P4 · 平台逐段复盘</title>
<style>body{margin:auto;max-width:1180px;background:#f2f5f8;color:#16304a;font:15px system-ui;padding:24px}article{background:white;border-radius:14px;padding:18px;margin:20px 0}svg{width:100%;display:block}h2{font-size:19px;margin:0 0 8px}p{line-height:1.65;margin:5px 0}nav{position:sticky;top:0;background:#f2f5f8;padding:10px 0;z-index:1}select,button{padding:8px;font:inherit}small{color:#51657e}article{scroll-margin-top:70px}</style>
<h1>P4 · 三低两高平台复盘</h1><p>44 个 15 分钟平台，另列 ETH 1H。北京时间，横轴为 K 线开盘时刻，标题为确认收盘时刻。灰色矩形为事后标出的形成区，蓝色为预算生效区，紫线标记解除。橙点为对照成交首次分歧所在分钟对应的策略 K，金额为整个分歧片段净额差。每张图独立缩放。</p>
<nav><select onchange="location.hash=this.value"><option value="">跳转平台</option>''']
for i,a in enumerate(out,1):html.append(f'<option value="p{i}">{i} · {a["sample"]} {a["observed"]}</option>')
html.append('</select></nav>')
for i,a in enumerate(out,1):
 ks=a['candles'];marks=a['marks'];l,m,r,q,z,c,e=marks
 low=min(k[3] for k in ks);high=max(k[2] for k in ks)
 x=lambda j:28+(j+.5)*1020/len(ks)
 y=lambda p:245-192*(float(p)-low)/(high-low)
 w=1020/len(ks)
 reason={'low':'下破','high':'站稳上沿','open':'期末仍有效'}[a['reason']]
 html.append(f'<article id="p{i}"><h2>{i:02d}　{a["sample"]}　{a["observed"]} 确认　·　{a["end"]} {reason}</h2><p>低点极差 {a["lowspread"]} ATR　高点差 {a["highspread"]} ATR　高度 {float(a["height"]):.2f} ATR　生效 {a["bars"]} 根　放宽 {a["relaxed"]} 根</p><svg viewBox="0 0 1150 302" font-size="13" fill="#27455c">')
 for start,stop,color in [(l-.5,c+.5,'#eff1f4'),(c+.5,min(e+.5,len(ks)-.5),'#dfedff')]:
  html.append(f'<rect x="{x(start)}" y="{y(a["high"])}" width="{x(stop)-x(start)}" height="{y(a["low"])-y(a["high"])}" fill="{color}"/>')
 for key in ['low','high']:
  yy=y(a[key]);html.append(f'<path d="M{x(l-.5)} {yy}H1050" stroke="#547caf" stroke-dasharray="4 3"/><text x="1056" y="{yy+4}">{a[key]}</text>')
 for j,col in [(c,'#196ac3'),(e,'#9656af')]:
  if j<len(ks):html.append(f'<path d="M{x(j+.5)} 14V266" stroke="{col}" stroke-width="2"/>')
 for j,(t,o,h,b,k) in enumerate(ks):
  col='#008579' if k>=o else '#d85345'
  html.append(f'<g stroke="{col}"><title>{t} 开{o} 高{h} 低{b} 收{k}</title><path d="M{x(j)} {y(h)}V{y(b)}"/><path d="M{x(j)} {y(o)}V{y(k)+.01}" stroke-width="{w*.68}"/></g>')
 for j,tag in zip(marks,['L1','H1','L2','H2','L3']):
  yy=y(ks[j][3])+18 if tag[0]=='L' else y(ks[j][2])-9
  html.append(f'<text x="{x(j)}" y="{yy}" text-anchor="middle" font-weight="bold">{tag}</text>')
 for j,t,v in a['events']:html.append(f'<circle cx="{x(j)}" cy="{y(ks[j][4])}" r="5" fill="#ff9400" stroke="white"/>')
 for j in range(0,len(ks),max(1,(len(ks)+7)//8)):html.append(f'<text x="{x(j)}" y="291">{ks[j][0]}</text>')
 html.append('</svg><small>低点 '+' / '.join(map(str,a['lows']))+'　高点 '+' / '.join(map(str,a['highs']))+'</small><p>'+('　'.join(f'{t}　{v:+.2f} U' for j,t,v in a['events']) or '无新成交分歧')+'</p></article>')
html.append('<p>第 13 段中间点由第三点的前序时间戳定位，左点用此前可见的最近正式低点还原，与双 V 左点一致。对应边界已经核对。</p></html>')
(root/'platform-review.html').write_text(''.join(html),encoding='utf8')
for i in [1,12,23,24,25,29,32]:
 a=u[i-1]; print(i,[(a['candles'][j][0],a['candles'][j][4]) for j in a['marks'][:6]],a['lows'],a['highs'],a['events'])

