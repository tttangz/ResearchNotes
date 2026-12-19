# S04 冻结验证

## I047 四段用户指定行情

先登记再评估。用户依次给出宽幅震荡、阶梯形上涨、阴跌、洗盘续涨候选，按实测复核走势。Bitget USDT 永续，北京时间 2026 年 12 月，右端不含。COLLECT 05 日 00 至 19 日 12，ETH 16 日 21 至 19 日 12，BLESS 11 日 00 至 19 日 12，BCH 11 日 12 至 12 日 06（更正后）。BLESS 与旧样本重叠 47 小时，另预设从 12 日 23 点空仓启动至 19 日 12 点的 FRESH，和完整 BLESS 分开统计，不能重复计数。ETH 交易区间不重叠，预热有旧数据。多币时间交叉，存在共同市场因素。

VLow-036 a6e080e，冻结 D5H、A3H，另以同构建内置 vlow_tail 默认参数为参照，与 master 的内置策略无差异。15m 信号预热 600 根，1m 回放，100 USDT、10 倍。按冻结标准比较交易路径、回撤、转亏、趋势机会和 H2 退出，末仓单列。不调参，不启用 X10。初始库 SHA256 F05EF96B95BFD7FF2F86CF38D4C389702F5476A88DF3FD2EA36B420C1244F206。


### I047 首批判断

COLLECTUSDT 的 Bitget USDT 永续校验返回 40034（失败 ID 4ace286c9754c49211b38dce5bf45e19），公开合约列表未列此名。现货仅查走势，不进合约统计。Bitget spot history-candles 15min 排序截断后 1392 根连续，首开 0.025702、最低 0.020388、最高 0.033638、末收 0.029895。原始七页合并临时文件 .tmp/i47spot.json，含区间前八根。随后确认改用币安永续，见本页末尾。

其余三段和 BLESS 后段共 12 份运行，无行情、预热缺口。末轮未平，按最后一分钟估值。行情库更新后 SHA256 0a329dd807ae47eb88fcab771757f935a828f9b6c074172a29378e8a48a3e202，仅本机。以下数据沿用用户指定截止点，不提前调参。

- ETH、BCH 和去重后 BLESS 后段各自独立起步，简单相加正式版 −21.48、D5H −21.73、A3H −20.50 USDT。若取用户完整 BLESS 则分别 −37.59、−34.04、−32.81。三段不组成投资组合。两版尚不能判优。
- ETH 两候选成交相同。18 日 18:00 四减，18:45 双 V 有资格，抬线到 1413.696 仍低于均价 1434.21，正式版在 18:45、19:00 双 V 连加，候选到 19 日 05:54 才加。BCH 11 日 23:15 候选全平线 178.8214 低于均价 181.13，正式版同刻和次日 00:22 双 V 加仓，候选到 04:52 才恢复。两段已平合计正式版 3.27、两候选 4.71，末轮分别 28.48、9.75、9.96。观察减后成本限制的代价，不能将全部差异归给一个参数。
- BLESS 后段 H2 在 13 日 10:00 保护同一轮 +1.57，之后连续八轮亏损。14 日 10:15 轮峰值约 5.8，A3H 两次四减收 −3.47，D5H 收 −4.39。19:33、21:27 两轮三 K 包络均无有效浮盈，三版分别亏 7.16、9.24。H2 在 ETH 和 BCH 没有触发，不能据此评价深洗后续涨。优先补宽幅震荡永续样本，继续冻结两版。

## 已完成区间

OLD 为正式版，FRESH 为 BLESS 无重叠后段独立启动。末轮按末价估值，已平加末轮为总净额。权益回撤按峰值权益，本金回撤按 100 USDT 初始本金。最低列为最低累计净额。转亏列只统计曾达 5 USDT 的已平轮次。

