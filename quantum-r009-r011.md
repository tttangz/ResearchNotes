# R009–R011 归档交接

Quantum 保存 222 个独立运行包。使用 TDealBot/master 的 tools/research/archive 工具逐一上传并执行 verify。全部返回 identical，六文件摘要见各课题清单。SHA-256 指工具对六文件清单计算的摘要，与压缩包字节摘要不同。恢复时从 master 执行 `./bin/research-archive.exe -root <新目录> download <run_id>`，比对清单 sha256。配置与令牌只留本机。

| 课题 | 份数 | 保留范围 |
|---|---:|---|
| [R009](R009-vhigh-mirror/quantum.csv) | 111 | 镜像前后、独占基准、整档与两种半档、187a8cd 验收，另保留 SKYAI、BLESS、INIT 的破低与更低高点对照 |
| [R010](R010-vhigh-giveback/quantum.csv) | 66 | 正式基线、选定重仓收紧、网格最优 2/7/35%、40029f4 空头验收，另保留上述三币的轻仓及完整方案 |
| [R011](R011-vlow-giveback/quantum.csv) | 45 | VLow 原版、重仓对照及 40029f4 多头验收，包含 EIGEN、RIVER 反例 |

## Bitget 行情来源

R009～R011 使用的 EIGENUSDT 预热 K 线已纳入正式库并同步至 Quantum。2026-12-16 19:45 至 20:00（UTC+8，右端不含）这根 15m K 线由 15 根连续 1m 行情合成。无需再次补线或创建研究行情副本。

本机复跑将工作树的 `config/backtest.local.json` 中 `market_data_dir` 指向 `TDealBot/master/data/` 的绝对路径。换机需要取回行情时，在 master 运行 `./bin/research-archive.exe -data <空目录> market-pull bitget`，核对结果后再使用。不要覆盖已有未同步数据。

本次同步后正式库共 297,000 根 K 线，SQLite 完整性检查通过。Quantum 回读、正式库和当时研究副本的 SHA-256 均为 `5aabf3fd01bd07d6a1fed1ee86014a5f6f8317cb5633b54a94c429703737f8ad`。后续新增行情会改变整库摘要，复验历史区间时对照各课题行情指纹。临时副本已清理。
