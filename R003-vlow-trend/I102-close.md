# I102 普通首仓超距按策略周期收盘确认

[研究计划](S05-framework.md) · [I100 原始对照 ID](I100-distance.md)

VLow-075 60c723eab48d3029100613c0584296f790785877，研究版 J10 + P15。只改普通首仓距离失效方式。以下按用户方案编号，entry_distance_current_only 参数 2 对应方案 1，0 对应方案 2，1 对应方案 3。EMA 保持 2.5 ATR、保底 2.5%、封顶 5%。100 U、10 倍，1m 回放，15m 信号（ETH1H 补充段为 1H）。配置 .tmp/experiments/i102_样本_参数.json。结果仅本机。

go vet ./...、go test ./... 通过。16 组新方案及 6 组回归均通过参数、提交、覆盖、预热、缺口与信号原因核验。新方案逐分钟收盘和信号 K 快照与 I100 一致，三个重点区间的两个旧模式均逐字节复现原成交、权益、轮次。

方案 | 13 段净额 U | 已平轮净额 U | 轮数 | 普通距离价格失效日志条数
---|---:|---:|---:|---:
1 策略收盘永久失效 |464.4181|409.3563|124|59
2 最高价永久失效 |468.1134|413.0517|122|73
3 当前价暂时限制 |464.4181|409.3563|124|0

沿用 I100 期末估值。三个补充区间不计入合计。方案 1 与 3 在 16 段的成交、权益、轮次文件逐字节一致。所有收盘失效日志均核实收盘极值严格越界，日志条数不等于被阻止交易数。不能据此推断两种机制始终等价。

- BTW 12-16 13:22 高点 3.53291 越过 3.490536，13:25 收回入场时本根 15m K 还未结束，13:30 收盘 3.45223。方案 1 与 3 均新增滑窗轮 -0.4855 U，最大回撤率扩大 0.2087 个百分点。
- COLLECT 12-05 23:26 高点 0.02730 越过 0.0271152，23:30 收盘 0.02597。至次晨刷新锚点前未收盘越界，05:15 取得滑窗资格，05:30 新弱 V 刷新距离，05:32 入场。方案 1 与 3 均新增 -3.2098 U，最大回撤率扩大 0.3756 个百分点。
- BLESS 12-18 04:16 仍受 EMA 限制，04:30 策略 K 收盘 0.008236 超过 0.00807645 使距离失效。两波反抽三组均未成交。

