# R011 VLow 小鱼尾重仓回吐

I001 检验 R010 Heavy 是否同样适用于做多。仅在 research/vlow_tail 研究工作树，合并 master a459eab 至 cb0124d。以正式 vlow_tail 和默认套装为对照，独立策略 r011_vlow 仅修改建线和移动时的回吐。共享未修改的正式指标。实时总仓位超过 3 档后线性收紧，达到 5 档乘 0.75，极热临时线和减仓比例均不变。沿用 R010 的 15 币、100 U/币、10 倍、15m、分钟权益。比较组合净额及最大权益回撤。

## I001 对照结果

VLow-094 be2a3ce。正式版净收益 +851.32 U，最大权益回撤 5.0865%。Heavy +792.41 U，5.0270%。按未取整值少赚 58.90 U，回撤下降 0.0595 个百分点。6 币改善，7 币持平，EIGEN 和 RIVER 分别减少 38.48 和 26.77 U。样本与 R010 相同，不能证实跨方向普适性，维持正式版。未改 master 或 VHigh。go vet ./... 和 go test ./... 通过。

[汇总](summary.csv) · [分币与运行索引](runs.csv)。在 VLow 研究工作树构建 go build -o bin/vlow094.exe ./cmd/backtest。使用独立 .tmp/experiments/r011/data 行情副本及 inputs.json，依次运行 run.py、compare.py。30 次运行均核对 R010 分钟行情指纹与 VLow 正式默认参数。组合初始权益 1500 U。
