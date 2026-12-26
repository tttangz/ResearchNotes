"""从此次 Quantum Bitget 快照构建独立预热副本。参数为源文件和新建的目标文件。"""
from pathlib import Path
import sqlite3, hashlib, sys, shutil
src,dst=map(Path,sys.argv[1:])
def check(ok):
    if not ok: raise ValueError("行情版本或预热数据不匹配")
check(hashlib.sha256(src.read_bytes()).hexdigest()=="aed00a34e1abf3806abd6a828dcd0b04637b218efb4e06529c37313d583c37d9")
with src.open('rb') as f,dst.open('xb') as g:
    shutil.copyfileobj(f,g)
db=sqlite3.connect(dst)
t=1797421500000
with db:
    bars=db.execute("SELECT open_time,open,high,low,close,base_volume,quote_volume FROM market_candles WHERE product_type='USDT-FUTURES' AND symbol='EIGENUSDT' AND timeframe='1m' AND open_time>=? AND open_time<? ORDER BY open_time",(t,t+900000)).fetchall()
    check([r[0] for r in bars]==list(range(t,t+900000,60000)))
    values=(bars[0][1],max(r[2] for r in bars),min(r[3] for r in bars),bars[-1][4],sum(r[5] for r in bars),sum(r[6] for r in bars))
    check(values==(.0634,.0634,.0631,.0632,15205.,959.591))
    db.execute("INSERT INTO market_candles VALUES ('USDT-FUTURES','EIGENUSDT','15m',?,?,?,?,?,?,?,?)",(t,*values,1797826468709))
db.close()
print(hashlib.sha256(dst.read_bytes()).hexdigest())
