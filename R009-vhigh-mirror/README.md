# R009 VHigh 镜像消融

## [I002 · 固定 06、08 的八组对照](I002.md)

已完成 120 次回测。双关净额最高，退热 8% 单开组合回撤最低。尚未采用。

## I001 · 已完成单项对照

用户要求以已提交的镜像版为起点开展离线消融。研究分支 research/vhigh_tail 合并 master c21ed8919e8b633913a97c9face4b5b554686fcd 后为 8170c6661a53492d66e40b06146d5f7dfccb3043。VHigh-005 实验提交 8eed85302987690bf2a4fad48c7111a220d53134，策略 strategy/research/r009_vhigh，结构指标 indicators/research/r009/vshape 均取自上述 master。仅 CLI 注册，保留 R002。未改正式版，未部署。当前没有选定新参数。

[研究计划](plan.md) · [历史对照](original.md) · [原始运行索引](comparison.csv) · [三币逐轮事件](round-attribution.csv) · [实验结果](summary.csv) · [165 个运行 ID 和行情指纹](runs.csv)

以 full 为基准，每行只改变一个因素。no05 取消首仓预算，no67 关闭平台整体，no07 保留平台限制并关闭跌破资格及其排他逻辑，no09 两根退热即撤线，no10 关闭已兑现利润保护。first 和 cool 的数字为预算百分比。old 关闭上述全部机制，08 在 10 倍杠杆下口径等价。01～04 维持不变。

完整镜像净额 −133.75 U，组合回撤 21.27%。关闭平台跌破后净额 −114.19 U，组合回撤 20.94%，9 币改善、2 币恶化。连同平台限制一起关闭则降至 −141.78 U。原有 9 笔平台跌破加仓在两种关闭配置均归零。要把资格清除与实际成交的影响分开，还需独立对照。去掉退热保护改善 28.76 U，其中 SKYAI 改善 33.50 U，最差单币回撤提高到 84.98%。保留保护日志从 407 条降至零。关闭首仓预算改善 25.32 U，收益主要来自 BLESS 和 INIT，40% 与关闭在本批逐笔相同。关闭利润保护后组合回撤最低，保护价非零快照归零。单项影响不可相加。下一步优先检验保留平台限制、关闭跌破资格与其他开关的交互作用，另选未参与开发的数据验证。

## 复核

从 TDealBot/research/vhigh_tail 运行。旧 VHigh-003 与 VHigh-004 共 36 份六文件目录按原 ID 复制到 output/backtests，均校验原件。原始 1H 仅归档。15m 每币 100 U，10 倍，固定 1500 U 合并逐分钟权益变化，区间外冻结。费用双边各 0.06%，期末按末价估值，不模拟强平、滑点和资金费。165 次回测全部按原时间区间和预热执行。各币时间及收盘价指纹一致。样本已用于研究，不构成独立验证。

保留 [完整输入](inputs.json)。本地 .tmp/experiments/r009/data 是与原对照一致的行情副本，含 EIGEN 聚合预热。复跑前在干净的实验提交下配置 config/backtest.local.json 指向此目录，结束后恢复原设置。构建 go build -buildvcs=true -o bin/r009.exe ./cmd/backtest。脚本从该工作树调用，路径前缀为 ../../../ResearchNotes/R009-vhigh-mirror/。在新的实验目录运行 run.py full old no05 no67 no07 no09 no10 first30 first40 cool15 cool20，已有 .result 会跳过。verify.py 对比原 30 份 15m 成交、轮次与权益，仅统一策略名。analyze.py 按 .result 汇总，复跑请使用档案副本以保留已有索引。原始行情和报告仅在本机。