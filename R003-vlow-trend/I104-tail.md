# I104 小鱼尾在大 ATR 下的启动

采用 I103 UT 为研究基准，含 U2、T2、方案 3、J10、P15、F 4%。R 等新行情，K2 在 W2 同一面板参数取 2。预算金额按持仓名义金额除以已成交档数再乘百分比，100 U × 10 倍 / 10 档下 4 对应约 4 U，约束新增风险，不承诺实际亏损上限。方案 2 搁置。下一项优先 P5、P10、P15。

## 设计与结论

[事前登记](S05-framework.md#当前主研究版本-f)。正式版 d8dfa83，研究 VLow-076 085f94a5d4f4f5332bcf9905a6e657ce2af2eea4。离线 vet、全量 Go 测试通过。共 17 段 × 3，均无缺口、缺失信号原因或质量错误。0 与 I103 UT 在 INIT 和旧 13 段的成交、轮次、权益逐字节一致。1 仅启动封顶，2 同步降温，二者三类文件在 17 段逐字节一致。所有样本均已看过，沿用原市场、费率和期末浮盈口径。

旧 13 段合计 510.3349 → 506.2986 U。BTW −7.7097，SKYAI 12 月 +3.6734，其余不变。INIT +2.7049，扩展 RIVER −6.7287，扩展 BLESS 与 ETH 1H 不变。扩展区间重叠，不叠加。暂留 0，不按 INIT 改默认值。

- INIT 12 月 20 日 02:01 入场 0.27238。03:28 极值 0.31453，EMA 间距 5.45%，原下界约 10.28%。封顶 5% 后建线，以结构 0.24324 起算回吐 40%，线 0.286014。03:49 分钟收盘 0.28142 减 0.85 档，净兑现 2.7157，小于余仓名义金额 165 × 2% = 3.30，H2 未抬线。04:10 余仓亏 16.6855。原 04:00 四滑窗减 1 档改为更早且更少量的减仓。末轮 −16.6747 → −13.9698，峰值浮盈 36.5849。仅降低启动门槛不足以实现利润保护。
- BTW 12 月 11 日 22:37 建线。持仓均价 4.15936，极值 4.19252，线 4.030836。22:47 在 4.02302 亏损减仓，随后未出现原 00:57 加仓，轮次 8.56 → 0.85。
- RIVER 扩展 12 月 19 日 04:48 在 1.171 提前卖 44.34 枚，10:13 在 1.324 少卖约 44 枚，所在已平轮次 67.13 → 60.40。仅要求保护线过成本无法解决该例。
- 可讨论仅对新增启动机会检查按保护线减仓能否覆盖余仓 H2 门槛，或分离过热识别与利润回吐基点。尚未测试。保留原始建线与核心仓规则。

## 结果与证据

每格为净收益 U / 最大权益回撤 %。时间为 UTC+8，右端不含。对应 run_id 按 0、1、2 排列。

|段|0|1|2|run_id|
|---|---|---|---|---|
|INIT 2026-12-16T21:00 至 2026-12-20T23:00|20.3195 / 30.683|23.0244 / 29.125|23.0244 / 29.125|65a43441ba1cb18c2ec282579a415c58<br>1aaf493bcf2e7aa7737ec00bebfffe22<br>46df3b8710c56c844f0a024a379e377a|
|BLESSext 2026-12-11T00:00 至 2026-12-20T21:00|-46.0679 / 51.230|-46.0679 / 51.230|-46.0679 / 51.230|4ed65a9b30c9823377c3b1a23585ee4e<br>a6d475714cee46cf0432a198cfbe776c<br>b17acc90f6a1d451bc0886526ebec45b|
|BCH 2026-12-11T12:00 至 2026-12-12T06:00|3.6363 / 4.489|3.6363 / 4.489|3.6363 / 4.489|5146cc1d664c6f7d4110e1e5cecb9209<br>1358b614f1eff4c5a54e42bc83461e42<br>3ca20b2b88ba828dc95afd5f44c56e39|
|BLESS 2026-12-11T00:00 至 2026-12-19T12:00|-33.0172 / 38.729|-33.0172 / 38.729|-33.0172 / 38.729|83cf77c2019adfec4484df469af68f91<br>5e1f7a95bb7329695cdf119d5dbade90<br>62decc6ad19db1d09f79cd46dd6b6b24|
|ETH 2026-12-16T21:00 至 2026-12-19T12:00|17.3358 / 8.791|17.3358 / 8.791|17.3358 / 8.791|c36f853cc6bef9eb1c834b95e02121e5<br>7f94d6316983633e24b154127dc4db40<br>707ccfb6ae760b8425417248e70a0f08|
|xBTW 2026-12-09T03:00 至 2026-12-19T03:00|81.2082 / 26.150|73.4985 / 25.531|73.4985 / 25.531|67ff14df00554246cfdd46ece34eb893<br>8c3ddde1af271092c754ef17b51d4414<br>547a685b09df84d44c2f9f452c408ecc|
|xCOLLECT 2026-12-05T00:00 至 2026-12-19T12:00|29.2419 / 21.906|29.2419 / 21.906|29.2419 / 21.906|ad6b1279b802b0755c695339d7e3a146<br>b63418333c87171d0eeeafbaef1e19e0<br>d13e6149f8d291483a3f028850d73c22|
|xETH 2026-12-08T09:00 至 2026-12-16T01:00|-20.2178 / 24.373|-20.2178 / 24.373|-20.2178 / 24.373|b39fde84902c7a203fbf7289b5b3b2e0<br>c062304083e5ddaa0054a119aabb3ebc<br>452d7e49ac55e14deecb60872efd83a3|
|xRIVER 2026-12-11T00:00 至 2026-12-19T00:00|85.6806 / 29.344|85.6806 / 29.344|85.6806 / 29.344|f3be1cc86fd886a344874248c0f73e5f<br>7561100d443502eccaf1678dc4e08f68<br>69fc9eda8af27b05b4c00e45bb7e82d8|
|xSKY11 2026-11-29T02:00 至 2026-11-30T11:00|-1.4221 / 8.658|-1.4221 / 8.658|-1.4221 / 8.658|087d01e4105f86cf83a546581a2faddb<br>211ba079a702b4b8131b9125c3e2bab1<br>863ed78050f5884abe7f38b4c69248d4|
|xSKY12 2026-12-04T12:00 至 2026-12-16T12:00|220.8491 / 15.309|224.5225 / 15.264|224.5225 / 15.264|9137b262f626844f6da054240d6d25b3<br>4fce007fece3b4ec96e14b5239fc2db9<br>28929a23ce4ca4715a0997465e89ab3d|
|xSOXL 2026-12-16T06:00 至 2026-12-18T06:00|45.3275 / 8.519|45.3275 / 8.519|45.3275 / 8.519|8b9a36620ed95cc09c56d083596a36cc<br>d124670f16ee4f7160ae09417d981d6e<br>6243f0ffbb38671940815717c289621c|
|xSYN 2026-12-10T16:00 至 2026-12-18T20:00|62.6104 / 22.709|62.6104 / 22.709|62.6104 / 22.709|2d37a24c264c6eb9f0ace2650b6e7608<br>42064a66a57a1d25eebb4b905445cb55<br>95cf315fe72aac8571185e67e4103bdb|
|xUSELESS 2026-12-04T12:00 至 2026-12-15T00:00|0.2243 / 25.736|0.2243 / 25.736|0.2243 / 25.736|a9e19b9d8aa0af1fd37e05e4cf4b9590<br>c2340164e9d637daa9e9b93c7138cedb<br>0776512931fbcc2f6a69912274ede448|
|xZRO 2026-10-30T06:00 至 2026-11-02T00:00|18.8780 / 8.598|18.8780 / 8.598|18.8780 / 8.598|55b696aaa62e62609e5a8b3538e655b3<br>ccda79719636c45ca5d30c45e4acebcb<br>df2589019dae25dfc320a07e45edd32f|
|RIVERext 2026-12-11T00:00 至 2026-12-20T21:00|136.9043 / 29.344|130.1756 / 29.344|130.1756 / 29.344|60696a07f0f58c761d581c487f3e3527<br>a76a5b055ff965d7a0a663f3c5e89ac6<br>2912c0bd0ca73534965df8f0ea976e6f|
|ETH1H 2026-12-08T09:00 至 2026-12-20T21:00|28.3465 / 17.454|28.3465 / 17.454|28.3465 / 17.454|65a37bc9f4891f194fe34b5dac3e4fa0<br>b11bd455ee71e0913620fa500afbf3c6<br>6375c4d4baba5b9d6d836a6a9c952e6f|

## 研究基准完整配置

换样本只替换 market 和 trading。

```json
{
  "strategy_name": "r003_vlow",
  "research_version": "VLow-076",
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
    "tail_start_mode": 0
  }
}
```
