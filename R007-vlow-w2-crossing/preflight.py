"""Check contiguous raw and native warmup data without writing the shared DB."""
import json
import sqlite3
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

samples = json.loads(Path(__file__).with_name("samples.json").read_text(encoding="utf-8"))
timezone_cst = timezone(timedelta(hours=8))

def ms(value):
    return int(datetime.fromisoformat(value).replace(tzinfo=timezone_cst).timestamp() * 1000)

with sqlite3.connect(Path(sys.argv[1]).resolve().as_uri() + "?mode=ro", uri=True) as db:
    missing = False
    for sample in samples:
        symbol = sample["symbol"]
        start, end = ms(sample["start"]), ms(sample["end"])
        signal = sample["signal_interval"]
        step = {"15m": 900000, "1H": 3600000}[signal]
        warmup_end = start // step * step
        checks = (("1m", 60000, start, end), (signal, step, warmup_end - 600 * step, warmup_end))
        for interval, gap, lower, upper in checks:
            observed = {r[0] for r in db.execute(
                "SELECT open_time FROM market_candles WHERE product_type='USDT-FUTURES' "
                "AND symbol=? AND timeframe=? AND open_time>=? AND open_time<?",
                (symbol, interval, lower, upper))}
            expected = set(range(lower, upper, gap))
            absent = expected - observed
            missing |= bool(absent)
            first = datetime.fromtimestamp(min(absent) / 1000, timezone_cst).isoformat() if absent else "-"
            print(f"{sample['id']} {interval} {len(expected) - len(absent)}/{len(expected)} first_missing={first}")
sys.exit(int(missing))
