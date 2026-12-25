"""Reproduce I001 / I002 / I003 / I004 / I005 / I006 / I007 / I008 / I009 / I010 / I011 / I012 / I013 / I014 / I015 / I016 / I017 / I018 / I019 comparisons from the batch outcomes and Go reports."""
from bisect import bisect_right
import csv
import hashlib
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
BATCH = Path(sys.argv[1]).resolve()
CST = timezone(timedelta(hours=8))
MINUTE = 60_000

def ms(text):
    return int(datetime.fromisoformat(text).replace(tzinfo=CST).timestamp() * 1000)

def clock(stamp):
    return datetime.fromtimestamp(stamp / 1000, CST).strftime("%m-%d %H:%M")

def read(path):
    return json.loads(path.read_bytes())

def lines(directory, name):
    with (directory / f"backtest.{name}.jsonl").open(encoding="utf-8") as file:
        yield from map(json.loads, file)

def table(name, rows):
    with (HERE / name).open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def trace(event):
    return event["extra"]["reason_trace"]

def fill_key(event):
    return tuple(event[key] for key in ("event_type", "fill_price", "usize", "bsize", "position_bsize")) + (trace(event)["key"],)

def describe(events):
    return " | ".join(f"{trace(e)['key']}:{e['fill_price']:g}/{e['usize']:g}U" for e in events)

def clean(row, *keys):
    return {key: value for key, value in row.items() if key not in keys}

def episodes(sample, version, a, b):
    if a["fills"] == b["fills"]:
        return
    last_flat = a["report"]["planned_start_ms"]
    last_delta = 0
    first = None
    for stamp, eq, alt in zip(a["times"], a["equity"], b["equity"], strict=True):
        x, y = a["fills"].get(stamp, []), b["fills"].get(stamp, [])
        if first is None and x != y:
            first = (stamp, describe(a["trades_at"].get(stamp, [])), describe(b["trades_at"].get(stamp, [])))
        flat = eq[2] == alt[2] == 0
        if flat or stamp == a["times"][-1]:
            delta = alt[0] - eq[0]
            if first is not None:
                yield dict(sample=sample, version=version, from_time=clock(last_flat), first_diff=clock(first[0]),
                           to_time=clock(stamp), both_flat=flat, baseline_at_first=first[1], version_at_first=first[2],
                           delta=delta-last_delta, from_ms=last_flat, first_ms=first[0], to_ms=stamp)
            last_flat, last_delta, first = stamp, delta, None

def digest(parts):
    return hashlib.sha256(json.dumps(parts, separators=(",", ":")).encode()).hexdigest()

