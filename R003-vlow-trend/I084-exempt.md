# I084 双 V 加仓完全豁免 W2

[计划](S05-framework.md#i084-双-v-完全豁免-w2) · [26 次运行及哈希](I084-sha256.md)。VLow-064 2a1ebdd4b94b17ce7d6c2227504186a0cab2817c。I082 F 参数加 exempt_double_add=0 或 1。EX 跳过双 V 加仓的耗尽拦截和不足缩量，其余规则不变。13 段重复缓存，15m 信号、1m 原始行情、100 U、10 倍。参数、版本、区间、覆盖及原因完整。F 成交、轮次和权益逐字节复现 I082。每组 133 轮，首仓时间、类型及金额一致。每组 10 段末仓按末价估值。差额为 EX 减 F，合计不代表组合权益。

组|净额 U|已平轮 U|末仓轮 U|加仓次数|双 V 加仓次数|双 V 加仓名义额 U
---|---:|---:|---:|---:|---:|---:
F|444.4473|404.8784|39.5689|135|37|1990.48
EX|436.8369|391.6848|45.1521|138|41|2800.00

段|F 净额|EX 净额|净差|F 权益回撤 %|EX 权益回撤 %
---|---:|---:|---:|---:|---:
BCH|5.0933|6.3144|+1.2211|4.4282|5.4146
BLESS|-33.0885|-34.4226|-1.3341|38.7960|40.0467
ETH|17.3358|20.8870|+3.5513|8.7910|10.3248
xBTW|81.1732|77.3205|-3.8527|23.9541|25.6101
xCOLLECT|36.1388|36.1388|+0.0000|19.2994|19.2994
xETH|-25.9042|-26.2362|-0.3321|28.9448|29.0373
xRIVER|54.1412|47.9048|-6.2364|27.4706|31.1636
xSKY11|-1.4020|-0.9932|+0.4088|8.6583|8.6583
xSKY12|180.6817|180.1899|-0.4919|18.1758|18.6656
xSOXL|45.3275|45.3275|+0.0000|8.5193|8.5193
xSYN|68.4994|68.5281|+0.0288|24.0252|24.0252
xUSELESS|-3.1907|-5.3073|-2.1166|25.2984|27.7901
xZRO|19.6418|21.1852|+1.5434|8.8829|9.5854

## 结论

- 关闭双 V 预算后 5 段改善、6 段下降、2 段持平，9 段最大权益回撤率扩大、4 段持平。剔除 RIVER 后仍少 1.37 U。F 净额 ≥20 U 的 12 轮事后对照均未改变。
- 按首次差异分类，额度耗尽 4 轮全恶化，合计 −11.91 U。额度尚有剩余 11 轮 6 好 5 差，合计 +4.30 U，其中已平 −1.29 U，末仓 +5.58 U。后者包含后续额度耗尽的豁免，不能当成部分豁免实验。I083 关闭所有 W2 后的分组不等于本组结果。
- 按交易日志核实 21 笔超过当时原预算的双 V 成交，10 笔额度耗尽，11 笔额度不足。19 笔已有减仓。另两笔为 BLESS 普通首仓后已滑窗加仓和 USELESS 双 V 首仓后颈线加仓。无一笔直接对应普通首仓后未经其他加减仓的首次补仓。尚不能判断只给早期补仓豁免的价值。
- RIVER 12 月 13 日 19:15 已有两次减仓，双 V 形态加 100 U 后按原线预计从 −4.27 U 变为 −13.92 U，后续再减仓，22:32 全平。建议维持 F，不推广整轮豁免。

## 逐轮首差

日志分钟起点。整轮包含后续交易路径变化。

段|首仓|首差|额度档|F 首差|EX 首差|已平|F 整轮|EX 整轮|差
---|---|---|---:|---|---|---|---:|---:|---:
BCH|12-11 18:02|12-12 00:22|0.50520|double_v_neckline_add 50.52006|double_v_neckline_add 100|False|6.5982|7.8193|+1.2211
BLESS|12-12 22:15|12-13 21:15|0.11145|double_v_shape_add 11.14486|double_v_shape_add 50|True|-3.4729|-4.8021|-1.3292
BLESS|12-14 10:15|12-14 16:00|0.49838|double_v_shape_add 49.83808|double_v_shape_add 50|True|-4.1253|-4.1302|-0.0049
ETH|12-18 14:01|12-18 18:45|0.79695|double_v_shape_add 79.69453|double_v_shape_add 100.0|False|11.1207|14.6720|+3.5513
xBTW|12-13 12:17|12-13 14:58|0.00000|—|double_v_shape_add 50|True|-5.8630|-9.0161|-3.1530
xBTW|12-18 12:30|12-18 18:30|0.69315|double_v_shape_add 69.31523|double_v_shape_add 100|True|-2.7868|-3.4865|-0.6997
xETH|12-08 17:00|12-08 19:15|0.34520|double_v_neckline_add 34.52024|double_v_neckline_add 50|True|-3.6477|-3.9798|-0.3321
xRIVER|12-13 13:45|12-13 19:15|0.00000|—|double_v_shape_add 100|True|-3.4804|-9.7167|-6.2364
xSKY11|11-29 05:15|11-30 07:15|0.07794|double_v_shape_add 7.79443|double_v_shape_add 50|False|-1.4020|-0.9932|+0.4088
xSKY12|12-05 13:01|12-05 18:45|0.84996|double_v_shape_add 84.99599|double_v_shape_add 100|True|-4.0422|-4.5341|-0.4919
xSYN|12-13 09:15|12-13 20:23|0.41849|double_v_neckline_add 41.84922|double_v_neckline_add 50|True|-0.5704|-0.5416|+0.0288
xUSELESS|12-10 10:30|12-10 12:27|0.00000|—|double_v_neckline_add 50|True|-3.9260|-4.3344|-0.4084
xUSELESS|12-13 08:30|12-13 13:15|0.00000|—|double_v_shape_add 100|True|-4.0315|-6.1418|-2.1103
xUSELESS|12-14 13:07|12-14 16:15|0.17134|double_v_shape_add 17.13447|double_v_shape_add 50|False|-1.6452|-1.2431|+0.4021
xZRO|10-31 03:00|10-31 14:39|0.10325|double_v_shape_add 10.32538|double_v_shape_add 50|True|5.6429|7.1863|+1.5434

## 逐笔豁免

按 EX 当时持仓与全平价估算，沿用 W2 退出费。表中预计净额不代表实际最大亏损。此前成交数含首仓。

段|时间|类型|首仓|此前成交|此前减仓|额度档|名义额 U|预计加前|预计加后
---|---|---|---|---:|---:|---:|---:|---:|---:
BCH|12-12 00:22|double_v_neckline_add|v_low_first_entry_breakout|3|1|0.50520|100.00|-2.5299|-5.4399
BLESS|12-13 21:15|double_v_shape_add|v_low_first_entry_breakout|2|1|0.11145|50.00|-3.4459|-5.9319
BLESS|12-14 16:00|double_v_shape_add|v_low_first_entry_breakout|2|0|0.49838|50.00|-2.5370|-4.0048
ETH|12-18 18:45|double_v_shape_add|v_low_first_entry_higher_three_bar|2|1|0.79695|100.00|-2.3490|-4.4207
ETH|12-18 19:00|double_v_neckline_add|v_low_first_entry_higher_three_bar|3|1|0.00000|100.00|-4.4207|-6.5195
ETH|12-18 22:45|double_v_neckline_add|v_low_first_entry_higher_three_bar|5|2|0.00000|100.00|-5.5054|-9.5659
xBTW|12-13 14:58|double_v_shape_add|v_low_first_entry_breakout|2|1|0.00000|50.00|-6.1433|-9.5770
xBTW|12-18 18:30|double_v_shape_add|v_low_first_entry_breakout|2|1|0.69315|100.00|-1.5682|-5.0765
xETH|12-08 19:15|double_v_neckline_add|v_low_first_entry_double_v|2|1|0.34520|50.00|-3.1939|-4.3615
xRIVER|12-13 19:15|double_v_shape_add|v_low_stop_reentry|4|2|0.00000|100.00|-4.2703|-13.9243
xSKY11|11-30 07:15|double_v_shape_add|v_low_first_entry_double_v|3|2|0.07794|50.00|-3.8641|-4.7356
xSKY11|11-30 09:31|double_v_neckline_add|v_low_first_entry_double_v|4|2|0.00000|50.00|-4.7356|-6.2562
xSKY12|12-05 18:45|double_v_shape_add|v_low_first_entry_higher_three_bar|2|1|0.84996|100.00|-1.2446|-4.4864
xSYN|12-13 20:23|double_v_neckline_add|v_low_first_entry_double_v|3|1|0.41849|50.00|-2.8788|-4.2184
xUSELESS|12-10 12:27|double_v_neckline_add|v_low_first_entry_double_v|1|0|0.00000|50.00|-4.2583|-6.4872
xUSELESS|12-13 13:15|double_v_shape_add|v_low_first_entry_double_v|2|1|0.00000|100.00|-4.0282|-6.2957
xUSELESS|12-14 16:15|double_v_shape_add|v_low_first_entry_breakout|2|1|0.17134|50.00|-3.5185|-4.9236
xUSELESS|12-14 19:15|double_v_neckline_add|v_low_first_entry_breakout|3|1|0.00000|50.00|-4.7007|-6.6141
xZRO|10-31 14:39|double_v_shape_add|v_low_stop_reentry|5|1|0.10325|50.00|-3.6853|-5.2092
xZRO|10-31 16:45|double_v_shape_add|v_low_stop_reentry|7|2|0.00000|50.00|-4.1162|-5.6711
xZRO|10-31 17:00|double_v_neckline_add|v_low_stop_reentry|8|2|0.00000|50.00|-5.6711|-7.8871
