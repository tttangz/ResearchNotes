# R008 动态滑窗突破

**研究中 · 人机共同研究。** 用户尚未决定结案。I001 建议保留 10 根，作为阶段性意见。当前等待用户提出下一步研究思路，暂不开展新实验。沿用 R007 已正式落地的全部机制，不恢复 W2、Q1W。不修改 master，不推送远端，不上传服务器。

用户随后指定测试上限 11、12 根。[I002 结果](I002/README.md)已归档，15m 相对 10 根分别少 19.71、18.97 U。等待讨论。

用户指定的 [I003 缩窗对照](I003/README.md)已完成。上限 9、8 根在 15m 分别少 49.86、105.64 U，1H 均多 7.44 U。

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