def extract(item, number, rows, decisions):
    outcome = read(number / "result.json")
    assert outcome["status"] == "succeeded", outcome
    directory = Path(outcome["result_dir"])
    report = read(directory / "backtest.report.json")
    sample, version = item["Sample"], item["Name"]
    params = item["Config"]["params"]
    assert report["run_id"] == outcome["run_id"] and report["git_commit"] == item["Commit"]
    assert report["params"] == params and report["status"] == "succeeded"
    assert (report["symbol"], report["signal_interval"], report["raw_interval"]) == (
        sample["symbol"], sample["signal_interval"], "1m")
    assert report["warmup_bars"] == report["planned_warmup_bars"] == 600
    assert report["processed_bars"] == item["Coverage"]["Raw"]
    assert report["quality"]["status"] in ("valid", "warning")
    assert not report["quality"]["errors"] and not report["quality"]["gaps"] and not report["quality"]["warmup_gaps"]
    assert report["display_offset_minutes"] == 480 and report["use_cache"]
    assert report["planned_start_ms"] == ms(sample["start"]) and report["planned_end_ms"] == ms(sample["end"])
    assert (report["usdt_num"], report["leverage"], report["max_steps"]) == (100, 10, 10)
    times, closes, equity = [], [], []
    for e in lines(directory, "equity"):
        t = e["total"]
        times.append(e["time_ms"])
        closes.append(e["close"])
        equity.append((t["equity"], t["realized_pnl"]-t["fees"], e["long"]["position_bsize"], t["fees"]))
    assert len(times) == report["processed_bars"] and times[-1] == report["planned_end_ms"]
    trades = list(lines(directory, "trade"))
    trades_at = defaultdict(list)
    tally = Counter()
    for trade in trades:
        trades_at[trade["tick_timestamp"]+MINUTE].append(trade)
        tally[trace(trade)["phase"]] += 1
        tally[trace(trade)["key"]] += 1
    expand = version.startswith(("C","P")) or version=="W2"
    counts = Counter()
    if expand:
        for row in lines(directory, "log"):
            if row.get("event") != "w2_decision":
                continue
            d = row["data"]
            stamp = d["tick"] + MINUTE
            resized_fill = any(trace(e)["key"] == d["source"] and trace(e)["phase"] == "add"
                               for e in trades_at[stamp]) if d["decision"] == "resize" else False
            counts[d["decision"]] += 1
            counts["resize_with_fill"] += resized_fill
            decisions.append(dict(sample=sample["id"], version=version, time=clock(stamp), time_ms=stamp,
                                  position_id=row.get("position_id"), filled_same_tick=resized_fill, **d))
    else:
        counts = None
    state, observed_snapshots = Counter(), []
    window = params.get("budget_cross_window", 0)
    # 逐根从收盘快照独立重算，通过前置快照后丢弃一个窗口的未知初始状态。
    crossings = []
    side = 0
    direction_known = False
    last = None
    for snap in lines(directory, "snapshot"):
        s = snap["state"]
        observed_snapshots.append((snap["tick_timestamp"], s["ema_crossings"] if window else None,
                                   s["round"]["budget_active"], s["ordinary_add_locked"], s["lower_highs_and_lows"]))
        if version=="W2":
            assert s["round"]["budget_active"] == bool(s["round"]["four_break"] or s["round"]["reduced"])
            assert not s["platform"]["Start"]
        if version in ("P4-B","P4-C","P4-D","P4-N","P4-N50"):
            assert not s["compensation"]["missed"]
        if params.get("budget_platform_grade"):
            box = s["platform"]
            start = box["Start"]
            assert bool(start) == s["round"]["budget_active"] and not s["round"]["four_break"]
            bar = snap["frame"]["kline"]
            if last and last["Start"]:
                above = last["Above"]+1 if bar["close"]>last["High"] else 0
                ended = bar["low"]<last["Low"] or above>=3
                assert bool(start) != ended
                if ended:
                    platforms[-1].update(end=clock(snap["tick_timestamp"]), reason="low" if bar["low"]<last["Low"] else "high")
                else:
                    assert dict(last,Above=above)==box
            elif start:
                assert start<=bar["timestamp"] and (last is None or start==bar["timestamp"])
                platforms.append(dict(sample=sample["id"],version=version,observed=clock(snap["tick_timestamp"]),
                    start_ms=start,low=box["Low"],high=box["High"],atr=box["ATR"],height=box["HeightATR"],
                    bars=0,relaxed=0,end="",reason="open"))
            if start:
                platforms[-1]["bars"]+=1
                platforms[-1]["relaxed"]+=int(box["Above"]>0)
            last = box
        if window:
            frame = snap["frame"]
            close = frame["kline"]["close"]
            i = frame["indicators"]
            lower, upper = sorted([i["ema_20"], i["ema_25"]])
            new_side = 1 if close > upper else -1 if close < lower else side
            crossings.append(int(side != 0 and new_side != side))
            side = new_side
            if not direction_known and side:
                direction_known = len(crossings)
            if direction_known and len(crossings) - direction_known >= window:
                expected = sum(crossings[-window:])
                assert expected == s["ema_crossings"], (sample, version, snap["candle_timestamp"], expected, s["ema_crossings"])
            assert s["round"]["budget_active"] == (s["ema_crossings"] >= params["budget_cross_threshold"])
            assert not s["round"]["four_break"], (sample, version, "legacy W2 risk event remained active")
        if snap["candle_timestamp"] < report["planned_start_ms"]:
            continue
        state["bars"] += 1
        active = s["round"]["budget_active"]
        dfh = s["ordinary_add_locked"] or s["lower_highs_and_lows"]
        state["dfh"] += dfh
        state["active"] += active
        state["both"] += active and dfh
    total = report["total"]
    rows.append(dict(sample=sample["id"], group=sample["group"], version=version,
                     run_id=report["run_id"], commit=item["Commit"], market_hash=item["Coverage"]["Hash"],
                     status=report["status"], quality=report["quality"]["status"],
                     warnings=" | ".join(report["quality"]["warnings"]), warmup=report["warmup_bars"],
                     bars=len(times), final_equity=total["equity"], net=total["net_pnl"],
                     realized=total["realized_pnl"]-total["fees"], floating=total["unrealized_pnl"], fees=total["fees"],
                     equity_dd_pct=100*total["max_drawdown_rate"]["rate"] if total["max_drawdown_rate"] else 0,
                     capital_dd_pct=100*total["max_drawdown"]["amount"]/total["initial_capital"] if total["max_drawdown"] else 0,
                     nonpositive=total["first_nonpositive_ms"], firsts=tally["first"], adds=tally["add"],
                     partials=tally["partial"], stops=tally["v_low_stop"],
                     active_closes=state["active"], dfh_closes=state["dfh"], active_and_dfh_closes=state["both"],
                     signal_closes=state["bars"], w2_blocks=counts["block"] if counts is not None else "",
                     w2_resizes=counts["resize"] if counts is not None else "",
                     resized_with_fill=counts["resize_with_fill"] if counts is not None else "",
                     reports_sha256=digest(outcome["Hashes"])))
    return dict(report=report, directory=directory, outcome=outcome, times=times, equity=equity, market=digest([times,closes]),
                trades_at=trades_at, fills={t:list(map(fill_key,v)) for t,v in trades_at.items()}, trades=trades,
                snapshots=observed_snapshots)

