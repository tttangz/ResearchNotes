"""Summarize paired effects. Each intervention is separate, never sum their PnL."""
from audit_plans import read,save,p
import statistics,collections
def med(a,k):return round(statistics.median(float(x[k]) for x in a),4)
def summarize(r):
 out=[]
 for focus,source in [('all',r),('INIT',[x for x in r if x['sample']=='INITfull']),('outside',[x for x in r if x['sample']!='INITfull'])]:
  primary=list({(x['sample'],x['position']):x for x in reversed(source)}.values())
  for scope,data in [('signal',source),('first_per_round',primary)]:
   tags={'all':data,'missed':[x for x in data if x['kind']=='skip' and x['later_fill']=='False']}
   for flag in [True,False]:
    tags['missed_repaired:'+str(flag)]=[x for x in tags['missed'] if (x['group']!='none')==flag]
   for k in ['group','first_group']:
    tags[k+':repaired']=[x for x in data if x[k]!='none']
    for val in ('none','raised','breakout','multiple','upgrade'):
     tags[k+':'+val]=[x for x in data if x[k]==val]
   for k in ['kind','event','tag','breakout','later_fill']:
    for val in sorted(set(x[k] for x in data)):tags[k+':'+val]=[x for x in data if x[k]==val]
   for g,a in tags.items():
    if not a:continue
    b=[x for x in a if x['both_closed']=='True']
    if not b:continue
    out.append(dict(focus=focus,scope=scope,group=g,n=len(a),closed=len(b),rounds=len(set((x['sample'],x['position']) for x in a)),positive=sum(float(x['delta'])>1e-6 for x in b),negative=sum(float(x['delta'])< -1e-6 for x in b),median=med(b,'delta'),mean=round(statistics.mean(float(x['delta']) for x in b),4),median_common=med(b,'window_delta'),median_total=med(b,'total_delta'),dd_worse=sum(float(x['dd_change'])>1e-6 for x in b),good=sum(x['good']=='True' for x in b),good_skip=sum(x['good']=='True' and x['kind']=='skip' for x in b),good_rounds=len(set((x['sample'],x['position']) for x in b if x['good']=='True')),mfe=med(b,'mfe'),mae=med(b,'mae'),touch=sum(x['touch']=='True' for x in b)))
 return out
if __name__=='__main__':
 a=read(p/'audit-evaluated.csv')
 assert len(a)==131 and len(set(x['run_id'] for x in a))==131
 out=summarize(a)
 save('audit-summary.csv',out)
 for x in out:
  if (x['scope']=='signal' and x['group'] in ['all','group:none','group:repaired','group:breakout','group:multiple','group:raised','kind:trim','kind:skip','first_group:repaired','first_group:none'] or x['scope']=='first_per_round' and x['group'] in ('group:none','group:repaired')) and (x['focus']=='all' or x['group'] in ('all','group:none','group:repaired')): print(*list(x.values())[:16])
 print('warnings',set(x['warning'] for x in a),set(x['nonpositive'] for x in a))
