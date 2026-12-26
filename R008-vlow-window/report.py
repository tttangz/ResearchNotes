from pathlib import Path
import csv,json,hashlib
a=Path(__file__).parent
def read(name):return list(csv.DictReader(open(a/(name+'.csv'),encoding='utf-8-sig')))
with open(a/'evidence.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['sample','run','file','bytes','sha256'])
 for r in read('A-runs')+read('B-runs'):
  d=Path('output/backtests')/r['run_id']
  q=json.load(open(d/'backtest.report.json'))['quality']
  assert not q['gaps'] and not q['warmup_gaps'] and not q['errors']
  for file in sorted(d.glob('backtest.*')):
   w.writerow([r['name'],r['run_id'],file.name,file.stat().st_size,hashlib.sha256(file.read_bytes()).hexdigest()])
with open(a/'I001.md','w',encoding='utf8') as f:
 print('''# R008 · 10 根与 15 根对照

**建议结案，保留 A。** 15m 的 16 段中 4 好、10 差、2 平，12 段回撤扩大，无一缩小。净额 879.79 → 833.54 U（−46.26），扣费已实现 845.53 → 798.78，浮盈 34.26 → 34.76。BLESS 单段拖累 30.48 U，去掉后仍少 15.78 U，再去掉 INIT 仍少 7.61 U。去掉最大正贡献 RIVER 则少 50.99 U。1H 三段 29.62 → 28.55 U，只有 USELESS_1H 变化。ETH_2_1H 样本不足。两周期存在重叠，合计只作对账，不代表组合收益。

## STRKUSDT · 北京时间

原工作台 13c1132e71c971f7910738fa61c102ab 与 A 的 12 月 23 日 23:15 K 均无信号。普通权限有效，距离合格，EXP5 0.6857。10 根内最高比例 47.93%。B 首次通过 11 根，H 20:45、L 21:30，比例 89.84%，收盘 0.054096 高于形态线 0.053987。23:30 冻结两根首仓资格，实时线 0.054245215，23:31 以 0.054252 成交，次日 00:18 部分减仓。新增轮扣费实现 +0.9447、浮盈 +0.0869，净增 1.0315 U，回撤仍扩大 1.29 个百分点。旧报告仅用于复核，正式对照均用新引擎与当前参数。

## 逐段结果

每格 A → B。净额 = 已实现（含全部已扣费用）+ 末价浮盈，单位 U。回撤按各段最大权益回撤率，单位 %。末两列为 B 长窗新发资格 / 成交。按未舍入数据计算差额。

|样本|净额|差额|已实现|浮盈|回撤 %|首仓|加仓|
|---|---:|---:|---:|---:|---:|---:|---:|''',file=f)
 for r in read('results'):
  def pair(k):return ' → '.join('%.2f'%float(r[v+'_'+k]) for v in 'AB')
  print('|'+ '|'.join([r['sample'],pair('net'),'%+.2f'%float(r['delta']),pair('realized_after_fee'),pair('float'),pair('dd_pct')]+[r[t+'资格']+'/'+r[t+'成交'] for t in ['首仓','加仓']])+'|',file=f)
with open(a/'I001.md','a',encoding='utf8') as f:f.write((a/'analysis.md').read_text(encoding='utf8'))