|样本|组|净额|已平|末轮|权益回撤%|本金回撤%|最低|总轮|已平轮|转亏|H2|四减|小鱼尾|加仓|
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|ETH|OLD|25.7953|5.5939|20.2014|9.49|10.62|0.00|2|1|0/1|0|3|1|7|
|ETH|D5H|14.3644|6.2150|8.1494|8.01|9.11|0.00|2|1|0/1|0|3|0|2|
|ETH|A3H|14.3644|6.2150|8.1494|8.01|9.11|0.00|2|1|0/1|0|3|0|2|
|BLESS|OLD|-69.3403|-68.9627|-0.3775|79.73|84.70|-78.47|15|14|2/2|0|13|1|7|
|BLESS|D5H|-48.4979|-49.4835|0.9855|54.77|58.42|-51.75|13|12|1/2|1|8|1|1|
|BLESS|A3H|-47.4770|-48.4625|0.9855|53.81|57.40|-50.73|13|12|1/2|1|11|1|1|
|BCH|OLD|5.9552|-2.3259|8.2811|5.99|6.66|-2.92|2|1|0/0|0|2|1|4|
|BCH|D5H|0.0948|-1.5049|1.5997|2.33|2.33|-2.30|2|1|0/0|0|2|0|1|
|BCH|A3H|0.3071|-1.5049|1.8120|2.12|2.12|-2.09|2|1|0/0|0|3|0|1|
|FRESH|OLD|-53.2313|-52.8537|-0.3775|66.43|74.48|-62.36|11|10|1/1|0|9|0|6|
|FRESH|D5H|-36.1935|-37.1790|0.9855|44.96|49.47|-39.45|10|9|1/2|1|5|1|1|
|FRESH|A3H|-35.1725|-36.1581|0.9855|44.04|48.45|-38.43|10|9|1/2|1|8|1|1|

## 行情

|样本|首开|末收|涨跌%|最高|最低|
|---|---:|---:|---:|---:|---:|
|ETH|1376.06|1557.49|13.18|1573.59|1303.65|
|BLESS|0.018119|0.009381|-48.23|0.018346|0.007321|
|BCH|182.25|188.5|3.43|191.44|178.56|
|FRESH|0.012141|0.009381|-22.73|0.014718|0.007321|

[运行 ID 与六文件 SHA256](I047-sha256.md)

## 逐轮交易

交易时间按 1m K 起点。

