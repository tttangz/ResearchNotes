# R003 VLow 结构趋势优化

> 原长期分支已归档。W2 和浮盈门槛口径已变化。后续决定与理由见[决策沿革](../decision-history.md)。

当前使用 `TDealBot/research/vlow_tail/`，分支 `research/vlow_tail`。见 [I046 合并回归验证](I046-merge.md) 与 [I049 加仓结论](S04-validation.md#i049-结果)。[I047 首批冻结验证](S04-validation.md) 已完成三段 Bitget 合约与币安 COLLECT 永续。X10 历史版本保留，F 叠加对照见 [I085](I085-tail.md)。

## VLow 交易理念与研究共识

**Codex 恢复上下文时先读这里，再读 [当前基准与后续清单](S05-framework.md)、[历史冻结参数](#i045-后冻结决策) 和 [合并回归](I046-merge.md)。** 这份记录保存取舍理由。用户后续改变决定时，同时修订这里和相应实验记录。优先继续当前会话，不因历史长就要求用户从头介绍策略。

### 现在从哪里继续

- master 已在 `aafa6be` 将 R003 合入原名 `vlow_tail`。随后 `e38a70d` 将 W2 亏损额度改为单方向满仓保证金的 4%，H2 新增独立开关、余仓名义金额启动门槛和净兑现保留比例，默认开启、2%、50%。两套参数现均为 20 项。做多集成回放通过，2 倍杠杆下将预算改为 0.8% 可复现旧路径。I127 的 44 份为当时冻结版本的历史验收报告。
- G30 口径修正。master 做多策略 默认与大盘均使用单方向满仓保证金的 30%（`tail_float_margin_ratio=0.30`），仅计算余仓当前浮盈，0 关闭此入口。I128、I129 的固定 30 USDT 是当时的实现。对照 I129，两套各 22 段 100 U 的成交、轮次、权益文件全部一致。INIT 默认套装 100 U 和 300 U 的 26 个交易事件时间、方向及成交价相同。

- [I129 正式参数与回测等价验证](I129-cleanup.md) · 当时的两套参数均收敛到 17 项。
- [I128 相对原版的交易理念变化](I128-trading.md) · 迁移初期临时策略名为 `vlow_R003`。

- [原件保留及清理记录](I127-retention.md) 最终验收 44 份保留在本机并已归档至 Quantum，历史本机状态以本记录为准。
- [I127 最终历史行情验收](I127-acceptance.md) 19 段净额 424.06 → 795.44 U。
- [I126 VLow 公共阈值复用](I126-thresholds.md) 700 帧与 22 段回归验证。
- [I125 低点 K 归因](I125-low-bar.md) 221 笔成交，暂不增加过滤。
- [I124 W2 开关与普通加仓次数精简](I124-count.md) [当前完整参数](I124-L10.json)，W2 开启 4%，取消普通加仓限次。
- [I123 L10 关闭 W2 对照](I123-L10-W2.md) 旧 13 段少 17.83 U，新五段多 24.62 U，建议保留开启。
- [I122 采用 L10 与 RIVER 归因](I122-river.md) [当时参数](I122-L10.json)，W2 开启。
- [I121 低点间隔下沉与 L10](I121-L10.md) L15 等价，L10 旧样本增量集中在 RIVER。
- [I120 低点起算 15 根](I120-low-interval.md) 新五段较 P15 少 7.93 U，基准不变。
- [I119 INIT 12 月单独关闭 W2](S05-framework.md#i119-init-12-月单独关闭-w2回测前登记) P10 +2.45 U，P15 +0.47 U。
- [I118 关闭 W2](I118-w2.md) 两个间隔均多赚，主要集中于一轮 PHA，未改基准。
- [I117 首批独立验证](I117-validation.md) P15 两胜三平，P10 暂不变。
- [I116 采用双阈值，淘汰 R](I115-p10-controls.md#i116-基准确认) 使用 [P10 主基准](I116-P10.json) 与 [P15 候选](I116-P15.json) 等待独立行情。
- [I114 P10 与 P15](I114-p10-p15.md) 历史 [P10 参数](I114-P10.json) 仅用于复现。
- [I113 采用关闭组](I112-disable-core-raise.md#i113-基准确认) 后续使用修复 P15，关闭核心仓独立抬线。
- [I112 关闭核心仓独立抬线](I112-disable-core-raise.md) INIT +24.60 U，旧 13 段 −1.32 U。
- [I111 INIT 核心仓归因](I111-init-core.md) 单样本诊断，不调整基准。
- [I110 两低点间峰值](I110-between-peak.md) 修复 P15 继续保留。
- [I109 跨轮滑窗修复](I109-weak-window.md) P15 单独回归，最近强 V 查找不变，INIT 21:02 成交。
- [I108 确认间隔复核](I108-interval.md) 用户采用 G30 原降温，P10 与 P15 待决。
- [I107 持续保护](I107-retain.md) 相比 G30，L1 少 6.77 U，L2 少 11.96 U。建议暂不采用，保留 G30 候选。
- [I106 浮盈启动](I106-float.md) G30 与 G40 旧 13 段均增 5.78 U，仅两轮贡献。INIT 仅 G30 增 2.70 U。维持原版待讨论。
- [I105 回吐起点 C](I105-tail.md) 小鱼尾减仓 54 → 80，旧 13 段少 112.97 U，建议维持原版。K2 仅保留调参能力。
- [I104 大 ATR 小鱼尾](I104-tail.md) 采用 I103 UT，暂不采用启动封顶。
- [I103 INIT](I103-init.md) 优先验证 U2、T2，组合多 4.69 U。首轮 P15 与末轮长下影有反例。后续用户选定 UT。

- [I102 策略周期收盘失效](I102-close.md) 已采用 **J10 + P15 + 方案 3**，VLow-075 的 `entry_distance_current_only=1`。[当时参数](I102-close.md#baseline) 由 I116 双阈值取代。

- [I101 放宽 EMA 距离](I101-ema.md) 组合方案接到 BLESS，暂不调整主基准。

- [I100 普通首仓超距暂时拦截](I100-distance.md) BLESS 仍受 EMA 限制，13 段少 3.70 U，暂保留原基准。

- [I097 master 原版对照](I097-master.md) 已完成 14 次原版回测。13 段研发样本净额 239.28 → 468.11 U，10 段回撤改善。延长 RIVER 单列。保留 J10 + P15，待独立行情验证。

- [I096 RIVER 延长回放](I096-river.md) 用户选定 [J10 + P15](S05-framework.md#当前主研究版本-f) 为当时主基准。

- [后续独立课题：更高防守候选被旧低点确认淘汰](S05-framework.md#defense-candidate-invalidation)。低优先级，待研究，不改当前基准。

- [I095 正式确认后候选间隔](I095-interval.md) 5/10/15 根对照完成，随后采用 P15。

- 历史基准 J10。[RIVER 复核](S05-framework.md#i094-后基准决定与-river-复核) 后优先审阅新高候选间隔。

- [I094 J5](I094-reentry.md) 对照完成，后续采用 J10。

- [I093 J0](I093-reentry.md) 取消间隔后跨锚点连续试错，D2C2 仍是主研究基准。

- [I092 统一结构锚点](I092-anchor.md) 候选失效规则保留，重点讨论买回间隔。

- [I091 新研究基准](I091-reentry.md) F 4% 加 D2 资格和 1 档买回（D2C2），保留 0.8 档对照。I092 为对照。

- [I090 双价收回](I090-reentry.md) 用户已采纳 D2 资格。

- [I089 打损收回资格](I089-reentry.md) 五组完成，保留 F。

- [I088 打损收回机制审阅](I088-reentry.md) 仅复核已有 F 数据。

- [I087 强端小鱼尾对照](S05-framework.md#i087-强端小鱼尾对照) [已完成](I087-tail.md)，用户确认 T2 为独立验证候选，保留 F。

- [I086 小鱼尾热度归因](I086-heat.md) 仅分析既有差异，未改基准。

- [I085 F 叠加 X10](S05-framework.md#i085-f-叠加-x10) [已完成](I085-tail.md)，建议暂留 F。打损收回留作最后一项机制研究。

[大鱼尾与小鱼尾的分工](F-master.md#大鱼尾与小鱼尾的分工) 已记录。大鱼尾保留原逻辑，本阶段不做专项优化。

[结构止损与打损收回的设计取舍](F-master.md#结构止损与打损收回的设计取舍) 已记录。保留现有止损，不做阈值优化。

[迁往 master 前先读 DFH、W2、H2 职责与验收清单](F-master.md)。以 I084 的 F 4% 为准，历史实验按各自版本解读。

- [I084 双 V 完全豁免 W2](S05-framework.md#i084-双-v-完全豁免-w2) 已完成。[结果](I084-exempt.md) 暂不支持完全豁免。

- [I083 去掉 W2](S05-framework.md#i083-去掉-w2) 已完成。[结果](I083-off.md) 支持保留 W2。

- 用户确认[当前版本与独立验证安排](S05-framework.md#当前主研究版本-f)。**J10 + P10 + 双阈值 + U2 + T2 + G30 为主研究版本，W2 默认 4%，K2 对应 2%**。R 淘汰，P15 仅作对照。[I082 B](I082-budget.md) 封存。

- [I081 F 预算梯度](S05-framework.md#i081-f-预算梯度) 已完成。[逐段及归因](I081-budget.md)。F 4% 仍为基准，K2 优先独立验证。

- [I080 仅实际减仓](S05-framework.md#i080-仅实际减仓) 用户确认 **F 为后续研究基准**，R 少 7.90 U，保留为独立验证候选。见[参数和决策](S05-framework.md#当前主研究版本-f)。
- [I079 四滑窗独立识别](I079-window.md) 已完成，维持 ES 双触发。

- [I077 启动时机](S05-framework.md#i077-w2-启动时机) 和 I078 波动率预算已完成。[结果](I077-budget.md) 保留 ES 启动和 4%，K2 为风控候选。

- I076 阶段以 ES 为基准，原 DFH 为直接对照。 用户在 I076 后确认盈利减仓抬线与 W2 共用全平价。见[参数与选择理由](S05-framework.md#i076-主研究版本-es)。W2 已初测，U2 仍待独立验证。
- 先写明交易假设、作用范围、预期改善和可能伤害的场景，再做对照。结果同时记录反例、单笔贡献和去掉最大贡献后的表现。区分事先假设与事后发现。

### 版本沿革

- [I059 业务重构和后续研究清单](S05-framework.md) 已通过 13 段回归。I059 当时采用 **D5H W2** 作为研究基准，VLow-046 5cf7bd0，使用默认预设。[I060 首仓预算](I060-first.md) 已完成，当时版本 VLow-047 e4fd498，默认关闭。三种单独缩量方案均未取代基准。[I061 首仓归因](I061-entry.md) 已完成。用户人工选币，优先捕捉适配行情的趋势，同时限制选错时的损失。风险空间释放本身不构成补仓理由。[I062 定量](I062-sizing.md) 维持原规则。[I063 连亏](I063-loss.md) A 保留待独立验证，[I064 下降状态](I064-lock.md) 暂不扩大禁入，[I065 下降结构](I065-down.md) 以 A 为本轮基准，固定连亏和大跌锁，J/K 暂缓。[I066 分拆](I066-split.md) 保留 D 减半和 F 滑窗禁入，A 继续作对照，DH 禁加待验证。[I067 滑窗禁加](S05-framework.md#i067-结果) 仅两轮变化，暂不采用。[I068 颈线解除](I068-release.md) 已验证解锁时机，暂留 A。[I069 DFH](I069-dfh.md) 已确立为主研究版本，收益集中度仍需独立验证。[I070 指标重构](S05-framework.md#i070-结果) 通过 13 段 DFH 回归。[I071 业务命名](S05-framework.md#i071-结果) 保留研究代号 DFH，指标入口为 vshape.Downtrend。[I072 上方减半](I072-sizing.md) 复现 I062 八轮，维持 DFH。[I073 U2](S05-framework.md#i073-结果) 保留候选。研究 HEAD VLow-060 817393b，默认仍为 D5H W2。E 已在 [I058](I058-add.md) 测过一轮，与冻结 D5H、A3H 一并按历史版本复现，不向新版本传旧实验开关。X10 继续封存。以下旧冻结决定按各自阶段理解。
- 当前从 `TDealBot/research/vlow_tail/` 运行，分支 `research/vlow_tail`，策略名 `r003_vlow`，合并提交 `a6e080e` 对应 VLow-036。不要在旧的同名 R003 工作树开发。先核对实际 HEAD、分支、研究规范和最近记录。冻结配置示例中的 BTW 仅为示例行情。
- 人机共同确定目标和取舍。Codex 负责实现、回测、逐笔分析、证据和档案维护。可以主动质疑、删减和设计反证，避免每一步都请用户重述偏好。机制意图确实不清楚时，先查文档和成交路径，再带具体案例询问。正式采用由用户决定。

### 用户希望保住什么

1. **靠结构趋势赚钱。** V 结构给出入场和失效位置，少数长趋势可以覆盖多次小额试错。大幅震荡希望少亏或小赚。趋势尚未走坏时，初期打损可以接受。结构持续走低后反复开仓才是重点。用户更偏向接受错过部分底部，同时仍希望能参与有依据的反转。
2. **给核心仓穿越洗盘的空间。** 用户尤其不愿过早卖掉真正的大趋势。原设想至少两档首仓，部分减仓兑现利润，其余仓位承受回撤，趋势恢复后还有加仓机会。后来出现一档首仓，固定留 0.8 档使可减量过少，才研究动态分配。评估任何新保护时都要看退出后能否重新上车。
3. **加仓首先为了恢复趋势仓位。** 减后在更低价买回只是附带收益。新高 VLow 表示有幅度的回撤形成更高低点，动态滑窗突破可近似捕捉平台收复。两者可替代，也会因次数、仓位和前序减仓互相影响。横盘环境可能使加仓变差，但统一 EMA 斜率或 EXP5 门槛尚无充分证据。
4. **减仓有分工。** 四滑窗负责普通风险收敛和温和上涨后的逐步止盈，小鱼尾保护短期过热。二者互斥和等待会改变接管时点。I113 起关闭核心仓独立抬线，保留动态核心仓穿越洗盘，继续由结构止损和 H2 提供保护。原 20 ATR、20% 至 40% 限幅只用于历史对照。

### 容易混淆的策略细节

| 项目 | 冻结口径与理由 |
|---|---|
| 首仓 | [阴跌研究](S01-entry.md) 保留组合 31。三个高点连续下降且低点走低时限制普通动态滑窗，保留三 K 包络、长下影和原双 V。未启用额外回踩入场。 |
| 双 V | [看盘后决策](S02-double-v.md#i045-看盘后决策) 保留强左要求。SKYAI 两个弱左低点缺乏独立反转结构，跨距大。中间突破 LeftPeak 也无法证明两个低点属于同一组双 V。放弃弱左首仓扩展，其他弱 VLow 机制不受此结论影响。 |
| 加仓 | 保留新高 VLow 和动态滑窗，停用探底收回加仓、阶梯止盈。加仓限制生效时，逐次要求本地全平线至少达到加仓前持仓毛均价。 |
| A3H | 原小鱼尾生命周期。EMA20 > EMA25 时四滑窗减量减半，真实减仓后启动加仓限制。 |
| D5H | 过热消退后结束小鱼尾。多头排列时四滑窗暂缓卖出，有效跌破且满足可减量等条件时仍可先限制加仓。两版在非多头排列下均正常四减。 |
| C08 | 两版共用。首仓保护实际成交档位的 40%，开仓或加仓后按四次高于毛均价的 15m 收盘逐步补至当时仓位一半，上限 0.8 档。不盈利暂停，部分减仓不主动缩小核心仓。原独立抬线资格跟随实际核心仓加 0.2 档。 |
| H2 | 两版共用。部分减仓后，本轮已兑现净利达到余仓成本的 2% 才有资格。若按分钟收盘估算全平净额不高于已兑现净利的一半，全部退出，包括核心仓。2% 衡量利润与成本之比。加减仓后动态重算，资格可消失，成交不保证保住一半。 |
| X10 | 两版当前均为 40% → 20% 回吐。封存的 40% → 10% 曾在旧版提高收益，但 15% 未复现主要改善，且当时最小减仓逻辑不同。后续单独讨论。 |

### 验证时要主动寻找反例

- **先看机制有没有按预期运行。** I002 收益一度改善，实际是旧下降高点长期有效，整条滑窗首仓路径消失。先保留基准，逐路径查信号数、成交数、首次分歧和限制解除时机。有异常先复现，再修正重跑。
- **把卖出和重入一起看。** [BLESS](S03-round-guard.md) 一轮 H2 保住 0.88 USDT，随后新首仓亏 3.99，合并区间更差。[BTW](S03-position.md#i042-btw-延长观察) 原截止时看似卖飞，延长后原版止损买回又亏损。区分原结构失效前的恢复、失效后再起行情和末仓估值。
- **少数趋势贡献需要解释。** [九组对照](S03-matrix.md) 中 D5H 相对 A3H 仅 6 个区间改善、26 个恶化，总额仍领先。既要报告去最大轮、最大行情后的结果，也要判断集中收益是否符合趋势策略目的。区分从峰值回吐和跌破初始本金，报告权益回撤、本金回撤、最低累计净额。
- **新行情先固定再看结果。** 旧 11 段均属研发样本。记录新段选取理由、时间、重叠和预热，先跑两版。按目标问题、附带损失、整体价值评价。两版共享 H2，历史触发又高度重合，不能当作独立重复，也不能仅靠两版差异判断 H2 的因果效果。重点找急涨后深洗再涨、反复假突破和趋势结束后的连续试错。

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

## I048–I049 减仓后加仓

[完整 BLESS、ETH、BCH 和十段补充对照](S04-validation.md#i048-减仓后加仓成本门槛)。不普遍放宽。仅颈线恢复保留观察。冻结版本不变。研究代码和本轮档案本地提交，尚未推送。