def compare_copy(sample, original, copy):
    assert original["report"]["total"] == copy["report"]["total"], sample
    for h in ("equity", "rounds"):
        name = f"backtest.{h}.jsonl"
        assert original["outcome"]["Hashes"][name] == copy["outcome"]["Hashes"][name], (sample, h)
    assert [clean(e,"strategy_name") for e in original["trades"]] == [clean(e,"strategy_name") for e in copy["trades"]]
    comparable = lambda r: clean(r,"run_id","strategy_name","log_timestamp")
    for a,b in zip(lines(original["directory"],"snapshot"),lines(copy["directory"],"snapshot"),strict=True):
        b["state"].pop("ema_crossings")
        b["state"].pop("platform", None)
        assert comparable(a) == comparable(b), sample

def window_metrics(sample, name, result, lower, upper):
    left, right = ms(lower), ms(upper)
    a, b = (result["times"].index(t) for t in (left, right))
    start, end = result["equity"][a], result["equity"][b]
    peak, dd = start[0], 0
    for row in result["equity"][a:b+1]:
        peak = max(peak, row[0])
        dd = max(dd, (peak-row[0])/peak)
    fills = [e for t, events in result["trades_at"].items() if left < t <= right for e in events]
    count = Counter(trace(e)["phase"] for e in fills)
    return dict(sample=sample, version=name, from_time=lower, to_time=upper, start_equity=start[0],
                end_equity=end[0], net=end[0]-start[0], realized=end[1]-start[1],
                equity_dd_pct=100*dd, fees=end[3]-start[3],
                adds=count["add"], firsts=count["first"], stops=sum(trace(e)["key"]=="v_low_stop" for e in fills),
                left_size=start[2], right_size=end[2])

