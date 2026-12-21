# I126 VLow 指标公共门槛复用

研究代码 001b5fff3b9d08a180bc966c7af034691b721f28，EIGEN 的 19:45 CLI 副本 b316b4a77b50843186d2e2478a5288f95fb47047。只整理阈值与实现，不改 [I124-L10 参数](I124-L10.json) 或 VHigh。基础版、Pro、选币版都以 10 根、2 ATR 作为候选最低要求，左侧缓存按各自窗口取 10、15、15 根。Pro 强左 15 根、3 ATR 单独保留。选币版的候选间隔和 Pro 的历史窗口仍各自管理。

基础确认保留 2 ATR，或同时满足 1.5 ATR 与低点价 5%。Pro 与选币版使用基础兜底和共用扩展逻辑，达到 1.5 ATR 后再检查左侧高度 40% 或形态。先写 ATR 来源再写形态，保留强右判定。防守仍按最高价，正式按阳线收盘价。没有把形态或 40% 规则加给基础版。左侧 2 ATR 与右侧 2 ATR 分属不同业务条件，继续独立。

## 重构验证

重构前 dbb25fb 和重构后对 tests/testdata/strategy/v_structure.json 的 700 帧逐帧比较。对事件与快照依次编码为 JSON，Pro 再包含防守点、是否存在及历史。下列为事件数和改动前后相同的 SHA-256。

```
*vshape.VLowTracker 292 cd2842d495f652e12206eeb7fcf63c6b043fc84de6e6fe7df611e9c1e18fe805
*vshape.VLowProTracker 300 bcd022610c4149bf69cd65013d44addfc3497027aedb7dc13d9038274a3ccd00
*vshape.VLowSelectionTracker 414 57073d3c3b630ea31f0198a6f2c64231714a28f0b481b31f0b18130654c1aa40
```

22 段原配置重放，对照 I124 的 1/1 组。成交、轮次、权益文件逐字节一致。按事件、tick_timestamp 和 data 比较 1001 条确认、522 条破位、94 条防守锚点更新及 71 条正式复查，全部相同。区间与费用见 [I124](I124-count.md)。编号均在本机 output/backtests。

|样本|I124|I126|
|---|---|---|
|N1|38282da0c0c174fd53035ec522d6922c|cd6e08e67192f6e0b1534298ee9a17b0|
|N2|a77ce12593b040adb644a0c7ff38e811|87d0eb5cc01771085fd64fce5cdde3e0|
|N3|5fd0b1852ec3b9711a1862c63f367c44|7ca5b45eae419bae89e286048cbc2ab8|
|N4|1012fcf0bfa7458db707be54cbd7fe0c|cf4be04d809fbbb84fdc62d49fced2e8|
|N5|d36bae1707e91e9d4c8babd7498f5dd7|54808a42a18ef929172a64c16c5002c7|
|INIT|24a6831258303b3950f1793519642ed8|5a1e9e78844095e5e01d590a8a36fef4|
|BLESSext|bb8e915a869d5a6edb0d6ab791bf9406|94ab781a69fb8c3441dd94fe36f7e3e0|
|BCH|94ffe11f60500ad606176c0bcdaad4d2|f733ef02cec81d2f55e7a272406dfb83|
|BLESS|aa3a5aa43e941ddff6b4eb0b97fdbac1|d5e2a196cbde0daee6d886bd40e0e98b|
|ETH|ec8fcb486e05faeb581e8637c39af73a|80a5a01ad16c492940b169e934f45c19|
|xBTW|dfd3ae1c2ac8e2f22a31f3e364daea57|d7a7e9eed99a01567298e70f92556635|
|xCOLLECT|fbb072713c5aa715e485f5983ba19dab|58821fba45786e514983ea2009fb2fca|
|xETH|885902d77127c84a99c7bca7bc8dcef0|5ebee9b7d5439a1f9e7b19b8968a34a1|
|xRIVER|bbd2c593e9a7f49c3168bffb7710e3cf|0c04b5b8548765aaf18e1f83dd7cea86|
|xSKY11|968974d2637c9413dcdec74598eb5a2e|073cb56704b5d9f00734783e34d01548|
|xSKY12|990b56739cc8287b831870343b93b603|274f6022512d95162a6161e53e50efc3|
|xSOXL|6ffe5005ce7815be47e6607649ccc61d|d3b18dd35d5f74c8932910f40759e314|
|xSYN|3c3755883d9586de1586a12f38f14600|fdf9847756b74409dcc3317ef6f1974d|
|xUSELESS|118b5fddcad6e70f088f568e558af10c|406ee202e4b5c88b318f59f09526ac90|
|xZRO|297f32cd4d0082dd6b4a0a222786985c|5a06dcd4f9aed4597597a084e4b42b26|
|RIVERext|733c227a86cf0226a9c2b852334ffdb4|a094470496ea5c95e1c66ac58a546ec3|
|ETH1H|7a61b0fe253cad4e55fe11d6477cb54a|ffabfd5c195e7355c6db2b2c23657f49|

Go vet、指标和研究策略单元测试通过。全量测试仍有 I121 起的 TestVStrategySimulatedTrading 与 TestVStructureEventsAndSnapshots 失败。未更改旧样本。
