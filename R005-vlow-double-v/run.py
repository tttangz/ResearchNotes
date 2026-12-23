from pathlib import Path
import json,subprocess,sys
p=Path(__file__).resolve().parent
a=p.parent/'R004-vlow-w2'
d=Path('output/r005-i001')
def read(f):return json.loads(f.read_bytes())
def samples():
 for g in ['recent','history','continuous']:
  for r in read(a/read(a/f'I025-{g}.json')['catalog']):
   yield g+'-'+r['id'],r
if __name__=='__main__':
 d.mkdir(parents=True,exist_ok=True)
 rows=sorted(samples(),key=lambda x:x[0] not in ['recent-SKYAI','history-INITfull'])
 assert len(rows)==22
 for name,r in rows:
  for m in [0,4,6,3]:
   path=d/f'{name}-{m}.json'
   out=path.with_suffix('.out')
   if out.exists() and read(out)['status']=='succeeded':continue
   c=read(p/'I001-template.json')
   c['research_version']='R005-001'
   c['market'].update({k:r[k] for k in ['exchange','symbol','start','end','raw_interval']})
   c['trading']['signal_interval']=r['signal_interval']
   c['params']['pair_mode']=m
   path.write_text(json.dumps(c),encoding='utf8')
   x=subprocess.run(['bin/r005.exe','-config',str(path)],capture_output=True)
   if x.returncode:sys.exit(x.stdout.decode()+x.stderr.decode()[-300:])
   out.write_bytes(x.stdout)
   t=read(out)
   print(name,m,round(t['net_pnl'],4),flush=True)