manifest = read(BATCH / "manifest.json")
platforms = []
groups = defaultdict(list)
p4_only = {i["Name"] for i in manifest} == {"P4"}
direct = {i["Name"] for i in manifest} == {"P4","W2"}
incremental = []
direct_add = {i["Name"] for i in manifest} == {"P4","P4-A","P4-B"}
compensation = direct_add or {i["Name"] for i in manifest} == {"P4","P4-A"}
exempt = {i["Name"] for i in manifest} == {"P4-B","P4-C","P4-D","P4-N"}
half = {i["Name"] for i in manifest} == {"P4-C","P4-N","P4-N50"}
freeze = {i["Name"] for i in manifest} == {"P4-N50","P4-N50-F"}
cool = {i["Name"] for i in manifest} == {"P4-N50","P4-N50-A","P4-N50-C"}
cost = {i["Name"] for i in manifest} == {"P4-N50","P4-N50-C","P4-N50-CF"}
conditional = {i["Name"] for i in manifest} == {"P4-N50","P4-N50-A","P4-N50-B","P4-N50-F"}
thresholds = {i["Name"] for i in manifest} == {"P4-N50","P4-N50-B4","P4-N50-B8","P4-N50-B10"}
modes8 = {i["Name"] for i in manifest} == {"P4-N50","P4-N50-A8","P4-N50-B8","P4-N50-C8"}
sharing = {i["Name"] for i in manifest} == {"P4-N50-A8plus"}
resume = {i["Name"] for i in manifest} == {"P4-N50-B8R"}
lifecycle = {i["Name"] for i in manifest} == {"P4-N50-A8plus","P4-N50-A8plusplus"}
ban = lifecycle or resume or sharing or modes8 or thresholds or conditional or cost or cool or freeze or half or exempt or {i["Name"] for i in manifest} == {"P4-B","P4-C"}
if ban:
    HERE = HERE / ("I019" if lifecycle else "I018" if resume else "I017" if sharing else "I016" if modes8 else "I015" if thresholds else "I014" if conditional else "I013" if cost else "I012" if cool else "I011" if freeze else "I010" if half else "I009" if exempt else "I008")
reference = "P4-N50" if modes8 or thresholds or conditional or cost or cool or freeze else "P4-C" if half or exempt else "P4-B" if ban else "P4" if compensation else "W2" if direct else "OFF"
if compensation:
    HERE = HERE / ("I007" if BATCH.name == "r007-i007" else "I006" if direct_add else "I005")
sources = [(BATCH, manifest)]
if lifecycle:
    reference = "P4-N50-A8plus"
    previous = BATCH.parent / "r007-i017b"
    sources.insert(0,(previous,[dict(i,Name="I017-A8plus") for i in read(previous / "manifest.json")]))
if resume:
    reference = "P4-N50-B8"
    for folder in ("r007-i016","r007-i017b"):
        previous = BATCH.parent / folder
        sources.insert(0,(previous,read(previous / "manifest.json")))
if sharing:
    reference = "P4-N50-A8"
    previous = BATCH.parent / "r007-i016"
    sources.insert(0, (previous, read(previous / "manifest.json")))
if direct:
    HERE = HERE / "I004"
if p4_only:
    previous = BATCH.parent / "r007-i002"
    sources.insert(0, (previous, read(previous / "manifest.json")))
    HERE = HERE / "I003"
elif any(item["Name"]=="P2" for item in manifest):
    HERE = HERE / "I002"
HERE.mkdir(exist_ok=True)
for root, entries in sources:
    for n, item in enumerate(entries, 1):
        if resume and root != BATCH and item["Name"] not in (reference,"P4-N50-A8plus"):
            continue
        if sharing and root != BATCH and item["Name"] not in (reference,"P4-N50-B8"):
            continue
        if p4_only and item["Name"] not in ("OFF","P4"):
            continue
        groups[item["Sample"]["id"]].append((root / f"{n:04d}", item))
