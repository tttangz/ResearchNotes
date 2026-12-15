# R002 VHigh 镜像重构

## 当前进度

[S01 持仓结构与收盘处理](S01-position-structure.md) 的 I001 已完成，三组 CLI 对照通过。用户授权测试通过后正式采用。研究分支 4c87b49 与 master f48985d 均已推送并核对远端。详见[正式采用](S01-position-structure.md#正式采用)。

## 目标与授权

用户要求一次完成 R001 最终架构的空头镜像，保留 VHigh 业务差异。范围为研究副本、CLI、离线测试、回测对照和文档。逐笔及权益精确一致后停止，不做调参、收益优化或实盘操作。

## 基准与候选

正式基准 3bf527a8d96050a4ac53bf88ae16a93cef086358，参考 VLow 正式重构 68ca402。VHigh-001 为未改动的内置 vhigh_tail，VHigh-002 为 strategy/research/vhigh_structure。两者均从研究提交 6f355660dab2db7a57d9f498545bbd7680f28c40 同一次构建运行。三段缓存沿用 R001 回归样本，已用于开发，不作为独立收益验证。