|段|组|首仓|结束|入口|峰值|净额|退出|
|---|---|---|---|---|---:|---:|---|
|ETH|OLD|17 02:36|18 10:34|v_low_first_entry_higher_three_bar|11.938|5.594|v_low_stop|
|ETH|OLD|18 14:01|未平|v_low_first_entry_higher_three_bar|22.963|20.201|估值|
|ETH|D5H|17 02:36|18 10:34|v_low_first_entry_higher_three_bar|13.671|6.215|v_low_stop|
|ETH|D5H|18 14:01|未平|v_low_first_entry_higher_three_bar|9.680|8.149|估值|
|ETH|A3H|17 02:36|18 10:34|v_low_first_entry_higher_three_bar|13.671|6.215|v_low_stop|
|ETH|A3H|18 14:01|未平|v_low_first_entry_higher_three_bar|9.680|8.149|估值|
|BLESS|OLD|11 14:17|11 15:45|v_low_first_entry_higher_three_bar|1.685|-4.398|v_low_stop|
|BLESS|OLD|11 20:08|11 23:27|v_low_first_entry_breakout|10.628|-1.890|v_low_stop|
|BLESS|OLD|12 10:41|12 11:38|v_low_first_entry_higher_three_bar|0.926|-3.274|v_low_stop|
|BLESS|OLD|12 15:15|12 17:39|v_low_first_entry_higher_three_bar|0.000|-5.644|v_low_stop|
|BLESS|OLD|12 22:15|13 22:56|v_low_first_entry_breakout|11.958|-2.841|v_low_stop|
|BLESS|OLD|14 03:30|14 17:09|v_low_first_entry_breakout|3.562|-8.382|v_low_stop|
|BLESS|OLD|14 19:33|14 19:57|v_low_first_entry_higher_three_bar|0.000|-7.158|v_low_stop|
|BLESS|OLD|14 21:27|14 22:17|v_low_first_entry_higher_three_bar|0.000|-9.238|v_low_stop|
|BLESS|OLD|15 08:16|15 14:51|v_low_first_entry_breakout|2.231|-3.338|v_low_stop|
|BLESS|OLD|15 15:49|15 20:07|v_low_first_entry_breakout|3.079|-2.018|v_low_stop|
|BLESS|OLD|15 23:32|16 00:32|v_low_first_entry_breakout|0.181|-7.289|v_low_stop|
|BLESS|OLD|16 13:47|16 17:18|v_low_first_entry_breakout|0.434|-2.072|v_low_stop|
|BLESS|OLD|16 19:01|16 22:07|v_low_first_entry_breakout|1.814|-4.968|v_low_stop|
|BLESS|OLD|17 00:16|17 10:53|v_low_first_entry_breakout|1.074|-6.455|v_low_stop|
|BLESS|OLD|18 23:51|未平|v_low_first_entry_breakout|5.668|-0.378|估值|
|BLESS|D5H|11 14:17|11 15:45|v_low_first_entry_higher_three_bar|1.685|-3.988|v_low_stop|
|BLESS|D5H|11 20:08|11 22:48|v_low_first_entry_breakout|10.653|1.454|round_profit_guard|
|BLESS|D5H|12 10:41|12 11:38|v_low_first_entry_higher_three_bar|0.926|-3.316|v_low_stop|
|BLESS|D5H|12 15:15|12 17:39|v_low_first_entry_higher_three_bar|0.000|-5.421|v_low_stop|
|BLESS|D5H|12 22:15|13 22:56|v_low_first_entry_breakout|4.575|-3.328|v_low_stop|
|BLESS|D5H|14 10:15|14 17:09|v_low_first_entry_breakout|5.761|-4.391|v_low_stop|
|BLESS|D5H|14 19:33|14 19:57|v_low_first_entry_higher_three_bar|0.000|-7.158|v_low_stop|
|BLESS|D5H|14 21:27|14 22:17|v_low_first_entry_higher_three_bar|0.000|-9.238|v_low_stop|
|BLESS|D5H|15 08:16|15 14:51|v_low_first_entry_breakout|2.231|-2.698|v_low_stop|
|BLESS|D5H|15 15:49|15 20:07|v_low_first_entry_breakout|3.079|-1.530|v_low_stop|
|BLESS|D5H|16 19:01|16 22:07|v_low_first_entry_breakout|0.566|-4.173|v_low_stop|
|BLESS|D5H|17 00:16|17 10:53|v_low_first_entry_breakout|1.074|-5.697|v_low_stop|
|BLESS|D5H|19 11:00|未平|v_low_first_entry_breakout|3.471|0.986|估值|
|BLESS|A3H|11 14:17|11 15:45|v_low_first_entry_higher_three_bar|1.685|-3.988|v_low_stop|
|BLESS|A3H|11 20:08|11 22:48|v_low_first_entry_breakout|10.653|1.454|round_profit_guard|
|BLESS|A3H|12 10:41|12 11:38|v_low_first_entry_higher_three_bar|0.926|-3.316|v_low_stop|
|BLESS|A3H|12 15:15|12 17:39|v_low_first_entry_higher_three_bar|0.000|-5.421|v_low_stop|
|BLESS|A3H|12 22:15|13 22:56|v_low_first_entry_breakout|4.575|-3.328|v_low_stop|
|BLESS|A3H|14 10:15|14 17:09|v_low_first_entry_breakout|5.761|-3.469|v_low_stop|
|BLESS|A3H|14 19:33|14 19:57|v_low_first_entry_higher_three_bar|0.000|-7.158|v_low_stop|
|BLESS|A3H|14 21:27|14 22:17|v_low_first_entry_higher_three_bar|0.000|-9.238|v_low_stop|
|BLESS|A3H|15 08:16|15 14:51|v_low_first_entry_breakout|2.231|-2.599|v_low_stop|
|BLESS|A3H|15 15:49|15 20:07|v_low_first_entry_breakout|3.079|-1.530|v_low_stop|
|BLESS|A3H|16 19:01|16 22:07|v_low_first_entry_breakout|0.566|-4.173|v_low_stop|
|BLESS|A3H|17 00:16|17 10:53|v_low_first_entry_breakout|1.074|-5.697|v_low_stop|
|BLESS|A3H|19 11:00|未平|v_low_first_entry_breakout|3.471|0.986|估值|
|BCH|OLD|11 12:15|11 15:48|v_low_first_entry_double_v|0.027|-2.326|v_low_stop|
|BCH|OLD|11 18:02|未平|v_low_first_entry_breakout|13.499|8.281|估值|
|BCH|D5H|11 12:15|11 15:48|v_low_first_entry_double_v|0.027|-1.505|v_low_stop|
|BCH|D5H|11 18:02|未平|v_low_first_entry_breakout|3.310|1.600|估值|
|BCH|A3H|11 12:15|11 15:48|v_low_first_entry_double_v|0.027|-1.505|v_low_stop|
|BCH|A3H|11 18:02|未平|v_low_first_entry_breakout|3.522|1.812|估值|
|FRESH|OLD|13 03:24|13 22:56|v_low_first_entry_breakout|12.112|-1.937|v_low_stop|
|FRESH|OLD|14 03:30|14 17:09|v_low_first_entry_breakout|3.562|-8.382|v_low_stop|
|FRESH|OLD|14 19:33|14 19:57|v_low_first_entry_higher_three_bar|0.000|-7.158|v_low_stop|
|FRESH|OLD|14 21:27|14 22:17|v_low_first_entry_higher_three_bar|0.000|-9.238|v_low_stop|
|FRESH|OLD|15 08:16|15 14:51|v_low_first_entry_breakout|2.231|-3.338|v_low_stop|
|FRESH|OLD|15 15:49|15 20:07|v_low_first_entry_breakout|3.079|-2.018|v_low_stop|
|FRESH|OLD|15 23:32|16 00:32|v_low_first_entry_breakout|0.181|-7.289|v_low_stop|
|FRESH|OLD|16 13:47|16 17:18|v_low_first_entry_breakout|0.434|-2.072|v_low_stop|
|FRESH|OLD|16 19:01|16 22:07|v_low_first_entry_breakout|1.814|-4.968|v_low_stop|
|FRESH|OLD|17 00:16|17 10:53|v_low_first_entry_breakout|1.074|-6.455|v_low_stop|
|FRESH|OLD|18 23:51|未平|v_low_first_entry_breakout|5.668|-0.378|估值|
|FRESH|D5H|13 03:24|13 10:00|v_low_first_entry_breakout|10.018|1.566|round_profit_guard|
|FRESH|D5H|13 21:15|13 22:56|v_low_first_entry_double_v|0.717|-3.861|v_low_stop|
|FRESH|D5H|14 10:15|14 17:09|v_low_first_entry_breakout|5.761|-4.391|v_low_stop|
|FRESH|D5H|14 19:33|14 19:57|v_low_first_entry_higher_three_bar|0.000|-7.158|v_low_stop|
|FRESH|D5H|14 21:27|14 22:17|v_low_first_entry_higher_three_bar|0.000|-9.238|v_low_stop|
|FRESH|D5H|15 08:16|15 14:51|v_low_first_entry_breakout|2.231|-2.698|v_low_stop|
|FRESH|D5H|15 15:49|15 20:07|v_low_first_entry_breakout|3.079|-1.530|v_low_stop|
|FRESH|D5H|16 19:01|16 22:07|v_low_first_entry_breakout|0.566|-4.173|v_low_stop|
|FRESH|D5H|17 00:16|17 10:53|v_low_first_entry_breakout|1.074|-5.697|v_low_stop|
|FRESH|D5H|19 11:00|未平|v_low_first_entry_breakout|3.471|0.986|估值|
|FRESH|A3H|13 03:24|13 10:00|v_low_first_entry_breakout|10.018|1.566|round_profit_guard|
|FRESH|A3H|13 21:15|13 22:56|v_low_first_entry_double_v|0.717|-3.861|v_low_stop|
|FRESH|A3H|14 10:15|14 17:09|v_low_first_entry_breakout|5.761|-3.469|v_low_stop|
|FRESH|A3H|14 19:33|14 19:57|v_low_first_entry_higher_three_bar|0.000|-7.158|v_low_stop|
|FRESH|A3H|14 21:27|14 22:17|v_low_first_entry_higher_three_bar|0.000|-9.238|v_low_stop|
|FRESH|A3H|15 08:16|15 14:51|v_low_first_entry_breakout|2.231|-2.599|v_low_stop|
|FRESH|A3H|15 15:49|15 20:07|v_low_first_entry_breakout|3.079|-1.530|v_low_stop|
|FRESH|A3H|16 19:01|16 22:07|v_low_first_entry_breakout|0.566|-4.173|v_low_stop|
|FRESH|A3H|17 00:16|17 10:53|v_low_first_entry_breakout|1.074|-5.697|v_low_stop|
|FRESH|A3H|19 11:00|未平|v_low_first_entry_breakout|3.471|0.986|估值|