run_rows, windows, decision_rows, segment_rows, case_rows = [], [], [], [], []
cases = {
    "BLESS": ["11-25T23:20", "11-26T03:25", "11-26T04:00", "11-26T05:18", "11-26T08:16", "11-26T14:31"],
    "INITfull": ["11-19T03:49", "12-17T05:01", "12-17T15:40", "12-18T14:58"],
    "RIVERext": ["12-18T15:54", "12-18T21:16", "12-18T23:15", "12-19T03:53"],
    "PHA": ["10-04T08:01"],
}
if direct or compensation or ban:
    cases["PHA"]=["10-04T02:06","10-04T08:01","10-04T08:17","10-04T10:50","10-04T13:41","10-04T20:49"]
for sample, entries in groups.items():
    results = {i["Name"]:extract(i,n,run_rows,decision_rows) for n,i in entries}
    assert len({(r["market"], r["report"]["warmup_start_ms"], json.dumps(r["report"]["assumptions"])) for r in results.values()}) == 1
    assert len({i["Coverage"]["Hash"] for n,i in entries}) == 1
    if p4_only:
        assert set(results)=={"OFF","P4"}
        assert results["P4"]["report"]["params"]["budget_platform_grade"]==4
    if direct:
        assert set(results)=={"W2","P4"}
        w,p = (results[v]["report"] for v in ("W2","P4"))
        assert w["git_commit"]==p["git_commit"]
        assert w["params"]["budget_platform_grade"]==0 and w["params"]["add_budget_enabled"]==1
        assert dict(w["params"],budget_platform_grade=4)==p["params"]
    if lifecycle:
        a,b,c = (results[v]["report"] for v in ("I017-A8plus",reference,"P4-N50-A8plusplus"))
        assert a["params"] == b["params"]
        assert b["git_commit"] == c["git_commit"]
        assert dict(b["params"],cooling_budget_mode=7)==c["params"]
    elif resume:
        a,b,c = (results["P4-N50-"+v] for v in ("A8plus","B8","B8R"))
        assert b["report"]["params"]["cooling_freeze_ratio"] == .08
        assert dict(b["report"]["params"],cooling_budget_mode=6) == c["report"]["params"]
        incremental.extend(episodes(sample,"B8R vs A8+",a,c))
    elif sharing:
        a,b,c = (results["P4-N50-"+v] for v in ("A8","B8","A8plus"))
        assert a["report"]["params"]["cooling_freeze_ratio"] == .08
        assert dict(a["report"]["params"],cooling_budget_mode=5) == c["report"]["params"]
        incremental.extend(episodes(sample,"A8+ vs B8",b,c))
    elif modes8:
        assert set(results)=={"P4-N50","P4-N50-A8","P4-N50-B8","P4-N50-C8"}
        a=results["P4-N50"]["report"]
        assert a["params"]["cooling_budget_mode"]==a["params"]["freeze_cooled_tail"]==0
        for v,mode in (("P4-N50-A8",1),("P4-N50-B8",4),("P4-N50-C8",2)):
            b=results[v]["report"]
            assert a["git_commit"]==b["git_commit"] and dict(a["params"],cooling_budget_mode=mode,cooling_freeze_ratio=.08)==b["params"]
            if mode!=4:
                incremental.extend(episodes(sample,v+" vs B8",results["P4-N50-B8"],results[v]))
    elif thresholds:
        assert set(results)=={"P4-N50","P4-N50-B4","P4-N50-B8","P4-N50-B10"}
        a=results["P4-N50"]["report"]
        assert a["params"]["cooling_budget_mode"]==a["params"]["freeze_cooled_tail"]==0
        for pct in (4,8,10):
            v="P4-N50-B"+str(pct)
            b=results[v]["report"]
            assert a["git_commit"]==b["git_commit"] and dict(a["params"],cooling_budget_mode=4,cooling_freeze_ratio=pct/100)==b["params"]
        for x,y in ((4,8),(4,10),(8,10)):
            incremental.extend(episodes(sample,f"B{y} vs B{x}",results[f"P4-N50-B{x}"],results[f"P4-N50-B{y}"]))
    elif conditional:
        assert set(results)=={"P4-N50","P4-N50-A","P4-N50-B","P4-N50-F"}
        a=results["P4-N50"]["report"]
        assert a["params"]["cooling_budget_mode"]==a["params"]["freeze_cooled_tail"]==0
        for v,m,h in (("P4-N50-A",1,0),("P4-N50-F",0,1),("P4-N50-B",4,0)):
            b=results[v]["report"]
            assert a["git_commit"]==b["git_commit"] and dict(a["params"],cooling_budget_mode=m,freeze_cooled_tail=h)==b["params"]
        for v in ("P4-N50-A","P4-N50-F"):
            incremental.extend(episodes(sample,"B vs "+v,results[v],results["P4-N50-B"]))
    elif cool or cost:
        variants = ("P4-N50-C","P4-N50-CF") if cost else ("P4-N50-A","P4-N50-C")
        assert set(results)=={"P4-N50",*variants}
        a=results["P4-N50"]["report"]
        assert a["params"]["cooling_budget_mode"]==0
        for mode,v in enumerate(variants,2 if cost else 1):
            b=results[v]["report"]
            assert a["git_commit"]==b["git_commit"] and dict(a["params"],cooling_budget_mode=mode)==b["params"]
    elif freeze:
        assert set(results)=={"P4-N50","P4-N50-F"}
        a,b=(results[v]["report"] for v in ("P4-N50","P4-N50-F"))
        assert a["git_commit"]==b["git_commit"] and a["params"]["freeze_cooled_tail"]==0
        assert dict(a["params"],freeze_cooled_tail=1)==b["params"]
    elif half:
        assert set(results)=={"P4-C","P4-N","P4-N50"}
        c=results["P4-C"]["report"]
        assert c["params"]["platform_compensation"]==3
        for v,mode in (("P4-N",5),("P4-N50",6)):
            test=results[v]["report"]
            assert c["git_commit"]==test["git_commit"]
            assert dict(c["params"],platform_compensation=mode)==test["params"]
        incremental.extend(episodes(sample,"P4-N50",results["P4-N"],results["P4-N50"]))
    elif ban:
        if exempt:
            assert set(results)=={"P4-B","P4-C","P4-D","P4-N"}
            for v,mode in (("P4-D",4),("P4-N",5)):
                base,test=results["P4-C"]["report"],results[v]["report"]
                assert base["git_commit"]==test["git_commit"]
                assert dict(base["params"],platform_compensation=mode)==test["params"]
            incremental.extend(episodes(sample,"P4-D",results["P4-N"],results["P4-D"]))
        else:
            assert set(results)=={"P4-B","P4-C"}
        b,c=(results[v]["report"] for v in ("P4-B","P4-C"))
        assert b["git_commit"]==c["git_commit"] and b["params"]["platform_compensation"]==2
        assert dict(b["params"],platform_compensation=3)==c["params"]
    if compensation:
        assert set(results)==({"P4","P4-A","P4-B"} if direct_add else {"P4","P4-A"})
        p,q = (results[v]["report"] for v in ("P4","P4-A"))
        assert p["git_commit"]==q["git_commit"]
        assert p["params"]["platform_compensation"]==0
        assert dict(p["params"],platform_compensation=1)==q["params"]
    if direct_add:
        b = results["P4-B"]["report"]
        assert b["git_commit"]==p["git_commit"]
        assert dict(p["params"],platform_compensation=2)==b["params"]
        incremental.extend(episodes(sample,"P4-B",results["P4-A"],results["P4-B"]))
    for variant in (() if p4_only or direct or compensation or ban else ("OFF","Q1W")):
        compare_copy(sample, results[variant], results["Copy"+variant])
    for variant, result in results.items():
        if variant.startswith("Copy"):
            continue
        segment_rows.extend(episodes(sample, variant, results[reference], result))
        sample_points = result["snapshots"]
        snap_times = [p[0] for p in sample_points]
        for clock_text in cases.get(sample, ()):
            stamp = ms("2026-" + clock_text)
            previous = next((e for e in reversed(result["trades"]) if e["event_type"] == "open"
                             and e["tick_timestamp"]+MINUTE < stamp), None)
            p = sample_points[bisect_right(snap_times, stamp-MINUTE)-1]
            case_rows.append(dict(sample=sample, version=variant, time=clock(stamp),
                                  last_observed=clock(p[0]), crossings=p[1], budget_active=p[2],
                                  ordinary_add_locked=p[3], lower_highs_and_lows=p[4],
                                  minutes_since_last_buy=(stamp-MINUTE-previous["tick_timestamp"])//MINUTE if previous else "",
                                  actual=describe(result["trades_at"].get(stamp, []))))
        if sample == "BLESS":
            windows.append(window_metrics(sample, variant, result, "2026-11-25T09:00", "2026-11-27T23:00"))
        if sample == "INITfull":
            windows.append(window_metrics(sample, variant, result, "2026-12-17T00:00", "2026-12-19T00:00"))

