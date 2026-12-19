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