### I047 补测 COLLECT

用户确认币安有合约，Bitget 为现货。选择币安 USDT 永续验证原定区间。先固定为仅变更 exchange，沿用相同费用与预热，正式版与两候选同源对照。单列跨市场结果，Bitget 现货仅对齐同时间 15m 收盘检查走势，不并入合约数据。

### COLLECT 币安永续结果

沿用 Bitget 实验的模拟费用（开 0、平 0.12%，无资金费率、滑点或强平），不代表币安实际账户成本。20880 根 1m、预热 600 根完整。首开 0.02579，末收 0.03000（+16.32%），最低 0.02012，最高 0.03389。对齐 1392 根 15m 收盘，币安永续相对 Bitget 现货绝对价差中位数约 0.42%，最大约 0.70%。

|组|净额|已平|末轮估值|权益回撤%|本金回撤%|最低|轮数|已平轮|转亏|H2|四减|小鱼尾|加仓|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|OLD|30.9318|17.0293|13.9026|18.12|25.86|-4.22|22|21|2/6|0|28|7|34|
|D5H|37.9674|24.2961|13.6713|17.73|26.76|-3.37|22|21|2/6|0|15|5|21|
|A3H|39.8105|26.1392|13.6713|15.09|22.38|-3.37|22|21|1/6|0|26|9|22|

