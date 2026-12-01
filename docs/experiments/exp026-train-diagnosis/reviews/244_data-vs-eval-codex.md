# 评审 244 · exp026 训练数据与评测集分布对比（codex · gpt-6-astra · read-only）

> 对象：`docs/experiments/exp026-train-diagnosis/` 下 data.md · dist.py · sides.py · report.py · tests/test_dist.py。依据：out/stats.json · exp025 data/ 的 mix.py · loader.py · recipe.json（exp/026-data-vs-eval，PR Closes #244）。
> **只审 1 轮（大总管定「codex 1 轮后开 PR」）· 总评「修改」**。P1×2 P2×4：全部属实、都已改。停止线没有满足（本轮有 P1，改后没有再审）。

## 第 1 轮（2026-12-01）· 总评「修改」

原文：主仓 `_tmp/reviews-traindata-026/exp026-codex-1.md`（不入库）。effort medium，耗时 47 秒。

- **P1｜sides.py:142 假波形不能复现真实随机流**（#1）
  - 核实：属实。截取起点的随机数范围依赖波形长度，假波形下逐段对不上。只比分布时结论不受影响，但原文写成照 loader 顺序复现，容易被读成逐段一致。
  - 处理：pi traindata-dist2 把方法说明改成「配方层面的分布模拟，不是逐段重放」；data.md 第 1 节同改（traindata）。重跑后各统计数不变。
- **P1｜data.md:33「不是主要缺口」超出证据**（#2）
  - 核实：属实。17.1 % 的评测段超出训练信噪比范围，没有按失败段比过。
  - 处理：traindata 改为「按中位数接近，但不能排除」，写明超出的多在高的一头；V-SPLVL 那行只说人声电平和低信噪比一头被覆盖。
- **P2｜sides.py:253 RIR 占比含未进训练的成员**（#3）
  - 核实：属实。分母 42210 是切分表行数，build 实际 39354。
  - 处理：表名标「筛选前候选池」，stats.json 加 note；data.md 同改。
- **P2｜dist.py:205/399「没有任何同时说话样本」**（#4）
  - 核实：属实。interf_ivs 为空只说明没有单独的旁人轨。
  - 处理：改为「没有单独生成 / 标注的旁人轨；录音里的人声量未统计」。
- **P2｜dist.py:342「缺口与设备无关」**（#5）
  - 核实：属实。
  - 处理：只写两设备中位数最大差 0.06 dB，频响未比较。
- **P2｜data.md:63 把 p90 写成最高值，口径混用**（#6）
  - 核实：属实。
  - 处理：分写 p90 24.2 dB、最大 29.6 dB（清单口径），表 1 口径最大 29.7 dB。

### 引用抽查

- codex 核实属实 5 条，不符 0 条。
- 无法核实 3 条（不在授权清单）：
  - 会议室人数、车内逐段记录：traindata 读 clips.jsonl 核过。
  - 成绩变化：读的是 exp/025-eval-cloud 的判读报告。
  - 成员复刻身份：只核到逐来源计数相等。
