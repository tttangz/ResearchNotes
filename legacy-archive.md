# 旧研究代码归档与恢复

2026-12-26。从 R012 开始，每个课题独立使用临时工作树、远端研究分支和结案标签。R001～R011 文档中的旧分支名称仅表示原始环境。远端与本地的两个长期研究分支均已退役。本地 vlow_tail、vhigh_tail 保留原目录和数据，分别以分离 HEAD 停在对应标签。

## 代码索引

| 远端标签 | 提交 | 用途 |
|---|---|---|
| archive/legacy-vlow | be2a3ce | 做多研究历史，包含旧本地标签 r003-i058-legacy 的 0740399 和原 R003 工作树的 700b974 |
| archive/legacy-vhigh | 98497b9 | 做空研究历史 |
| archive/legacy-r003-cli-base | 3cb8d24 | R003 I117 正式对照的独立 CLI |
| archive/legacy-r003-cli | b316b4a | R003 I117 至 I126 的五个独立 CLI 提交 |
| archive/legacy-r009-snapshot | 6c7f89e | R009 早期镜像快照 |

[逐提交索引](legacy-commits.csv)列出完整提交、引用课题和可恢复的引用。审计基于 ResearchNotes 4dfba34 的 746 个 Git 文档、索引及脚本文件（md、csv、json、py、ps1），匹配独立出现的 7～12 位短哈希和 40 位提交号。通过独立空仓库取回远端五个标签和 master 40029f4，核对标签目标、祖先链和 git fsck。两条旧分支全部历史可达，档案命中的 178 个不同代码提交可恢复。未读取本地回测原件、行情库或 Quantum 包，未重新验证历史交易结果。

## 已知缺口

[R004 同步表](R004-vlow-w2/sync-527576a.csv) 的 L10-N2 使用两个独立 CLI 构建，af46b2e8 和 4388ab1d 未在此次核查的本地 Git 仓库或远端归档中找到。同步前后基线 e5de77f 和 527576a 都可恢复。按[原始交接记录](R004-vlow-w2/handoff.md)，两份临时构建仅放宽 CLI 的开始时间检查至 15 分钟以容纳 EIGEN 19:45，重做相同改动只能复现逻辑，无法保证原始提交身份。其他未被档案引用的独立检查目录留在原处。主仓库另有本地临时对照 3931977，未被课题索引引用，仅保留本地引用。

## 恢复示例

在 TDealBot/master 中执行，先确认目标目录未占用。若要查阅特定版本，第二条命令的最后一个参数替换为索引中的完整提交号。不要在保留历史数据的旧目录里重置或清理。

~~~powershell
git fetch origin 'refs/tags/archive/legacy-*:refs/tags/archive/legacy-*'
git worktree add --detach ../research/review-R003 archive/legacy-r003-cli
~~~

研究数据和代码分开恢复。R009～R011 的 222 份远端回测见[Quantum 清单](quantum-r009-r011.md)。清单描述归档时点，本机后续已清理这些副本及 813 份未归档中间结果；后者仅能依据研究方提交的输入和脚本重跑。36 份早期对照的本地副本也已随旧工作树清理。