12 月 5 日 12:00 和 7 日 06:45 两轮贡献集中。事后拆分 9 日起开仓且期末已平的轮次，正式版 −20.69、D5H −21.58、A3H −17.21。末轮分别 +13.90、+13.67、+13.67，尚未平仓。两候选 H2 均未触发。A3H 在本段更好，不能据整段盈利推断震荡保本。

[补测摘要](I047-sha256.md)

## I048 减仓后加仓成本门槛

用户要求 BLESS 仅用 12 月 11 日 00:00 至 19 日 12:00 完整区间。ETH、BCH 按 I047。三段转作研发，正式版仅作背景。VLow-036 不动源码。B 复跑冻结配置，U 仅 add_policy=0 取消成本检查（含 D5H 未卖先限），R 仅 restore_rule=6 在最近一次实际减仓为四滑窗且当前价达到毛均价时放行至本轮历史峰值档位，L 仅 growth_mode=5 在已减仓且成本条件未过时按距全平线单笔风险最多约 1 USDT 恢复至峰值。止损滑点与手续费不在该限额内。R/L 原门槛通过时沿用原量。其他开仓限制、信号与 H2 不变。对照 I047 交易、轮次、权益，分别看趋势末仓与已平净额、回撤、BLESS 连续打损和新增路径。先检查首笔分歧，不能用三段合计替代判断。

