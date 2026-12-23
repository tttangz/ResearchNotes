from check import *
def table(n):
 with (p/n).open(encoding='utf8') as f:return list(csv.DictReader(f))
out=[]
for group in ['history','continuous','recent']:
 for m in ['40','30','20','10','0']:
  def chosen(file):return [r for r in table(file) if r['sample'].startswith(group) and r['version']==m]
  runs=chosen('runs.csv')
  ds=chosen('deltas.csv')
  paths=chosen('paths.csv')
  def total(k):return sum(float(r[k]) for r in runs)
  def diff(k):return sum(float(r[k]) for r in ds)
  def worst(k):return max(float(r[k]) for r in runs)
  def count(k):return sum(float(r[k])>1e-6 for r in ds)
  assert not any(r['nonpositive'] for r in runs)
  row=dict(group=group,version=m,net=total('net'),realized=total('realized'),floating=total('floating'),fees=total('fees'),worst_capital=worst('capital_dd'),worst_equity=worst('equity_dd'),delta=diff('net'),wins=count('net'),losses=sum(float(r['net'])< -1e-6 for r in ds),worse_equity=count('equity_dd'),worse_capital=count('capital_dd'),ex_init=sum(float(r['net']) for r in ds if 'INITfull' not in r['sample']),ex_best=diff('net')-max([0]+[float(r['net']) for r in ds]),ex_best_path=diff('net')-max([0]+[float(r['delta']) for r in paths]))
  out.append(row)
  print(group,m,*[round(row[k],3) for k in ['net','delta','ex_init','worst_capital','worst_equity','wins','losses','worse_equity']])
save('groups.csv',out)
