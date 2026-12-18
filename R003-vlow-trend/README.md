# R003 VLow 结构趋势优化

当前使用 `TDealBot/research/vlow_tail/`，分支 `research/vlow_tail`。见 [I046 合并回归验证](I046-merge.md)。D5H、A3H 等待新行情，X10 单独封存。

## 目标与授权
2026-12-17 人机共同决策。先研究方向 2 的 B 方案，允许错过底部，观察突破后首次更高低点。方向 1 暂缓。用户允许在研究版删减组合机制、调参，控制复杂度，双 V 保持原逻辑并复盘漏开。仅研究，不合入正式版。
优先减少 USELESS 阴跌试错、震荡接近保本，检查趋势机会损失。固定 Bitget、默认、100 USDT、10 倍、1m 回放、15m 主周期、预热 600，开费 0、平费 0.12%。本金回撤按规范默认，权益回撤上限待定。未指定硬预算。

## 基准与样本
I046 前使用独立工作树 research/r003_vlow，基于 master 6b3143694664791a18394df20e6422f5141fc040。修改前先保留三份 VLow-010 CLI 完整结果，参数以对应报告为准。北京时间 2026 年，右端不含。USELESS 12-04 12:00 至 12-15 00:00 为核心，ETH 12-08 09:00 至 12-16 01:00、SKYAI 12-13 14:00 至 12-15 15:00 为扩展。均取用户当前本地缓存，含历史开发区间，不作独立验证。本机 Bitget 库与同步摘要不同，未拉取覆盖或回传。
工作台原件 63a7ec02fe95b1dbc4bfbbf08fcaefb4 六文件另存 master/output/backtests，CLI 在研究树 output/backtests。
## 进度
[S01 首仓对照](S01-entry.md) 完成首轮对照，等待共同讨论。未达震荡保本目标，未正式采用。暂留 VLow-011 组合 31，参数源 f29bc3627c236e660caad3dccc65b228。复现请检出对应提交或另建工作树。详见[完整对照](runs.md)。下一步讨论 10 日结构破坏与 13 日双 V。