### I048 追加反例检查

主对照 B 完整复现。观察到 R 在三段净额均提升但 ETH 和 BCH 增量为末仓，BLESS 主要来自 12 日 22:15 一轮。固定 U、R 在 I046 除 BLESS 外九段与 I047 币安 COLLECT 追加对照，沿用原始完整区间，BLESS 仍仅用本轮完整段。检查去最大段、已平仓增量、回撤及加仓次数。追加样本均已看过，不能当作独立验证。

R 在 RIVER 和 USELESS 出现连续扩亏。追加同样十段 L，检查限量能否控制代价，其他条件不变。

### I048 结果

[区间与成交](I048-add.md)。84 次新回放，主样本 6 组基准交易、轮次和权益逐字节复现 I047，追加 20 份原基准。U/R/L 在 ETH、BCH 的净增均来自末仓。完整 BLESS 中 U 分别多亏 0.57/0.54，R 少亏 2.50/1.03（D5H/A3H），L 少亏 1.23/0.20。R 的改善主要来自 12 日 22:15 轮，13 日 03:24 滑窗加仓，08:54 小鱼尾兑现，两版由 −3.33 到 −0.83。A3H 在 14 日 16:00 恢复新 V 又多亏 1.47。追加十段 U/R/L 合计均为负，特别是 RIVER，R 在 13 日 19:15 恢复双 V 形态加仓，D5H 该轮多亏 4.33。不能普遍解限。

## I049 限定双 V 恢复

事后提出路径归因，全部段落已用于研发。仅在 I048 R 能放行而原策略不允许时，限定 7 双 V、8 仅形态、9 仅颈线，继续要求最近一次实减来自四滑窗、价格达到均价、最多恢复旧峰。仍检查原信号、距离、背景及各路径实际条件，正常获准的路径不变。复跑基准与 3 组，两版各 13 段。未调整 H2 或任何比例。若结果仅靠末仓或极少案例，不替换冻结版本。

### I049 结果

[VLow-037 逐段、区间、加仓](I049-add.md)，提交 1d45301。新增 104 次，26 份基准的交易、轮次、权益文件与原回放逐字节一致。go vet、全量测试、研究包竞态通过。默认 restore_rule 仍为 0，原冻结构建 VLow-036 继续保留。

- 两个底版顺序均为 D5H、A3H。V 和 S 在 BLESS 13 日 21:15 额外做了 0.5 档形态加仓，均多亏 1.47。RIVER 13 日 19:15 类似，分别多亏 4.33、4.45。N 在 BLESS、RIVER 的交易及权益均与冻结组逐字节一致。
- N 在 ETH 18 日 19:00 以 1442.27 补 1 档，21:13 四减，22:45 以 1471.76 补 1 档，22:54 小鱼尾又减。两版截至末价均多 2.17，权益回撤 8.01% → 9.04%。BCH 12 日 00:22 以 183.96 补 0.5 档，比原 04:52 早 4 小时 30 分，分别多 0.93、0.63。
- 静态压力检查仅对未平轮假设余仓按期末本地全平线立刻卖出，扣 0.12% 退出费，不模拟中途其他动作。ETH 1481.86345 时两版原轮 −1.25、N −2.02。BCH 185.35855 时 D5H −1.11 → −0.20，A3H −0.90 → +0.24。ETH 增量较依赖末价。旧 ETH 8 日 19:15 的颈线回补于 22:45 止损，两版均少 1.07。
- N 主三段增量 +3.094/+2.798，全在未平轮。追加十段 −0.739/−2.937，已平 −0.537/−2.326。13 段各自算术增量 +2.36/−0.14。N 留作观察。保留成本限制及两版冻结参数。后续重点看新样本中收复颈线后能否持续、反复回补代价及末轮最终走势。COLLECT 仅作追加反例，不开展震荡专题。

