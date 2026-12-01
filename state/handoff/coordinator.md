# 大总管交接页（2026-12-01 轮换，会话 noise-canceling-meta）

- **固定名**：`noise-canceling-meta`（轮换不变）
- **下一件大事（b21）**：四个方向同时试，看哪条能明显超过原版 GTCRN（D129）。计划 `docs/plan/015_four-directions.md`；依据 `docs/experiments/exp026-train-diagnosis/summary.md`
- **已定**：D124 评测方案乙 · D125 网络盘扩到 250 GB · D126 会议室只留主说话人 · D127 暂停 B 组 · D128 先做不花钱的准备、点头前不开云机 · D129 四方向（`docs/plan/001_decisions-20261029-b1.md` 末尾）

## 收工状态（实测，2026-12-01）

- 云上 0 台（`rp.py spend`：open_pods 空），累计 28.67 / 100 美元；网络盘 250 GB，存储费每天约 0.7 美元
- 手下窗口全关（cloudrun · trainer · traindata · evalcmp），pi 全退
- b19 评测与 b20 诊断全部合进 main：#238 训练记录 · #245 · #250 调研 036 · #246 数据对比 · #247 评测收尾 · #249 训练诊断 · #251 判读
- 本分支 `chore/coord-20261116-b19` 已推送但没开 PR（看板 · 决策 · 待定 · 汇总 · 015 计划都在这里）→ **新大总管先开 PR 合进 main**

## 检查点与数据（别删）

- 网络盘：`/workspace/runs/exp025-formal/`（6 个运行检查点）· `/workspace/repo-2a07e8ed`（离线输出 7 份）· `/workspace/shards/batch5` · formal1 旧原版输出（作废未删）
- 本机：`_tmp/20261201-cloudrun-eval-formal/`（成绩单取回件 · 账本事故证据）· `_tmp/20261201-b20/listen/`（4 对听测，答案表在 `docs/experiments/exp026-train-diagnosis/trainer/builds/listen-20261201a/`）· `_tmp/20261126-trainer-formal/`（检查点取回包）

## 待办（`state/backlog.md` 末节「云上与评测」）

- 本机识别账本 `_tmp/20261201-b20/asr-ledger-local/`（805 次 · 0.077 美元）下次开云机合进主账本
- #239 · #240 · #241 下一轮云评测前修（015 地基 1）
- CI macos 多次约 15 min 处被取消，查原因
- 主仓里有两个旧 worktree 待清：`noise_canceling.worktrees/trainer-train-logs`（pi 用过）· `noise_canceling-natural` · `noise_canceling-realmtg` · `noise_canceling-evalrun`（判读副本，b21 可能还用）

## 待人

- 人耳听测（可选）：4 对 + 吃字 4 段（car-passenger-s02/s05-mba · rail-air-cabin-c01-mba · cafe-c08-mba，原版 vs a-s1）
- `state/pending-decisions.md` 第十二组 12-2（#233 测速）仍开着

## 这一轮的教训（已写进各交接页与执行单第七节）

- 结论下之前必过 codex：本轮两次被推翻（背景稳定「变差」实为区间宽；音质降「六成是电平」实为目标电平选择造成）
- 云上：CPU 机常缺货（查开机目录、1 分钟间隔）；网络盘满时写入得 0 字节；开机检查门槛按任务分、不过先报不自动删；跨机并行用独立账本 + 事后合并

## 重开时

1. 加载 coordinator-dispatch skill，`--rename-self` 成 noise-canceling-meta
2. 读本页 · `docs/plan/015_four-directions.md` · `docs/experiments/exp026-train-diagnosis/summary.md` · `state/coord.md` 末 30 行 · 决策 D124–D129
3. 先开本分支的 PR 合进 main，再按 015 第六节拆活（每个手下 2–4 个实体），从 origin/main 开 worktree
