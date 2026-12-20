# I083 DFH 下移除 W2

[计划及实现](S05-framework.md#i083-去掉-w2) · [运行及哈希](I083-sha256.md)。复用 I082 F，新增 13 次 OFF，仅关闭 W2，保留 H2。原始 1m，策略 15m，100 U、10 倍，固定缓存区间。参数、版本、覆盖和原因检查通过。两组各 10 段末仓按末价估值。无四滑窗预算启动日志。每组 133 轮，首仓时间、类型及金额逐轮相同。按段求和不能视作组合权益。全部差额为 OFF 减 F。

组|净额 U|已平轮 U|末仓轮 U|加仓次数|加仓成交名义额 U
---|---:|---:|---:|---:|---:
F|444.4473|404.8784|39.5689|135|7165.48
OFF|414.9938|369.1234|45.8704|158|8925.00

段|F 净额|OFF 净额|净差|F 权益回撤 %|OFF 权益回撤 %|F 加仓|OFF 加仓
---|---:|---:|---:|---:|---:|---:|---:
BCH|5.0933|6.3144|+1.2211|4.4282|5.4146|3|3
BLESS|-33.0885|-32.0166|+1.0719|38.7960|37.7910|3|4
ETH|17.3358|21.9782|+4.6424|8.7910|10.3248|5|6
xBTW|81.1732|77.3205|-3.8527|23.9541|25.6101|6|7
xCOLLECT|36.1388|34.0962|-2.0426|19.2994|20.6470|31|32
xETH|-25.9042|-27.3419|-1.4378|28.9448|30.1010|9|10
xRIVER|54.1412|36.1282|-18.0131|27.4706|38.1373|14|19
xSKY11|-1.4020|-1.1105|+0.2914|8.6583|8.6583|2|3
xSKY12|180.6817|177.3879|-3.2938|18.1758|18.6656|8|10
xSOXL|45.3275|45.3275|+0.0000|8.5193|8.5193|7|7
xSYN|68.4994|60.9619|-7.5374|24.0252|24.0252|17|19
xUSELESS|-3.1907|-8.7350|-5.5443|25.2984|30.2844|17|23
xZRO|19.6418|24.6831|+5.0413|8.8829|9.5854|13|15

## 归因

- 关闭后 7 段净额下降、5 段增加、1 段不变。最大权益回撤率 9 段扩大、3 段不变、1 段缩小。RIVER 和 SYN 合计贡献约 25.55 U 劣化，排除二者仍少 3.90 U。按 F 事后选取净收益至少 20 U 的 12 轮均未改变。
- 首个成交差异为 F 未加而 OFF 加仓的 14 轮，13 轮变差，共 −39.30 U，均已平。新高 VLow 6 轮全变差共 −18.62，滑窗 5 轮 4 差共 −9.54，双 V 3 轮共 −11.14。首差为双 V 缩量的 10 轮，OFF 合计 +9.84 U，其中 +6.30 U 来自未平轮。两类均是整轮路径差，不能将其视为独立取消某条规则的效果。
- RIVER 12 月 14 日 00:50 四滑窗减仓，02:12 OFF 多加 100 U 新高 VLow，03:22 再减，04:55 全平。SYN 15 日 17:17 小鱼尾减仓，18:30 OFF 多加 100 U 新高 VLow，20:34 全平。普通加仓仍受 DFH 管理，双 V 先于普通环境判断。W2 在环境许可时仍约束整轮风险。
- 建议维持 F 4%。不能从本组估算 DFH 独立效果。双 V 正额度缩量可单独核查，勿按本轮事后分组直接取消。既有候选不变。

## 首次成交差异

日志分钟起点。减仓列表示差异前首次部分减仓，break_only 表示已有有效跌破而未减仓。无成交记 —。

段|F 首仓|首差|此前减仓|F 首差|OFF 首差|F 整轮|OFF 整轮|净差
---|---|---|---|---|---|---:|---:|---:
BCH|12-11 18:02|12-12 00:22|four_window_breakdown_reduction|double_v_neckline_add 50.52006|double_v_neckline_add 100|6.5982|7.8193|+1.2211
BLESS|12-12 22:15|12-13 03:24|four_window_breakdown_reduction|—|breakout_add 25|-3.4729|-2.3961|+1.0768
BLESS|12-14 10:15|12-14 16:00|break_only|double_v_shape_add 49.83808|double_v_shape_add 50|-4.1253|-4.1302|-0.0049
ETH|12-18 14:01|12-18 18:45|four_window_breakdown_reduction|double_v_shape_add 79.69453|double_v_shape_add 100.0|11.1207|15.7631|+4.6424
xBTW|12-13 12:17|12-13 14:58|four_window_breakdown_reduction|—|double_v_shape_add 50|-5.8630|-9.0161|-3.1530
xBTW|12-18 12:30|12-18 18:30|ema_deviation_reduction|double_v_shape_add 69.31523|double_v_shape_add 100|-2.7868|-3.4865|-0.6997
xCOLLECT|12-09 01:32|12-09 10:01|break_only|—|new_v_low_add 100|-1.2900|-3.3326|-2.0426
xETH|12-08 17:00|12-08 19:15|four_window_breakdown_reduction|double_v_neckline_add 34.52024|double_v_neckline_add 50|-3.6477|-3.9798|-0.3321
xETH|12-10 05:00|12-10 15:03|four_window_breakdown_reduction|—|new_v_low_add 100|-4.7873|-5.8929|-1.1057
xRIVER|12-13 08:16|12-13 11:29|four_window_breakdown_reduction|—|new_v_low_add 50|-6.0610|-6.8030|-0.7420
xRIVER|12-13 13:45|12-13 19:15|ema_deviation_reduction|—|double_v_shape_add 100|-3.4804|-9.7167|-6.2364
xRIVER|12-13 22:45|12-14 02:12|four_window_breakdown_reduction|—|new_v_low_add 100|-4.2284|-11.1554|-6.9270
xRIVER|12-14 22:49|12-15 10:00|break_only|—|breakout_add 50|-6.8891|-10.9967|-4.1077
xSKY11|11-29 05:15|11-30 07:15|four_window_breakdown_reduction|double_v_shape_add 7.79443|double_v_shape_add 50|-1.4020|-1.1105|+0.2914
xSKY12|12-05 13:01|12-05 18:45|four_window_breakdown_reduction|double_v_shape_add 84.99599|double_v_shape_add 100|-4.0422|-4.5341|-0.4919
xSKY12|12-08 10:03|12-08 11:52|ema_deviation_reduction|—|breakout_add 25|-1.3351|-4.1370|-2.8020
xSYN|12-13 09:15|12-13 20:23|four_window_breakdown_reduction|double_v_neckline_add 41.84922|double_v_neckline_add 50|-0.5704|-0.5416|+0.0288
xSYN|12-14 03:45|12-14 14:04|four_window_breakdown_reduction|—|breakout_add 25|-3.6163|-3.9936|-0.3773
xSYN|12-15 14:34|12-15 18:30|ema_deviation_reduction|—|new_v_low_add 100|1.4089|-5.7800|-7.1890
xUSELESS|12-07 23:22|12-08 02:30|ema_deviation_reduction|—|new_v_low_add 50|-3.6312|-4.2464|-0.6152
xUSELESS|12-10 10:30|12-10 12:27|break_only|—|double_v_neckline_add 50|-3.9260|-5.6745|-1.7485
xUSELESS|12-13 08:30|12-13 10:44|four_window_breakdown_reduction|—|breakout_add 50|-4.0315|-7.3587|-3.3272
xUSELESS|12-14 13:07|12-14 16:15|four_window_breakdown_reduction|double_v_shape_add 17.13447|double_v_shape_add 50|-1.6452|-1.4986|+0.1466
xZRO|10-31 03:00|10-31 14:39|four_window_breakdown_reduction|double_v_shape_add 10.32538|double_v_shape_add 50|5.6429|10.6842|+5.0413