初步建议保留方案 2，随后用户选定方案 3，见[最终决定](#baseline)。方案 1 确实改变失效事件，缺乏新增有效交易的证据。两个损失样本不足以证明最高价规则普遍更优。

## 方案 1 运行索引

样本|run_id|净额 U|最大权益回撤率|价格失效日志条数
---|---|---:|---:|---:
BLESSext|96c1d64d7fe2a7259efdd32164f49de2|-46.7037|51.8262%|9
BCH|a97a4c743136a8fc4d987b634cbd6917|5.0933|4.4282%|0
BLESS|303bb1687efc26c3856c1255a03a9cce|-33.6529|39.3252%|9
ETH|caa83c44b225c3f57f58029ee9c920cb|17.3358|8.7910%|0
xBTW|96ae1912917c910a27cf6b52b957eec8|75.8967|26.5928%|9
xCOLLECT|2f383e3d3497800fe5359ab204b21230|39.1180|18.3313%|5
xETH|9d21c50eb16123ed9bd399d8deee36c5|-19.3562|23.5566%|5
xRIVER|ae3c0acced96a76c2ecdef20f451c45a|70.3818|29.5619%|7
xSKY11|78ea67bf8e5e0f8a792010a11a566d77|-1.4221|8.6583%|7
xSKY12|2f479811d3a22db4d2edffcf069cd9a1|184.0201|16.4111%|7
xSOXL|4fc40dc35671af01d47b0b2cdd060c8a|45.3275|8.5193%|1
xSYN|cc0f4ac4210804ddc3b6ac945ff603c2|62.5537|22.7093%|3
xUSELESS|fb80b31dba0962c7efc8d2c9e1b4ed5e|-0.5214|23.0807%|4
xZRO|3099b694e9729c19d85e8887a40fc36c|19.6439|8.5975%|2
RIVERext|d61d553c022ed6be25393512fc5f6de8|113.1340|29.5619%|7
ETH1H|24bdd7dba8b4493b5e37fd6dede6efb6|28.4425|11.0699%|3

## 回归运行索引

样本|方案 2|方案 3
---|---|---
xBTW|9499beb9ccb8b91f599b18449003a536|9e0706b4c96e192a978bef731d7d55e8
xCOLLECT|107055a67ab83b985da3bf3329412483|989d1d2b56b4eaa3c70699af64d818e4
BLESSext|ddda4df00b13d5403ecd42e19297eda9|83eac0c7f4566ee1ab92bd45aaf9b447

<a id="baseline"></a>

## 最终决定与主研究配置

用户选定 J10 + P15 + 方案 3。普通首仓结构距离仅按当次价格检查，超距时暂时拦截。回到范围内仍须通过信号有效期、结构、EMA 和环境检查。不追溯恢复已过期信号。双 V 独立距离保持。EMA 仍为 2.5 ATR、2.5% 至 5%，VLow 距离仍为 6 ATR、6% 至 12%。选择依据是交易语义和调参可控性，接受 13 段少 3.70 U，未证实收益优势。方案 2 保留新行情对照，方案 1 封存。

VLow-075，复用三个重点区间的方案 3 运行并补跑其余 13 段，16 段均与 I100 方案 3 成交、权益、轮次逐字节一致。结果仅本机。下方为可复用的 BLESS 延长段完整示例，切换样本时替换市场、时间和相应信号周期。

```json
{
  "strategy_name": "r003_vlow",
  "research_version": "VLow-075",
  "market": {
    "exchange": "bitget",
    "symbol": "BLESSUSDT",
    "start": "2026-12-11T00:00",
    "end": "2026-12-20T21:00",
    "raw_interval": "1m",
    "use_cache": true
  },
  "trading": {
    "usdt_num": 100,
    "leverage": 10,
    "signal_interval": "15m"
  },
  "params": {
    "v_low_distance_atr": 6,
    "v_low_distance_min_ratio": 0.06,
    "v_low_distance_max_ratio": 0.12,
    "entry_max_ema_distance_atr": 2.5,
    "entry_min_ema_deviation_ratio": 0.025,
    "entry_max_ema_deviation_ratio": 0.05,
    "full_close_raise_distance_atr": 20,
    "full_close_raise_distance_min_ratio": 0.2,
    "full_close_raise_distance_max_ratio": 0.4,
    "small_tail_lower_atr": 2,
    "small_tail_lower_ratio": 0.03,
    "small_tail_upper_atr": 4,
    "small_tail_upper_ratio": 0.08,
    "large_tail_extreme_one_bar_ratio": 0.2,
    "large_tail_extreme_two_bar_ratio": 0.25,
    "large_tail_extreme_three_bar_ratio": 0.35,
    "large_tail_acceleration_base_ratio": 0.05,
    "decline_scope": 1,
    "decline_highs": 3,
    "retest_mode": 0,
    "weak_pair": 0,
    "reduce_mask": 4,
    "reserve_steps": 0.8,
    "raise_below_steps": 1,
    "four_pct": 50,
    "four_frequency": 0,
    "stair_above_steps": 0,
    "add_environment": 0,
    "skip_add_paths": 4,
    "tail_heat": 0,
    "tail_no_block": 0,
    "tail_min_sell": 50,
    "tail_loose": 40,
    "tail_tight": 20,
    "tail_min_step_mode": 1,
    "tail_life": 3,
    "four_trend": 1,
    "four_add_guard": 3,
    "core_allocation": 6,
    "core_cap": 0.8,
    "ignore_fill_count": 0,
    "round_budget_pct": 4,
    "new_open_limit": 0,
    "round_guard": 2,
    "round_threshold": 0.02,
    "first_budget_pct": 0,
    "first_size_study": 0,
    "loss_study": 1,
    "block_first_background": 0,
    "down_study": 0,
    "down_add_study": 4,
    "f_window_add": 1,
    "f_release": 1,
    "omit_add_above_high": 0,
    "guard_line_study": 10,
    "budget_from_first_add": 0,
    "budget_atr_mode": 0,
    "window_budget_mode": 0,
    "protected_share_pct": 0,
    "exempt_double_add": 0,
    "tail_extreme_mode": 0,
    "stop_reentry_mode": 5,
    "stop_reentry_steps": 1,
    "unified_anchor_mode": 2,
    "confirmed_interval_bars": 15,
    "entry_distance_current_only": 1
  }
}
```

样本|方案 3 run_id
---|---
BLESSext|83eac0c7f4566ee1ab92bd45aaf9b447
BCH|a0fa317d20f0d5f3ee1c7cf2fb8e3096
BLESS|8622873f7db46249c328a31d192ab748
ETH|249a66e262a4ef753eae4e3a41f7397b
xBTW|9e0706b4c96e192a978bef731d7d55e8
xCOLLECT|989d1d2b56b4eaa3c70699af64d818e4
xETH|fa0bdaefda718d1284f14bc00ad2cc21
xRIVER|19d7af89718449948fae1e0c8d9e298d
xSKY11|9fc80abc4a7630740977223bbfa3df65
xSKY12|1c616f4380870cea31a85b1f757011a8
xSOXL|ab644fbeb7b0758fe861061f822159e1
xSYN|4bc4f71c2f444f0059dc010375707b6a
xUSELESS|d58444c1996017cc9f96e003c3e4b795
xZRO|e917566c663c865c654daf956ebb6c6f
RIVERext|ccef62867788ebb4549b567135b9a6eb
ETH1H|a279f2da26c0c0f9e1025341fc2f4585
