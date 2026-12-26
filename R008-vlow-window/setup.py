import pathlib as p,json,sys
a=p.Path(__file__).parent
def read(f):return json.loads((a/f).read_text(encoding='utf-8-sig'))
def save(f,d): (a/f).write_text(json.dumps(d,indent=2),encoding='utf8')
v=sys.argv[1]
cfg=read('A.json')
cfg['research_version']='R008-'+v
if v=='B':cfg['strategy_name']='r008_vlow'
save(v+'.json',cfg)
for tag in ('case','rest','eigen'):
 rows=read('samples20-eigen.json') if tag=='eigen' else [r for r in read('samples20.json') if (r['id']=='STRK')==(tag=='case')]
 save(tag+'.json',rows)
 save(v+'-'+tag+'.json',dict(catalog=tag+'.json',select={},variants=[dict(name=v,workdir='../../TDealBot/research/vlow_tail',cli='bin/'+('e' if tag=='eigen' else '')+v+'.exe',template=v+'.json',research_version='R008-'+v,params={})]))
ov={}
for f in ['cmd/backtest/config.go','tools/research/internal/catalog/catalog.go']:
 src=p.Path(f).resolve();dest=p.Path('.tmp',src.name).resolve()
 dest.write_text(src.read_text(encoding='utf8').replace('%3600000','%900000',1),encoding='utf8')
 ov[str(src)]=str(dest)
p.Path('.tmp/overlay.json').write_text(json.dumps(dict(Replace=ov)))
