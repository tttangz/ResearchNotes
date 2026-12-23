from pathlib import Path
import subprocess,sys,json
p=Path(__file__).resolve().parent
a=p.parent/'R004-vlow-w2'
d=Path('output/r006-i001')
def read(f):return json.loads(f.read_bytes())
def samples():
 for g in ['recent','history','continuous']:
  for r in read(a/read(a/f'I025-{g}.json')['catalog']):
   yield g+'-'+r['id'],r
if __name__=='__main__':
 d.mkdir(parents=True,exist_ok=True)
 rows=sorted(samples(),key=lambda x:x[0] not in ['recent-SKYAI','history-INITfull'])
 assert len(rows)==22
 for m in sys.argv[1:]:
  base=m=='base'
  for name,r in rows:
   path=d/f'{name}-{m}.json'
   out=path.with_suffix('.out')
   c=read(p/'base.json')
   c['research_version']='R006-base' if base else 'R006-001'
   c['market'].update({k:r[k] for k in ['exchange','symbol','start','end','raw_interval']})
   c['trading']['signal_interval']=r['signal_interval']
   if not base:
    c['strategy_name']='r006_vlow_core'
    c['params']['initial_core_ratio']=int(m)/100
   if out.exists() and read(out)['status']=='succeeded':
    assert c==read(path)
    continue
   path.write_text(json.dumps(c),encoding='utf8')
   x=subprocess.run(['bin/r006-base.exe' if base else 'bin/r006.exe','-config',str(path)],capture_output=True)
   if x.returncode:sys.exit(x.stdout.decode()+x.stderr.decode()[-500:])
   out.write_bytes(x.stdout)
   print(name,m,read(out)['run_id'],flush=True)
