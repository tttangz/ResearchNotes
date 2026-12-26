# R009–R011 归档交接

Quantum 保存 222 个独立运行包。使用 TDealBot/master 的 tools/research/archive 工具逐一上传并执行 verify。全部返回 identical，六文件摘要见各课题清单。SHA-256 指工具对六文件清单计算的摘要，与压缩包字节摘要不同。恢复时从 master 执行 `./bin/research-archive.exe -root <新目录> download <run_id>`，比对清单 sha256。配置与令牌只留本机。

| 课题 | 份数 | 保留范围 |
|---|---:|---|
| [R009](R009-vhigh-mirror/quantum.csv) | 111 | 镜像前后、独占基准、整档与两种半档、187a8cd 验收，另保留 SKYAI、BLESS、INIT 的破低与更低高点对照 |
| [R010](R010-vhigh-giveback/quantum.csv) | 66 | 正式基线、选定重仓收紧、网格最优 2/7/35%、40029f4 空头验收，另保留上述三币的轻仓及完整方案 |
| [R011](R011-vlow-giveback/quantum.csv) | 45 | VLow 原版、重仓对照及 40029f4 多头验收，包含 EIGEN、RIVER 反例 |

## 复现 Bitget 行情

本次 market-push bitget 返回 unchanged。Quantum 的 market/market-bitget.db.zip 已另存至独立目录回读校验，原库 SHA-256 为 `aed00a34e1abf3806abd6a828dcd0b04637b218efb4e06529c37313d583c37d9`。该远端行情库会随后续同步更新，非版本化快照。

使用 `./bin/research-archive.exe -data <空目录> market-pull bitget` 恢复后，在本仓库运行 `python R009-vhigh-mirror/restore_market.py <源库> <独立新目录>/market-bitget.db`。脚本核对源库摘要，在新副本补入 EIGENUSDT 从 1797421500000 毫秒开始的 15 根 1m 合成的 15m 预热线，保留主库不变。本次从下载副本实测恢复的 SHA-256 为 `5aabf3fd01bd07d6a1fed1ee86014a5f6f8317cb5633b54a94c429703737f8ad`，与 R009 和 R011 本地研究库完全一致。若源库已更新，保留新库并另寻上述原始快照，勿覆盖线上库。