[Quantum 归档清单](S01-entry.md#quantum-归档) 中 12 份已回读校验，其余 31 份仅本机 TZPC。

## S02 / I005 进度
2026-12-17 [上涨回撤双 V 研究](S02-double-v.md) 已完成首轮，等待共同讨论。用户接受问题 A 和双 V 接替试错，允许研究弱左 V。弱左强右恢复了 13 日入场但净亏，双弱仅观察到已持仓情形。保留 S01 组合 31，S02 研究版本未采用。[本地证据](S02-runs.md)。

## S02 / I006 进度
2026-12-18 [LeftPeak 首仓对照](S02-double-v.md#i006-使用左-v-冻结的-leftpeak) 完成，统一搜索与强左优先无成交差异。改善依赖未平轮次，仍保留 31。未改持仓加仓规则。

## S03 / I007 进度
2026-12-18 [仓位管理基准](S03-position.md) 已保存 SKYAI 完整 12 天、BTW 4 天的工作台与研究对照。后续以此比较减仓及加仓效果。尚未修改仓位机制。

## S03 / I010 阶段结论
2026-12-18 [机制拆分与交叉检查](S03-position.md#阶段判断) 完成，[88 次对照](S03-runs.md) 全部为研发样本。保留原 0.8 档及三种减仓，暂留 G（VLow-018，SKYAI 参数源 e25083129619213b70acb75377bcd328）做独立验证，未取代 31，震荡保本未达成。本机提交，未推送或上传。等待共同讨论。

## S03 / I012 阶段结论

2026-12-18 [四滑窗与阶梯交叉](S03-position.md#i011-与-i012-结果) 完成，[80 次回测](S03-reductions.md)。保留原四滑窗，G 与 GS 待比较。大仓门槛可能在加仓后一分钟减仓。31 仍为研究基准，仅本机，未上传或推送。

## S03 / I014 阶段结论

2026-12-18 [恢复与扩仓](S03-position.md#i013-与-i014-结果) 完成，[64 次对照](S03-recovery.md)。保留首减后只恢复原峰的 S1、G1 做独立验证，目标阴跌段未再改善。研究版 VLow-020，31 仍为基准。本机保存。

## S03 / I015 阶段结论

阴跌专题暂收尾，后续停阶梯。以 S1 为主要对照、Q4 为原加仓对照。[加仓环境](S03-environment.md) 40 次回测，暂不采用统一 EMA 或 EXP5 门槛，下一步观察平台收复。仅本机，未正式采用。

## S03 / I017 阶段结论

[路径拆分与滑窗等待](S03-paths.md) 完成 88 次回测。停阶梯 S1 继续作对照，保留新 V 和滑窗，暂不调整等待，探底收回待独立验证。交易环境观察尚不足以确定门槛。仅本机。

## S03 / I019 阶段结论

[扩展研发样本](S03-expansion.md) 新增 SOXL、ZRO、SYN、11 月 SKYAI，延长 BTW 至 12-14 03。另复用 12 月 SKYAI、USELESS，均为研发样本。保留探底收回，GS 与 S1 并行，研究小首仓过早碰到旧峰上限。仅本机，未正式采用。

## S03 / I021 阶段结论

[72 次加仓量试验](S03-growth.md)。研究暂关探底收回和阶梯止盈，保留 G。H 作为对照，2 作为风险候选，L 作低暴露参照。未证实普通打损持续累积。待做等量缩仓对照，仅本机。

## S03 / I022 阶段结论

[固定比例对照](S03-scale.md) 表明止损距离限量尚无一致优势。保持停探底收回、停阶梯且保留均价保护的 H 为研究基线，固定比例为简化候选。仅本机，未正式采用。

## S03 / I024 阶段结论

[小鱼尾与四滑窗分工](S03-tail.md) 完成 72 次对照。继续沿用 H。保留互斥和等待，短期涨幅门槛仅作观察，下一步优先查温和乖离的减量与抬线。本机保存，未正式采用。

## S03 / I027 阶段结论

[I025 减仓量](S03-tail-size.md) 与 [I026、I027 回吐](S03-tail-line.md) 按顺序独立回测 112 次，减量暂保留，强端回吐 10% 仅作候选，15% 未复现主要收益，待补宽震荡研发样本。研究 VLow-027，仅本机，未正式采用。

## S03 / I028 最小减仓量
[VLow-028](S03-position.md) 研究预设改为补足 0.2 档，旧规则显式设 0。仅调整小鱼尾计划量不足时的处理与日志。沿用 I025 对照，暂停回吐研究。

## S03 / I029 生命周期
[四项单因素对照](S03-tail-life.md) 和 [案例结论](S03-position.md)。保留 A，冷却保线重置减量 C 待验证。VLow-029 仅在研究工作树，未正式采用。

## S03 / I030 准备完成
[四滑窗关闭对照](S03-four-prep.md)。恢复 D 为重点候选。A0/D0 沿用 I029，A1/D1 已跑完，等待用户继续。

## S03 / I031 四滑窗成对试验
[四组归因与多头排列对照](S03-four-trend.md)，[逐轮解释](S03-position.md)。保留 A0 和 D 对照，A3 减半、D2 暂缓待验证。VLow-030 仅研究，未正式采用。

## S03 / I032 跌破直接限制加仓
[结果及逐轮对照](S03-four-guard.md)，[反例与结论](S03-position.md)。D5 相比 D2 只改善假设来源轮次，保留原默认，待新样本验证。VLow-031 仅研究。

## S03 / I034 缩小对照范围
[A3、D8、D9、D5 四组回放](S03-four-paired.md) 与 [案例结论](S03-position.md)。A3 替代 A0 为研究基准，D5 为趋势候选，D9 留作辅助对照。沿用 VLow-031，未修改正式策略。

## S03 / I035 RIVER

[三版本首次冻结验证](S03-river.md)。保留三组，关注连续转亏。

## S03 / I036 BLESS

[两段宽震荡与阴跌验证](S03-bless.md)。三组均亏，已记录减后不足一档的两例盈利回吐。

## S03 / I037 核心仓抬线诊断

[BLESS 两轮逐根复核](S03-position.md)。两轮均未越过启动距离，未调参。

## S03 / I038 核心仓动态分配

[固定、峰值比例、结构与时间分配](S03-core-allocation.md)。维持 A3 固定基准，保留原兜底距离。

## S03 / I039 盈利收盘分配

[T1、T2、T3 与固定核心仓](S03-core-profit.md)。T3 略优于 T1，尚未证明优于固定基准。

## S03 / I040 核心仓上限

[VLow-034 分段与分轮结果](S03-core-cap.md) · [分析](S03-position.md#i040-结果)。十二档上限中 1.0 合计最高，依赖 BTW 单轮。优先验证盈利收盘分配封顶 0.8，观察 0.9，保留固定基准。BLESS 两轮仍转亏。

## S03 / I041 整轮利润保护

保留 C08 动态核心仓基准和 I040 全部证据。[VLow-035 回测](S03-round-guard.md) · [分析](S03-position.md#i041-结果)。H2 触发八次，增量集中于 RIVER 与 BLESS，待独立验证。

## S03 / I043 九组对照

[矩阵与逐区间证据](S03-matrix.md) · [分析](S03-position.md#i043-结果)。沿用延长 BTW。A3H 和 D5H 并列候选，D9H 辅助对照，保留 A3C。三组保护触发高度重叠，未独立验证。

## S03 / I044 原小鱼尾与多头暂缓

[A5H 实验](S03-A5H.md) · [分析](S03-position.md#i044-结果)。保留为生命周期对照，主候选不变。

## S02 复查 / I045

[弱左首仓再测](S02-recheck.md) · [结论](S02-double-v.md#i045-结果)。A3H、D5H 保留原强左。弱左强右与强左优先的 LeftPeak 成交一致，未验证双弱。

[看盘后决策](S02-double-v.md#i045-看盘后决策) 结束弱左双 V 首仓研究，A3H、D5H 延续强左规则。

## I045 后候选范围

用户收敛到 D5H、A3H 两个核心版本。后续新行情优先按 I043 两组原参数验证。A5H、D9H 只留归因，A3C 留作 H2 复核。尚未独立复核的小鱼尾强端回吐 10%（I026–027）与降温保线重置比例 C（I029）留档，均未进入两组。I022 已完成近似等量缩仓对照。

## I045 后冻结决策

用户确认只冻结 D5H、A3H 两个主候选。以下为冻结时原始配置。I046 后在 research/vlow_tail 的 a6e080e 上使用时只把 research_version 改为 VLow-036，策略名仍为 r003_vlow。原研究分支 research/r003_vlow，VLow-035，提交 `700b9749b3d7e0f740efc6f3defad49b3c2c4aeb`。两个版本均保留原强左双 V、C08、H2 和小鱼尾 40% → 20%。D5H 为趋势候选，A3H 为均衡候选。A5H、D9H 不参加首轮独立验证。冻结已完成，独立验证待新行情，尚未判定达标，未正式采用。

[I043 运行索引](S03-matrix.md) 中两组共 22 份运行的完整参数、提交号及 [132 个文件摘要](S03-matrix-sha256.md) 已复核。包含延长后的 BTW。11 段仅作研发证据。配置用 BTW 举例，验证只复制后替换 market.symbol、start、end。指纹取 params 按键排序、紧凑 JSON、UTF-8 的 SHA256。

下一步先记录新行情的选取理由、区间及与研发样本的重叠情况，再按同一区间运行两个版本。分别观察已平收益和末仓、最大权益与本金回撤、最低净额、趋势机会、盈利转亏及 H2 退出后的走势和重入。两组都有 H2，单靠组间差异无法归因 H2。保留首轮结果，再讨论强端回吐。

### D5H

参数指纹 `e1425dd517dd47dc48bf0c4a10b40f1f9b82d8db4d08af70963f49f31741b171`。

```json
{
  "strategy_name": "r003_vlow",
  "research_version": "VLow-035",
  "market": {
    "exchange": "bitget",
    "symbol": "BTWUSDT",
    "start": "2026-12-09T03:00",
    "end": "2026-12-19T03:00",
    "raw_interval": "1m",
    "use_cache": true
  },
  "trading": {
    "usdt_num": 100,
    "leverage": 10,
    "signal_interval": "15m"
  },
  "params": {
    "entry_max_ema_deviation_ratio": 0.05,
    "entry_max_ema_distance_atr": 2.5,
    "entry_min_ema_deviation_ratio": 0.025,
    "full_close_raise_distance_atr": 20,
    "full_close_raise_distance_max_ratio": 0.4,
    "full_close_raise_distance_min_ratio": 0.2,
    "large_tail_acceleration_base_ratio": 0.05,
    "large_tail_extreme_one_bar_ratio": 0.2,
    "large_tail_extreme_three_bar_ratio": 0.35,
    "large_tail_extreme_two_bar_ratio": 0.25,
    "small_tail_lower_atr": 2,
    "small_tail_lower_ratio": 0.03,
    "small_tail_upper_atr": 4,
    "small_tail_upper_ratio": 0.08,
    "v_low_distance_atr": 6,
    "v_low_distance_max_ratio": 0.12,
    "v_low_distance_min_ratio": 0.06,
    "decline_scope": 1,
    "decline_highs": 3,
    "retest_mode": 0,
    "weak_pair": 0,
    "reduce_mask": 4,
    "reserve_steps": 0.8,
    "add_policy": 3,
    "raise_below_steps": 1,
    "four_pct": 50,
    "four_frequency": 0,
    "stair_above_steps": 0,
    "restore_rule": 0,
    "add_environment": 0,
    "skip_add_paths": 4,
    "window_wait_mode": 0,
    "growth_mode": 0,
    "tail_heat": 0,
    "tail_no_block": 0,
    "tail_min_sell": 50,
    "tail_loose": 40,
    "tail_tight": 20,
    "tail_min_step_mode": 1,
    "tail_life": 3,
    "four_trend": 1,
    "four_add_guard": 1,
    "core_allocation": 6,
    "core_cap": 0.8,
    "round_guard": 2,
    "round_threshold": 0.02
  }
}
```

### A3H

参数指纹 `fca52cddccf3a00174f8d43920a15021980f4fa382989abc58856a925fdccb98`。

```json
{
  "strategy_name": "r003_vlow",
  "research_version": "VLow-035",
  "market": {
    "exchange": "bitget",
    "symbol": "BTWUSDT",
    "start": "2026-12-09T03:00",
    "end": "2026-12-19T03:00",
    "raw_interval": "1m",
    "use_cache": true
  },
  "trading": {
    "usdt_num": 100,
    "leverage": 10,
    "signal_interval": "15m"
  },
  "params": {
    "entry_max_ema_deviation_ratio": 0.05,
    "entry_max_ema_distance_atr": 2.5,
    "entry_min_ema_deviation_ratio": 0.025,
    "full_close_raise_distance_atr": 20,
    "full_close_raise_distance_max_ratio": 0.4,
    "full_close_raise_distance_min_ratio": 0.2,
    "large_tail_acceleration_base_ratio": 0.05,
    "large_tail_extreme_one_bar_ratio": 0.2,
    "large_tail_extreme_three_bar_ratio": 0.35,
    "large_tail_extreme_two_bar_ratio": 0.25,
    "small_tail_lower_atr": 2,
    "small_tail_lower_ratio": 0.03,
    "small_tail_upper_atr": 4,
    "small_tail_upper_ratio": 0.08,
    "v_low_distance_atr": 6,
    "v_low_distance_max_ratio": 0.12,
    "v_low_distance_min_ratio": 0.06,
    "decline_scope": 1,
    "decline_highs": 3,
    "retest_mode": 0,
    "weak_pair": 0,
    "reduce_mask": 4,
    "reserve_steps": 0.8,
    "add_policy": 3,
    "raise_below_steps": 1,
    "four_pct": 50,
    "four_frequency": 0,
    "stair_above_steps": 0,
    "restore_rule": 0,
    "add_environment": 0,
    "skip_add_paths": 4,
    "window_wait_mode": 0,
    "growth_mode": 0,
    "tail_heat": 0,
    "tail_no_block": 0,
    "tail_min_sell": 50,
    "tail_loose": 40,
    "tail_tight": 20,
    "tail_min_step_mode": 1,
    "tail_life": 0,
    "four_trend": 2,
    "four_add_guard": 0,
    "core_allocation": 6,
    "core_cap": 0.8,
    "round_guard": 2,
    "round_threshold": 0.02
  }
}
```

### 封存 X10

[I026、I027 历史记录](S03-tail-line.md) 中的 X10 使用 VLow-027，提交 `f6a7f1b93631293aad7e049130d18bfb33609944`，八份报告参数一致，指纹 `daf8ca8ce5ab697a1ab21e5826093471b8d78d1bad1ec64781b0c7c7533ec4ed`。旧实验从 40% → 20% 调到 40% → 10%，八段合计增加约 20.62 USDT，但强端 15% 只增加约 1.76。旧版 tail_min_step_mode 为 0，当前为 1，不能将旧收益套用给新组合。

后续重点讨论在两个冻结版本的副本中仅将 tail_tight 从 20 改成 10，分别观察急涨锁利和洗盘后续涨的代价。当前未启用，也未追加调参。

## I046 合并至 VLow 长期研究分支

用户授权合并并保留原 R003 分支。工作树 `TDealBot/research/vlow_tail/`，分支 `research/vlow_tail`，VLow-036 a6e080e。CLI 并列注册 vlow_structure、r003_vlow。保留原分支 700b974 和工作树。复制 output/backtests 下 1519 组共 9114 文件、.tmp 下 1570 文件，并逐个比对 SHA256。两地配置指向同一 master 行情库。原始文件只在本地复制，未上传。

[22 组新旧运行索引及摘要](I046-merge.md)。新构建通过 go vet ./...、go test ./... 和两个研究包竞态检测。794 条成交、216 轮和 199920 条分钟权益逐字节一致。7778 条日志、13328 条快照排除运行标识与写入时间后一致。缓存摘要与 I045 一致。合并及回归完成，冻结参数未变。下一步等待新行情，未正式采用。合并提交 a6e080e 与回归档案 8772524 已推送并核对远端。按用户后续授权清理了本地和远端 research/r003_vlow 分支，两个旧分支末端 700b974、c4c2d25 均可从 research/vlow_tail 追溯。旧工作树保留在 700b974（detached HEAD），仅供本机历史复查。新研究继续使用 research/vlow_tail。
