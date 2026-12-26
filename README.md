# 研究进度

新课题先读[交易理念](trading-philosophy.md)，再从[关键决策沿革](decision-history.md)定位相关取舍、反例和重试条件。旧课题中的“当前基准”只代表记录当时的状态。结案或改变决定时，同步补记理由、反例、采用范围和重试条件。

[旧研究代码归档、提交索引与恢复](legacy-archive.md)。

## R012 起的研究流程

- 从核对过的最新 master 创建独立分支和临时工作树 `TDealBot/research/<课题代号>/`。在本仓库同名目录记录开题基准的完整提交、策略、指标和参数。
- 默认在课题工作树中直接修改已有策略和指标，沿用原有 CLI 注册。只有同一二进制需要并存多种实现时才按需复制相关包。新增独立研究策略按 TDealBot 的 `docs/backtest_cli_design.md` 接入。
- 从基准和候选提交分别构建，记录完整提交、`research_version`、实际参数和 `run_id`。跨提交复跑时，在干净工作树用支持该选项的历史程序执行 `-config <实验配置> -expected-commit <完整构建提交>`，核对报告的 `git_commit`。默认模式仍要求 HEAD 与构建一致。共享指标有改动时，记录全部受影响策略的回归结果。
- 合入前核对差异，只引入选定改动。结案记录决策、复验结果、归档标签及精选数据位置。按 TDealBot 的 `docs/strategy_research_records.md` 验证归档后，再按授权清理分支和工作树。

## 课题索引

| 课题 | 阶段 | 进度 |
| --- | --- | --- |
| [R001 VLow 结构整理](R001-vlow-tail/README.md) | S01 风险结构提取 | VLow-009 已在 master 68ca402 正式采用，三组回归通过 |
| [R002 VHigh 镜像重构](R002-vhigh-tail/README.md) | S01 持仓结构与收盘处理 | VHigh-002 已在 master f48985d 正式采用，三组回归通过 |
| [R003 VLow 结构趋势优化](R003-vlow-trend/README.md) | [I127 最终历史验收](R003-vlow-trend/I127-acceptance.md) | J10 + L10 + 双阈值 + U2 + T2 + G30，跨轮修复，关闭核心仓独立抬线。当时 W2 开启 4%，后续停用。取消普通加仓限次 |
| [R004 VLow W2](R004-vlow-w2/README.md) | [I025 正式版复验完成](R004-vlow-w2/I025.md) | Q1W 曾迁入 master，后续停用。首仓预算、加仓预算和小鱼尾浮盈启动统一按一档名义金额计算。[交接文档](R004-vlow-w2/handoff.md) · [后续课题](R004-vlow-w2/follow-up.md) |
| [R005 双 V 配对与震荡环境](R005-vlow-double-v/README.md) | [已结案 · SKYAI 与震荡环境指标](R005-vlow-double-v/handoff.md) | 维持正式版，仅保留方案 4 作为历史候选。震荡环境指标暂缓，留作震荡型策略研究线索 |
| [R006 动态核心仓](R006-vlow-core/README.md) | 已结案 · I001–I003 | 保留 C40。当时保留 W2 与 Q1W，后续停用 |
| [R007 VLow W2 环境管理](R007-vlow-w2-crossing/README.md) | 已结案 · I001–I020 | 最终选定 P4-N50 + 新 A8+（I019），结案时未迁移，后续落地见 R008 |
| [R008 动态滑窗](R008-vlow-window/README.md) | 已结案 · I001–I003 | 用户确认维持正式基准，首仓与加仓的动态滑窗上限均为 10 根 |
| [R009 VHigh 镜像消融](R009-vhigh-mirror/README.md) | 已结案 · I007 | master 187a8cd 已采用 C 独占、不限退热 R2 半档，15 币复验一致，利润安全垫已放弃，仓位研究见 R010 |
| [R010 小鱼尾回吐](R010-vhigh-giveback/README.md) | 已结案 | master 40029f4 正式采用固定 3/5/25%，15 币复验一致 |
| [R011 VLow 重仓回吐](R011-vlow-giveback/README.md) | 已结案 | 维持原版，master 40029f4 的 15 币复验一致 |
