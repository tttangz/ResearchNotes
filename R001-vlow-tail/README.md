# R001 VLow 结构整理

## 当前进度

[S01 持仓风险结构](S01-position-structure.md) 已完成。用户确认正式采用 VLow-009，master 提交 `68ca402c86253735bce8ece4e716448e200a579d`。USELESS、SKYAI、ETH 三组回归通过。研究工作树同步至 `6f3360ea688d8dc8d835bdf7251e59c03535a3cd`，保留实验历史。

## 目标与授权

I001 提取正式低点、冻结 ATR 和低点身份。I002 将该结构与实际止损平级保存。I003 统一加仓与风险结构的升级判断。I004 统一全平线生效入口。I005 拆分收盘主流程。I006 整理普通加仓资格的发放、失效和成交清理。I007 在策略层按根处理补 K，不改运行器。I008 在合入框架恢复机制后删除策略内部的重复调度。保留风险结构升级顺序、加仓周期、止损与打损买回行为。研究阶段不做收益优化、调参或实盘操作。验收后用户另行授权推送并合入正式策略。交易和权益逐项相同是验收条件，回撤不另设优化目标。缓存区间只作回归样本，已用于开发，不能作为独立收益验证。

正式版及阶段基准均为 ee619f46ebc796b26ea7bfbabffb3eceb5c544f2。研究分支 research/vlow_tail。

## 版本与证据

- 研究副本初始化提交 `965edffd58f458a4bc925eeaae0f560d96e76537`。与内置目录逐文件一致，仅注册到回测 CLI。
- 上一研究版 VLow-002 为 `b105136a5dcc3462ae33196f0a48b9a73e25f4c6`。从初始化提交到此提交可单独查看提取差异。
- VLow-003 为 `19f72ec06bf828042950c158d02ea4fd2726edd1`，详见 [I002](S01-position-structure.md#r001-i002)。
- VLow-004 为 `5a7e124e5b637c0a6db1565df11f446f0aca9ae0`，详见 [I003](S01-position-structure.md#r001-i003)。
- VLow-005 为 `68828c328e537abc6f49cfdc0ae808c17694e3a9`，详见 [I004](S01-position-structure.md#r001-i004)。
- VLow-006 为 `134f6030ef74803f28640281cc4b1d5d7cb4a64a`，详见 [I005](S01-position-structure.md#r001-i005)。
- VLow-007 为 `5adc863492f070862c1667c40480a8f71eda956b`，详见 [I006](S01-position-structure.md#r001-i006)。
- VLow-008 为 `cbd3b07a43aaa0ec4e59ded60c886c89cd469089`，详见 [I007](S01-position-structure.md#r001-i007)。
- 当前研究版 VLow-009 为 `56d5e75b343f832d19da2ca689fcdc80054c688e`，详见 [I008](S01-position-structure.md#r001-i008)。
- [对照结果、参数来源与运行 ID](S01-position-structure.md#对照结果)。[正式采用记录](S01-position-structure.md#正式采用)。