## I050 已实现利润和减后成本限制

只研究第 3 点。新高 V 解除留待讨论。双 V 不单独放宽。I049 同 13 段，BLESS 全段，D5H/A3H 各跑 B 冻结、C 半数、F 全数、P 实抬。profit_credit 依次 0/1/2/3。C/F 仅在原检查未通过时用本轮累计净利对应比例覆盖余仓按全平线卖出的亏损（含预计 0.12% 退出费），加仓前重算。P 仅在部分减仓成交价高于均价且半数净利可覆盖上述亏损时将实际全平线及其买回参考抬至均价，持仓结构锚点不变。均保留 H2。检查成交、回撤、已平和未平收益、趋势被洗及阴跌代价，不挑参数。

### I050 结果

VLow-038 7df4503。[104 次逐段结果](I050-add.md)及[运行 ID 和校验](I050-sha256.md)仅本机。沿用 I049 同输入，逐份检查参数、窗口、预热、缺口、信号及进度，26 份冻结组的交易、轮次和权益逐字节匹配。go vet、全量测试、研究包竞态通过。两版均为研究候选，暂不推送。D5H / A3H 的 13 段算术净差（USDT）全部来自已平轮，旧样本不算独立验证。

- 两种减仓均计入 RoundPnL，H2 用扣费后净额动态判断退出，未写入 LocalClose。C/F 也使用该净额，但无 H2 的 2% 启用门槛，且仅检查加仓前余仓，无法保证加仓后仍受保护。
- ETH、BCH、完整 BLESS 的三个变体与原版交易、轮次和权益文件完全一致。ETH 18 日 18:00 本轮已实现 −0.80，21:13 后 −0.91。BCH 11 日 23:00 后 −0.43 / −0.22。收复时没有可用利润。
- C +11.75 / +4.72，SOXL 17 日 02:45、04:01 恢复滑窗贡献 +6.76 / +4.76，回撤增加 1.05 / 0.99 个百分点。BTW 10 日 01:17 D5H 颈线回补，整轮 +5.02。剔除这两段 C 约 −0.04 / −0.04。USELESS 的变化来自 6 日，非后段阴跌。C 观察。
- F +6.47 / −3.17。SYN 15 日 17:17 小鱼尾后净利 3.0685，18:30 新高 V 加仓令成本 62.5 → 162.5，H2 比例 4.91% → 1.89%，跌破 2%。原 20:34 H2 退出 +1.41，现 20:35 止损 −5.72 / −4.48。淘汰 F。检验新高 V 解限时重点复查此处。
- P +4.53 / −0.42。BTW D5H 10 日 01:00 快照全平线 1.8283125 → 1.87374，结构锚点 1.8375 不动。13 段两版的全平时间和原因均未变，不能推断新样本没有洗出风险。不采用。
- 维持冻结。下轮单独讨论正式新高 V 抬锚解除风险状态，保留双 V 原设计。双 V 加仓原意包含弥补背景锁下普通首仓减半导致的底部欠仓，暂不专门修改。

## I051 新高 V 与减仓后加仓限制

沿用 I050 的 13 段和两版冻结配置，profit_credit=0。B/J1/J2/J3 对应 upgrade_release 0/1/2/3。J1 在正式 V 升级锚点时解除此前减仓及独立四滑窗限制，J3 另要求该 V 本身实际抬升全平线。保留 H2 减仓历史，后续新风险事件重新设限。J2 只让新高 V 加仓跳过成本检查，保留其他风控。优先核对 ETH、BCH、完整 BLESS 和 SYN，再看已平、未平、回撤及反例。不叠加其他研究开关。
