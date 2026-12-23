# R004 交接

**正式结果：Q1W 已迁入 master 的 vlow_tail（79997b2）。** [迁移范围与 22 段验收](I024.md) · [后续独立课题：结构独立性、双 V 识别与动态核心仓](follow-up.md)。[正式版一档名义金额调整及复验](I025.md)（2b9062e）。未部署。

## 2026-12-23 研究分支同步

研究树从 e5de77f 经 401ecef 隔离指标，再以 527576a 合入 master 0f66883。公共实现与 master 一致，研究策略只在回测 CLI 登记。R003 的 vshape 来自 001b5ff，保留可调间隔。R004 的 vshape 来自 0f66883，与会话开始时 0e1fe53 相同。研究版预算仍按满仓保证金，后续课题以 I025 正式版为起点。

[同步前后 44 对本机报告](sync-527576a.csv) 采用 R003 I127 的 L10 和 R004 I021 的 Q1W 各 22 组。原档案净额均复现。前后成交、轮次、权益逐字节相同，快照仅忽略 run_id 和 log_timestamp。全量 Go 测试和 vet 通过。此次只验证代码同步，未新增独立行情或上传报告。

普通报告在研究树 output/backtests 下。L10-N2 沿用 I127 的 EIGEN 19:45 起点，分别从同步前后提交导出隔离副本，仅将 CLI 开始时间校验放宽到 15 分钟。两份报告在 .tmp/sync23/eigen-pre 和 eigen-post 各自的 output/backtests 下，表内该行记录隔离构建提交。

## 研究决策记录

[I021 仅滑窗解除](I021.md) Q1W 对照完成，近期 +5.63、连续 +14.56、历史 −3.12 U（相对 Q1N，各组有重叠）。用户选定 **Q1W 为当前主研究版本**，R004-013 e5de77f，使用 I021 计划 Q1W 参数（release_on_new_low_signal=4）。B20 保留对照，Q1N-S 保留历史候选。

[I023 SKYAI 震荡段复盘](I023.md) 两版成交一致。

[I022 SKYAI 首仓复盘](I022.md) 已完成。以下为历次决策，版本选择以上方 Q1W 为准。

[I020 新行情](I020.md) SKYAI 持平，ERA 的 Q1N 比 B20 少 8.01 U。未切换基准。

[I019 到期解除对照](I019.md) 已完成。完整区间 B20、Q1N 均领先三个时间版，补齐段 T12 优于 Q1N。暂不切换基准。

[I017 解除归因](I017.md) 13 次中 7 次有增量。滑窗解除 −4.44 U，颈线解除 −9.00 U。按增量持仓分摊，未调整机制。

[I016 连续区间验证](I016.md) 已完成。B20 本轮领先，Q1N 保持主基准待讨论。新增区间没有普通超额缩量，Q1N-S 仍待验证。

[I013](I013.md) 用户选定 **Q1N 为主研究基准**，沿用 B20 首仓与 4% 加仓预算，仅滑窗和双 V 颈线可在有效低点更新后解除。

