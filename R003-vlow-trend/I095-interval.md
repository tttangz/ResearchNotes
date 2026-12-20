# I095 正式确认后同价或更高候选间隔

[计划](S05-framework.md#i095-正式确认后候选间隔) · [运行及哈希](I095-sha256.md) · [J10](I094-reentry.md)

VLow-072 a52519cf57758f7e911e7bb56d03eda7aade0c6b。I094 Jplus 仅更新研究版本及新增 confirmed_interval_bars=5/10/15（P5/P10/P15）。起点是前一正式确认 K，终点是新候选低点 K，达到间隔即可。仅限同价或更高候选，更低点不受此项约束。待确认候选间隔 15、打损买回间隔 10、左侧实体截断及右侧确认均保持。参数按实例隔离，R003 的各下游共用该低点序列。其他策略仍为 5。

13 段研发样本，100 U、10 倍、15m 信号、1m 行情。39 次参数、提交、覆盖、预热、缺口、信号原因核验通过。P5 的成交、轮次及权益逐字节复现 I094 J10。go vet、全量测试、结构指标与研究包竞态通过。每组 10 段含末价估值，分段加总只用于对照。

组|净额|已平轮|未平轮|去 RIVER|正式确认事件|交易轮|新高加仓|买回|最大权益回撤改善/扩大段
---|---:|---:|---:|---:|---:|---:|---:|---:|---
P5|428.5323|388.3402|40.1921|394.3841|658|131|53|10|0/0
P10|467.3386|411.4237|55.9149|389.5561|625|127|49|9|4/3
P15|468.1134|413.0517|55.0617|397.7316|582|122|44|10|6/2

## 分段净额 / 最大权益回撤 %

段|P5|P10|P15|P10 减 P5|P15 减 P5
---|---:|---:|---:|---:|---:
BCH|5.0933 / 4.428|5.0933 / 4.428|5.0933 / 4.428|+0.0000|+0.0000
BLESS|-33.0885 / 38.796|-33.0885 / 38.796|-33.6529 / 39.325|+0.0000|-0.5645
ETH|17.3358 / 8.791|17.3358 / 8.791|17.3358 / 8.791|+0.0000|+0.0000
xBTW|81.7965 / 24.057|77.3653 / 25.962|76.3822 / 26.384|-4.4311|-5.4142
xCOLLECT|38.0084 / 19.068|40.6934 / 18.999|42.3278 / 17.956|+2.6849|+4.3194
xETH|-24.8378 / 28.870|-24.8502 / 28.881|-19.3562 / 23.557|-0.0124|+5.4816
xRIVER|34.1482 / 32.378|77.7826 / 25.179|70.3818 / 29.562|+43.6344|+36.2336
xSKY11|-1.4020 / 8.658|-1.4020 / 8.658|-1.4221 / 8.658|+0.0000|-0.0201
xSKY12|180.5025 / 18.425|178.3467 / 17.674|184.0201 / 16.411|-2.1557|+3.5176
xSOXL|45.3275 / 8.519|45.3275 / 8.519|45.3275 / 8.519|+0.0000|+0.0000
xSYN|68.3623 / 24.025|68.8196 / 22.709|62.5537 / 22.709|+0.4573|-5.8086
xUSELESS|-3.1907 / 25.298|-4.5618 / 26.358|-0.5214 / 23.081|-1.3711|+2.6693
xZRO|20.4770 / 8.598|20.4770 / 8.598|19.6439 / 8.598|+0.0000|-0.8331

## RIVER 12 月 18 日（UTC+8，分钟 K 起点）

三组 13:38 均以 1.057 买入 2.5 档，15:53 均在 1.047 滑窗加 0.25 档。14:30 低点 1.001 距前次确认 K 恰好 5 根。P5 于 15:45 防守抬线，17:30 转正式、1.065 加 0.5 档，20:18 全平净亏 18.0243，23:14 重新开仓期末浮盈 3.2437，合计 −14.7805 U。

P10、P15 未生成该候选，保持 0.980 锚点及 0.9751 止损，回撤低点 0.986 未打损。20:45 防守升级至 0.986，全平线 0.98107。21:00 转正式。21:15 在 1.049 新高加 0.5 档，23:14 在 1.079 滑窗加 0.25 档。截止 12-19 00:00 仍持有 3.5 档，轮次估值 +18.9905 U，较原交易路径改善 33.7710 U。最大分钟末浮亏 17.73 U。按各次成交后的均价和实际线估算触线毛亏损分别为 19.37、21.09、22.77、25.04 U，未计费用滑点。不能视为已经兑现或风险下降。

整段 RIVER P10、P15 分别改善 43.63 和 36.23 U，包含此前其他路径变化。剔除 RIVER 后分别 −4.83 和 +3.35 U。P15 在 ETH 原样本和 USELESS 回撤收窄，但 SYN 12-11 18:02 轮缺少 20:20 滑窗加仓，轮净额 17.41 降到 11.77。BTW 两版均失去 12-17 22:30 普通首仓，23:30 双 V 接替，损失增加。保留 J10 原 5 根基准，建议 P15 作为候选，等待用户决定。此轮不继续细调。

## 差异轮次明细

按段与首仓分钟对齐，列出信号、名义额、轮净额 U，未平按末价。缺失记为 —。

段|入场|P5|P10
---|---|---|---
xBTW|12-17 22:30|v_low_first_entry_higher_three_bar / 100.00 / -1.2787|—
xBTW|12-17 23:30|—|v_low_first_entry_double_v / 100.00 / -5.7098
xCOLLECT|12-05 02:30|v_low_first_entry_breakout / 100.00 / -3.1844|—
xCOLLECT|12-11 03:15|v_low_first_entry_double_v / 100.00 / -3.0973|v_low_first_entry_double_v / 100.00 / -3.5967
xETH|12-11 18:01|v_low_first_entry_breakout / 50.00 / -1.8483|—
xETH|12-11 18:15|—|v_low_first_entry_double_v / 100.00 / -1.8607
xRIVER|12-14 02:12|v_low_first_entry_breakout / 200.00 / -14.2232|—
xRIVER|12-14 22:49|v_low_first_entry_breakout / 50.00 / -6.8891|v_low_first_entry_breakout / 100.00 / -7.8535
xRIVER|12-15 13:30|v_low_stop_reentry / 100.00 / -2.7532|v_low_stop_reentry / 100.00 / -3.8563
xRIVER|12-17 02:15|v_low_first_entry_double_v / 100.00 / +31.9245|v_low_first_entry_double_v / 100.00 / +29.6322
xRIVER|12-18 13:38|v_low_first_entry_higher_three_bar / 250.00 / -18.0243|v_low_first_entry_higher_three_bar / 250.00 / +18.9905
xRIVER|12-18 23:14|v_low_first_entry_breakout / 100.00 / +3.2437|—
xSKY12|12-04 17:52|v_low_first_entry_breakout / 100.00 / -1.6965|v_low_first_entry_breakout / 100.00 / -2.1870
xSKY12|12-04 23:00|v_low_stop_reentry / 100.00 / -1.2526|—
xSKY12|12-05 13:01|v_low_first_entry_higher_three_bar / 62.50 / -4.0422|v_low_first_entry_higher_three_bar / 125.00 / -4.0504
xSKY12|12-13 17:30|v_low_first_entry_higher_three_bar / 125.00 / +24.0177|v_low_first_entry_higher_three_bar / 125.00 / +22.7310
xSKY12|12-14 17:47|v_low_first_entry_higher_three_bar / 125.00 / +3.4822|v_low_first_entry_higher_three_bar / 125.00 / +1.8592
xSYN|12-10 20:34|v_low_first_entry_breakout / 200.00 / +19.3597|v_low_first_entry_breakout / 200.00 / +19.8170
xUSELESS|12-13 22:34|v_low_first_entry_breakout / 200.00 / +0.4193|v_low_first_entry_breakout / 200.00 / -0.9279
xUSELESS|12-14 13:07|v_low_first_entry_breakout / 100.00 / -1.6452|v_low_first_entry_breakout / 100.00 / -1.6691

段|入场|P5|P15
---|---|---|---
BLESS|12-15 15:49|v_low_first_entry_breakout / 50.00 / -0.7650|v_low_first_entry_breakout / 50.00 / -1.3295
xBTW|12-13 22:06|v_low_first_entry_breakout / 100.00 / +0.9831|—
xBTW|12-17 22:30|v_low_first_entry_higher_three_bar / 100.00 / -1.2787|—
xBTW|12-17 23:30|—|v_low_first_entry_double_v / 100.00 / -5.7098
xCOLLECT|12-05 02:30|v_low_first_entry_breakout / 100.00 / -3.1844|—
xCOLLECT|12-11 03:15|v_low_first_entry_double_v / 100.00 / -3.0973|v_low_first_entry_double_v / 100.00 / -3.5967
xCOLLECT|12-13 10:26|v_low_first_entry_double_v / 100.00 / -2.9310|—
xCOLLECT|12-13 15:47|—|v_low_first_entry_breakout / 200.00 / -2.9308
xCOLLECT|12-13 20:45|v_low_first_entry_breakout / 100.00 / -1.3281|v_low_first_entry_breakout / 200.00 / -2.0440
xCOLLECT|12-14 10:30|v_low_first_entry_breakout / 100.00 / -1.3748|v_low_first_entry_breakout / 100.00 / -1.3948
xCOLLECT|12-14 17:15|v_low_first_entry_double_v / 100.00 / -2.4699|—
xCOLLECT|12-16 09:56|v_low_first_entry_breakout / 100.00 / -1.7320|v_low_first_entry_breakout / 100.00 / -1.8318
xETH|12-08 17:00|v_low_first_entry_double_v / 250.00 / -3.6477|v_low_first_entry_double_v / 250.00 / -3.8212
xETH|12-10 22:30|v_low_first_entry_double_v / 200.00 / -3.1802|—
xETH|12-11 07:15|v_low_stop_reentry / 100.00 / -0.5854|v_low_stop_reentry / 100.00 / -1.4633
xETH|12-11 12:15|v_low_first_entry_double_v / 100.00 / -1.5765|—
xETH|12-11 18:01|v_low_first_entry_breakout / 50.00 / -1.8483|—
xETH|12-11 18:15|—|v_low_first_entry_double_v / 100.00 / -1.8607
xETH|12-11 23:30|v_low_first_entry_double_v / 200.00 / +1.0845|v_low_first_entry_double_v / 200.00 / +3.1632
xETH|12-13 11:15|v_low_first_entry_double_v / 100.00 / +0.2900|—
xRIVER|12-13 13:45|v_low_stop_reentry / 100.00 / -3.6247|v_low_stop_reentry / 100.00 / -4.5472
xRIVER|12-13 22:45|—|v_low_stop_reentry / 100.00 / -7.4427
xRIVER|12-14 02:12|v_low_first_entry_breakout / 200.00 / -14.2232|—
xRIVER|12-15 13:30|v_low_stop_reentry / 100.00 / -2.7532|v_low_stop_reentry / 100.00 / -3.8563
xRIVER|12-17 02:15|v_low_first_entry_double_v / 100.00 / +31.9245|v_low_first_entry_double_v / 100.00 / +29.6322
xRIVER|12-18 13:38|v_low_first_entry_higher_three_bar / 250.00 / -18.0243|v_low_first_entry_higher_three_bar / 250.00 / +18.9905
xRIVER|12-18 23:14|v_low_first_entry_breakout / 100.00 / +3.2437|—
xSKY11|11-29 05:15|v_low_first_entry_double_v / 250.00 / -1.4020|v_low_first_entry_double_v / 250.00 / -1.4221
xSKY12|12-04 17:52|v_low_first_entry_breakout / 100.00 / -1.6965|v_low_first_entry_breakout / 100.00 / -2.1870
xSKY12|12-04 23:00|v_low_stop_reentry / 100.00 / -1.2526|—
xSKY12|12-05 13:01|v_low_first_entry_higher_three_bar / 62.50 / -4.0422|—
xSKY12|12-13 17:30|v_low_first_entry_higher_three_bar / 125.00 / +24.0177|v_low_first_entry_higher_three_bar / 125.00 / +22.7310
xSYN|12-10 20:34|v_low_first_entry_breakout / 200.00 / +19.3597|v_low_first_entry_breakout / 200.00 / +19.8170
xSYN|12-11 18:02|v_low_first_entry_breakout / 100.00 / +17.4100|v_low_first_entry_breakout / 100.00 / +11.7732
xSYN|12-13 09:15|v_low_first_entry_double_v / 100.00 / -0.5704|v_low_first_entry_double_v / 100.00 / -1.1995
xUSELESS|12-05 21:30|v_low_first_entry_double_v / 200.00 / +27.0719|v_low_first_entry_double_v / 200.00 / +22.9186
xUSELESS|12-07 23:22|v_low_first_entry_breakout / 200.00 / -3.6312|v_low_first_entry_breakout / 200.00 / -3.9173
xUSELESS|12-09 12:12|v_low_first_entry_breakout / 100.00 / +4.6175|v_low_first_entry_breakout / 200.00 / +13.1209
xUSELESS|12-13 22:34|v_low_first_entry_breakout / 200.00 / +0.4193|v_low_first_entry_breakout / 200.00 / -0.9516
xUSELESS|12-14 13:07|v_low_first_entry_breakout / 100.00 / -1.6452|v_low_first_entry_breakout / 100.00 / -1.6691
xZRO|11-01 17:01|v_low_first_entry_higher_three_bar / 100.00 / +3.7844|v_low_first_entry_higher_three_bar / 100.00 / +2.9513
