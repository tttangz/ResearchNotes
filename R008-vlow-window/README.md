# R008 动态滑窗突破

**已结案 · 用户确认维持原基准。** 正式版本为 master `858043d5f544c1dd5ffd74e905e73dd257aa50e2`，首仓与加仓共用 5～10 根动态滑窗，沿用 R007 已落地机制，W2、Q1W 继续停用。研究分支 `research/vlow_tail` 的最后一次实验 `5e0f335` 为 8 根，仅供复现。

## 结案依据

I001 后按用户要求恢复共同研究，完成 [I002 扩窗](I002/README.md) 和 [I003 缩窗](I003/README.md)。六个版本共 114 次回测，复用同一批 19 段历史行情。下表按 16 段 15m 行情分别计算最大权益回撤率，再取等权平均和最高值。1H 单列。

|上限|15m 净额 U|平均回撤|最差单段回撤|1H 净额 U|
|---|---:|---:|---:|---:|
|8|774.16|27.47%|80.26%|37.06|
|9|829.94|27.84%|80.26%|37.06|
|10|879.79|27.58%|74.59%|29.62|
|11|860.09|28.24%|78.72%|28.40|
|12|860.82|28.43%|80.23%|28.40|
|15|833.54|29.90%|94.37%|28.55|

10 根在 15m 净额最高，最差单段回撤最小。8 根平均回撤低 0.12 个百分点，净额少 105.64 U（按原值求差）。1H 的 8、9 根均多 7.44 U，改善集中在 USELESS_1H，三段中 ETH_2_1H 样本不足。用户审阅后确认结案，两个周期均沿用原版。

## Quantum 归档

结案后经用户授权，上传 [31 份报告](quantum.csv) 并执行 verify，186 个文件均与本地原件一致。清单记录运行 ID 和每份报告的六文件组合 SHA256。其余 83 份完整报告保留在研究工作树 output/backtests 下。

- I001 保留 A 的全部 19 段正式基准，以及 B 的 STRK、BLESS、INIT、USELESS、SKYAI，供复查目标成交、极端回撤和交易替代。
- I002 保留 W11 的 BLESS 和 W12 的 BLESS、INIT，供复查两组共有损失及 12 根收益差额集中现象。
- I003 保留 W9、W8 各自的 SKYAI 和 USELESS_1H，覆盖缩窗最大单段损失和小时周期改善。

## I001 原始记录

以下保留此前 AI 的实验范围、结案标记和判断，当前状态以上方说明为准。

2026-12-26 AI 自主研究。正式 master 858043d5f544c1dd5ffd74e905e73dd257aa50e2 已包含于 research/vlow_tail ea48801d2e034a407c20ca17b989ae076739d1b4。使用隔离本地副本，不推送、上传或迁移。
假设：10 根漏掉有意义的突破。B 只把首仓与加仓共用上限延至 15，11–15 严格 (55%,100%)，最短优先，保留正式平台、退热保护及其他全部逻辑。先查 STRK 13c1132e71c971f7910738fa61c102ab，再复用 R007 I020 两份 samples20 全部 19 段、100U 10x、1m、600 根预热，按周期分列。已用历史样本，无独立验证。比较含费用净额、实现、浮盈、权益回撤、资格转化及替代路径。若改善仅靠单段、旧结构反复亏损或风险代价明显，则不建议迁移。仅此一轮，不寻参。

**已结案，建议保留 10 根。** [I001 明细与结论](I001.md) · [逐段原值](results.csv) · [通用对照](compare.csv) · [资格](signals.csv) · [路径](paths.csv)

A 采用 master 的正式 vlow_tail，分支内正式包与 master 一致。B 为 28847971b4801ffe8dd1355dd86a39426bd1ee7d，仅新增 strategy/research/r008_vlow，注册于 cmd/backtest/registry.go。副本与正式包差异限 dynamic_window.go 共用上限及比例、normal_first_entry.go 首仓历史输入、r008_test.go 和 README。未改指标，未恢复 W2、Q1W。go vet ./...、go test ./... 和窗口边界单测通过。GitHub master 与本地一致。原 D 盘目录只读，研究提交和档案只在当前工作区的同名仓库内。

## 复核与复跑

[A](A-runs.csv)、[B](B-runs.csv) 均在 TDealBot/research/vlow_tail/output/backtests/运行ID 下有六文件，[228 个文件哈希](evidence.csv)。19 段行情指纹均与 R007 I020 P4-N50-A8plus 相同，A 净额逐段一致。预热及行情无缺口。A 13 段、B 14 段 warning，另各一段样本不足。期末未平仓按末价计，不模拟强平。结论限历史复测。

从干净研究树运行，Go 1.27.4，Python UTF-8。复跑使用空输出目录或新路径，保留原档。配置 config/backtest.local.json 的 market_data_dir 为行情副本绝对路径。以下 $a 指向本课题目录。分别在对应提交构建，先 A 后 B，按需在独立复跑目录执行，避免覆盖本档案。

- go build -o bin/batch.exe ./tools/research/batch 和 go build -o bin/analyze.exe ./tools/research/analyze
- 设 $v 为 A 或 B，go build -buildvcs=true -o "bin/$v.exe" ./cmd/backtest，python $a/setup.py $v 后执行 & "$a/run.ps1" $v。EIGEN 单独沿用 I020 起点校验 overlay，保留 19:45，未改结束时间或引擎。STRK 使用 case 计划，原工作台六文件副本位于 .tmp/original。
- python $a/verify.py A B，python $a/case.py。运行 $ids=(Import-Csv $a/B-runs.csv).run_id 后 bin/analyze.exe attribution -root output/backtests -format csv -table lots -out .tmp/all.csv @ids
- python $a/analyze.py，python $a/stats.py，bin/analyze.exe compare -root output/backtests -pairs "$a/pairs.csv" -format csv -table summary -out "$a/compare.csv"。python $a/report.py 汇总实测表和证据摘要，文字分析为本轮固定结论。如有新结果需重新审阅文字。