用户决定保留 **Q1N-S 为重点对照候选**。等用户补充新行情后，按 [I014 的两版配置](I014-plan.json) 独立验证，Q1N 仍为主基准。详见 [I014 后续验证](I014.md#后续验证)。

[I015 正常新高 V 加仓归因](I015.md) 开启相对关闭 +117.51 U，维持 Q1N。

[I012 方案一](I012.md) 当时采用 Q1，B20 保留为原版对照。用 [I012 计划](I012-plan.json) 的 Q1 参数，方案三暂缓。

## I010–I011 历史实验与恢复

以下 B20、B16 配置和 182 份报告仅用于复核早期实验。正式版与 Q1W 的 44 份报告见 [I025 归档清单](I025-archive.csv)。

继续使用现有工作树 `TDealBot/research/vlow_tail` 和 `ResearchNotes/R004-vlow-w2`。参阅 [I010 与 I011 结论](README.md)、[逐信号结果](audit-evaluated.csv) 和 [分组表](audit-summary.csv)。

历史对照为 B20 与 B16。20% 和 16% 是首仓允许亏损占单方向满仓保证金的上限，超额按预算缩量。全局 VLow 距离上限 12%。小鱼尾减仓或四滑窗跌破触发后，按 4% 保护整轮，Q1 允许按 I012 条件解除并在下一次风险时重启。

I011 每次只放行一个受限信号。101 个完全错过信号中有 88 个可比较已平轮，35 个达标，集中在 10 轮，只有 2 个在最近风险后出现正式升级。不要把同轮各次放行收益相加。I012 已另测资格解除。后续可在新独立行情上验证四滑窗后反复受限且原仓风险已回到预算内的场景。

### I010–I011 完整报告范围

[清单](I011-archive.csv) 每行对应 Quantum 的一个 backtests/<run_id>.zip。sha256 为归档工具按固定顺序计算的六文件内容摘要，market_sha256 为批次记录的行情摘要。早期筛选保留研究记录、计划和结果表，原始报告本次仅选 I010 和 I011。

| 分组 | 数量 | 研究版本 | research/vlow_tail 提交 |
| --- | ---: | --- | --- |
| B20、B16 | 各 17 | R004-005 | 30c00c1f25aabdadb992eaebf7de419817743af4 |
| audit 等价诊断 | 17 | R004-006 | 17cc68768b382dc6db7482dc3d1b940138274d0e |
| pass 单次放行 | 131 | R004-006 | 17cc68768b382dc6db7482dc3d1b940138274d0e |

### I010–I011 恢复与复核

同机已有完整报告可跳过下载。换机按 master 的 `tools/research/archive/README.md` 配置本机 Quantum 凭据。在 `TDealBot/master` 执行下列 PowerShell。只查一个机会时可先按 run_id 筛选清单。全量复核需完整下载。

~~~powershell
go build -o bin/research-archive.exe ./tools/research/archive
if ($LASTEXITCODE) { throw 'build failed' }
$root = '../research/vlow_tail/output/backtests'
$rows = Import-Csv '../../ResearchNotes/R004-vlow-w2/I011-archive.csv'
foreach ($row in $rows) {
    $id = $row.run_id
    $result = ./bin/research-archive.exe -root $root download $id
    if ($LASTEXITCODE -or $result -notin @("$id restored_verified sha256=$($row.sha256)", "$id identical sha256=$($row.sha256)")) { throw "Check $id" }
    $report = Get-Content "$root/$id/backtest.report.json" -Raw -Encoding utf8 | ConvertFrom-Json
    if ($report.git_commit -ne $row.commit -or $report.run_id -ne $id -or $report.status -ne 'succeeded') { throw "Invalid report $id" }
    if ($row.group -eq 'pass' -and "w$($report.params.pass_minute)" -ne $row.case) { throw "Invalid minute $id" }
}
~~~

从 `TDealBot/research/vlow_tail` 执行。以下脚本按归档清单读取报告，不依赖原机器的 runs.csv，会重新生成研究档案中的计划和统计表。运行前确认没有未保存的改动，运行后用 git diff 比较。

~~~powershell
$n = '../../../ResearchNotes/R004-vlow-w2'
python "$n/audit_plans.py" --archive
if ($LASTEXITCODE) { throw 'plan check failed' }
python "$n/audit_review.py" compare --archive
if ($LASTEXITCODE) { throw 'comparison failed' }
python "$n/audit_summary.py"
git -C $n diff -- .
~~~

已在临时目录验证 INITfull 的 w29917768 可从 Quantum 恢复，摘要、提交和放行分钟一致。用本机原件按清单复算后，audit-baselines、audit-cases、audit-samples、audit-evaluated 和 audit-summary 五份 CSV 与原件逐字节一致。
