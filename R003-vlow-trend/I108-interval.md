# I108 G30 基准复核 P5、P10、P15

[回测前登记](S05-framework.md#当前主研究版本-f)。用户确认将 G30 纳入主研究基准，保留原 EMA 降温退出，暂用 P15。master d8dfa83，复用研究 VLow-079 5ac26ef1cff1ba2a30c94e263f11b8a0188f49f0。当前配置取 I107 G30，满仓保证金 100 U，浮盈门槛 30 U，若改保证金须同步换算。仅改 confirmed_interval_bars。比较前次正式确认 K 到同价或更高候选低点 K 的索引差，小于门槛即过滤，等于放行。更低候选不受此门槛限制。待确认候选间隔 15、J10、方案 3、U2、T2、F W2 默认 4 均保留。

## 结果

|样本或指标|P5|P10|P15|
|---|---:|---:|---:|
|旧 13 段含浮盈|468.96|513.66|516.12|
|扣除期末浮盈后|425.57|455.36|459.50|
|旧 13 段去 RIVER|421.56|420.58|430.43|
|旧 13 段加 INIT|543.66|588.79|539.14|
|旧 13 段含未平轮数|133|129|124|

旧 13 段 P10 相对 P15 收益 6 升、4 降、3 平，权益最大回撤率 3 段改善、4 段扩大、6 平。P5 回撤率 2 改善、6 扩大、5 平。分段求和仅比较策略，不代表同一账户。扩展三段与旧样本有重叠，不合计。已复用样本，INIT 也已知反例。

建议 P10 作为下一轮对照重点，同时保留 P15，不恢复 P5。P10 对旧样本影响不全是正向，加入 INIT 领先 49.65 U，扣掉 INIT 则落后 2.46 U。P10 对 P5 的优势也依赖 RIVER。建议待新行情验证，主基准间隔待用户决定。

- INIT 两个同价或更高候选的实际间隔都恰好 10。12 月 17 日 01:00 确认 K → 03:30 低点 0.15478，05:00 正式确认。P15 留在 0.15258，最高 0.21605 超过其 40% 门槛 0.213612，15:00 核心仓抬线至 0.18862215，15:11 全平。P10 的门槛 0.216692 未到，15:39 加仓，次日 10:30 全平。该轮 9.60 → 52.43。12 月 19 日 18:30 确认 K → 21:00 低点 0.29942，P10 22:42 加仓，轮次 19.68 → 28.95。12 月 20 日反抽末轮三组均亏 13.97。
- RIVER 12 月 18 日 13:15 确认 K → 14:30 低点 1.001，间隔 5。P5 15:45 防守确认将全平线从 0.9751 抬至 0.995995，20:18 出局，该轮 −22.28。P10/P15 持有至旧样本结束，浮盈 21.40，扩展后该轮均已平 +67.13。P10 相比 P15 旧段多 7.40 主要来自 12 月 13 日 22:45 少一次亏 7.44 的首仓。
- USELESS 12 月 9 日 12:12 同价 0.07928 动态滑窗首仓，P10 一档、P15 两档，该轮 4.62 / 13.12。旧 ETH 15m P10 比 P15 多 12 月 10 日 22:30、11 日 12:15 两次双 V 形态首仓，各亏 3.18、1.58。旧 ETH 最大权益回撤率 24.37% → 29.53%。ETH 1H 扩展另列。
- 本地 output/replays 下 I108-INIT.html、I108-RIVERext.html、I108-xUSELESS.html 为切片复盘，图中区间收益不等于整轮收益。

## 证据

51 次离线 CLI，报告提交、参数、600 根预热、计划实际根数核对，无缺口、质量错误、缺失原因。17 段 P15 的成交、轮次、权益逐字节复现 I107 G30。每格净收益 U / 最大权益回撤率 % / 期末浮盈 U，run_id 按列顺序。交易时间 UTC+8，区间右端不含。

|样本|P5|P10|P15|run_id|
|---|---|---|---|---|
|INIT 15m 2026-12-16T21:00 至 2026-12-20T23:00|74.7076 / 22.443 / 0.0000|75.1292 / 22.401 / 0.0000|23.0244 / 29.125 / 0.0000|03c67b4373f1d43f57d8f6695ca279aa<br>78ec0b6f44be36de64ec4092f169772f<br>cb79389a5025dfbfa2469c37943e72ee|
|BLESSext 15m 2026-12-11T00:00 至 2026-12-20T21:00|-42.8117 / 48.177 / 0.8057|-42.8117 / 48.177 / 0.8057|-46.0679 / 51.230 / 0.8057|de9c0f7d58930a9dc6c4b8c47492e0d7<br>fa6c0c2bffb80119f6229315f37a7ac0<br>93617d70ab512670b2181b623a28ea62|
|BCH 15m 2026-12-11T12:00 至 2026-12-12T06:00|3.6363 / 4.489 / 7.0276|3.6363 / 4.489 / 7.0276|3.6363 / 4.489 / 7.0276|b5bc4fc83f266eef9bfe9c0b514cdca0<br>7deb028e2fbf3f82537184d7cfe0b076<br>959fcff77452439d640d6ddefa7615f2|
|BLESS 15m 2026-12-11T00:00 至 2026-12-19T12:00|-32.4527 / 38.200 / 0.4928|-32.4527 / 38.200 / 0.4928|-33.0172 / 38.729 / 0.4928|fe2b4f20158acaef1a17cd6be85ef748<br>69a547ff0661ef8b0d87de6804a4db4f<br>ae376285f8c30346924dd51bb72c239d|
|ETH 15m 2026-12-16T21:00 至 2026-12-19T12:00|17.3358 / 8.791 / 12.2352|17.3358 / 8.791 / 12.2352|17.3358 / 8.791 / 12.2352|60c9ce0fbd7b537976f69fe1abd0f25e<br>b542f1d1821f670feb10927a2d4dff04<br>5b91441f0a33516fd3e32b84f75f0f37|
|xBTW 15m 2026-12-09T03:00 至 2026-12-19T03:00|86.6225 / 23.879 / 3.9148|82.1913 / 25.738 / 3.9148|81.2082 / 26.150 / 3.9148|42dc8b8708f23db72c3fd37d09e76a05<br>e9d6b399788abdadbcb1fbd31c88cd81<br>417fbb501d08ea194815a3af3885cfc0|
|xCOLLECT 15m 2026-12-05T00:00 至 2026-12-19T12:00|23.6959 / 24.032 / 6.9117|26.9697 / 23.451 / 6.9117|29.2419 / 21.906 / 6.9117|0052c3a951f6affeb98a6376f383e54d<br>170ad2add220862a0ef2ee056184b131<br>c70de50b230cf2ac4b84f4ee9e4e9f75|
|xETH 15m 2026-12-08T09:00 至 2026-12-16T01:00|-26.5312 / 30.472 / 0.0000|-25.5400 / 29.534 / 0.0000|-20.2178 / 24.373 / 0.0000|791dcec9fab2065c80af3db40aff89e2<br>486323a69094bfe9f0afefc054ae045f<br>ca79ff93382085d7eac9efc9580f6eea|
|xRIVER 15m 2026-12-11T00:00 至 2026-12-19T00:00|47.3979 / 31.461 / 6.4875|93.0813 / 25.158 / 21.4012|85.6806 / 29.344 / 21.4012|2fe388f93398c9da71fd0a21465898b5<br>7864b1ea7e85dbed138bc4d901eab8d8<br>fb118e2dc07f19a982ba2893d6847856|
|xSKY11 15m 2026-11-29T02:00 至 2026-11-30T11:00|-1.4020 / 8.658 / 1.1614|-1.4020 / 8.658 / 1.1614|-1.4221 / 8.658 / 1.1413|5468966f278cdf13716ca5608fe4c525<br>55144bb1945f4df9b0a2f13bc105c8ba<br>e404ebf5c58ece717e16630cbfd60f80|
|xSKY12 15m 2026-12-04T12:00 至 2026-12-16T12:00|218.5955 / 18.425 / 0.0000|218.0856 / 17.674 / 0.0000|223.4767 / 15.194 / 0.0000|a201f19295c2b8acc2a1338f0985ffd5<br>e70757b9a2faa1de8da343e3b86d7096<br>626c049557d8e8b48b10b4c6fbc37541|
|xSOXL 15m 2026-12-16T06:00 至 2026-12-18T06:00|48.4804 / 6.809 / 0.0000|48.4804 / 6.809 / 0.0000|48.4804 / 6.809 / 0.0000|ffe0b2642e8a00a754b6c8c680edbc52<br>1ea9e58173eb525b5ecfc337abb5481c<br>71bfc9ec1ffa8822cbef8485f8e360dc|
|xSYN 15m 2026-12-10T16:00 至 2026-12-18T20:00|67.8529 / 25.357 / 0.4132|68.8432 / 22.709 / 0.4132|62.6104 / 22.709 / 0.4132|74c47255705c0ec7a2555472062cd8af<br>0080fc87b71c7aebb85db354ec5d11da<br>a877b7c96663b1e5c09024dbf069111c|
|xUSELESS 15m 2026-12-04T12:00 至 2026-12-15T00:00|-4.8186 / 27.471 / -0.3669|-6.1160 / 28.491 / -0.3669|0.2243 / 25.736 / -0.3669|74500cb0293d4f88ed9d9b877fae1d0c<br>69f1c28bb4e8c76cd111d796eec6ced1<br>9e9e8224588caf8f1bf2e20952b35b79|
|xZRO 15m 2026-10-30T06:00 至 2026-11-02T00:00|20.5442 / 8.598 / 5.1082|20.5442 / 8.598 / 5.1082|18.8780 / 8.598 / 3.4420|6c337a4f45df0236a10a8ba0f13e6504<br>d29b139aa5ad16cc1c09b1d394515aca<br>d8ff9f51729c47e2108921648bf7e03a|
|RIVERext 15m 2026-12-11T00:00 至 2026-12-20T21:00|75.1595 / 31.461 / -4.3831|145.9066 / 25.158 / 0.0094|136.9043 / 29.344 / -0.2584|6c3554f8ae7d7d494a8aa6176973826c<br>756bd65a49c8d9c87631ac892426f1ac<br>f9cd27e7123529fbe18cdccc2cf324b5|
|ETH1H 1H 2026-12-08T09:00 至 2026-12-20T21:00|27.1138 / 18.509 / 20.1737|30.8601 / 15.303 / 20.1737|28.3465 / 17.454 / 20.1737|e675dd5e639a283ff3553c5de66f1cb9<br>39db17a093bba655089618b5448f5c65<br>f0160c3716e2108c1c77f306dc22fcb9|

## 主研究完整配置（G30，P15）

```json
{
  "strategy_name": "r003_vlow",
  "research_version": "VLow-079",
  "market": {
    "exchange": "bitget",
    "symbol": "INITUSDT",
    "start": "2026-12-16T21:00",
    "end": "2026-12-20T23:00",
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
    "first_size_study": 2,
    "loss_study": 1,
    "block_first_background": 0,
    "down_study": 0,
    "down_add_study": 4,
    "f_window_add": 1,
    "f_release": 1,
    "omit_add_above_high": 1,
    "guard_line_study": 10,
    "budget_from_first_add": 0,
    "budget_atr_mode": 0,
    "window_budget_mode": 0,
    "protected_share_pct": 0,
    "exempt_double_add": 0,
    "tail_extreme_mode": 2,
    "stop_reentry_mode": 5,
    "stop_reentry_steps": 1,
    "unified_anchor_mode": 2,
    "confirmed_interval_bars": 15,
    "entry_distance_current_only": 1,
    "tail_start_mode": 0,
    "tail_cost_base": 0,
    "tail_float_usdt": 30.0,
    "tail_keep_mode": 0
  }
}
```