if platforms: table("platforms.csv", platforms)
table("runs.csv", run_rows)
table("windows.csv", windows)
table("decisions.csv", decision_rows)
if segment_rows or not lifecycle: table("episodes.csv", segment_rows)
if resume and incremental: table("vs_A8plus.csv",incremental)
elif (sharing or modes8) and incremental: table("vs_B8.csv",incremental)
elif thresholds and incremental: table("budget_comparisons.csv",incremental)
elif conditional and incremental: table("B_comparisons.csv",incremental)
elif incremental: table("vs_N.csv" if half or exempt else "vs_A.csv", incremental)
table("cases.csv", case_rows)
by_variant = {v:{r["sample"]: r for r in run_rows if r["version"]==v}
              for v in dict.fromkeys(r["version"] for r in run_rows if not r["version"].startswith("Copy"))}
base = by_variant[reference]
robust = []
for version, variants in by_variant.items():
    if version == reference:
        continue
    parts = {id:s["net"] - base[id]["net"] for id,s in variants.items() if base[id]["group"] != "hourly"}
    total = sum(parts.values())
    max_episode = max((r for r in segment_rows if r["version"]==version and r["sample"] in parts),
                      key=lambda r:r["delta"], default=None)
    worst_episode = min((r for r in segment_rows if r["version"]==version and r["sample"] in parts),
                        key=lambda r:r["delta"], default=None)
    for exclusion in ["none","BLESS+INITfull","maximum_improvement_episode","maximum_loss_episode",*parts]:
        cut = 0 if exclusion == "none" else (max_episode["delta"] if exclusion=="maximum_improvement_episode" and max_episode
               else worst_episode["delta"] if exclusion=="maximum_loss_episode" and worst_episode
               else sum(parts.get(k,0) for k in exclusion.split("+")))
        robust.append(dict(version=version, exclusion=exclusion, full_delta=total, trimmed_delta=total-cut,
                           max_episode_sample=max_episode["sample"] if max_episode else "",
                           max_episode_first=max_episode["first_diff"] if max_episode else "",
                           max_episode_gain=max_episode["delta"] if max_episode else 0))
table("robustness.csv", robust)
print(f"{len(run_rows)} runs, {len(decision_rows)} W2 decisions, {len(segment_rows)} segments, {0 if p4_only or direct or compensation or ban else len(groups)*2} reference equivalence pairs")
