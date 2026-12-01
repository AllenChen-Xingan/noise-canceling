# 大总管看板

> 只有大总管跟人说话。手下做完、卡住、要名额，只报给大总管。
> 大总管会话名：`noise-canceling-meta`（固定名，轮换不变；2026-11-26 起，人定。之前用过 e3 · c4 · 87 等）。tmux 工作区：`vdn`（`tmux attach -t vdn` 可以看）。

## 当前大事（2026-11-16 起，b19）

**开训：GTCRN 加训第一批**（人「我们应该可以开始训模型了」）。拆法与卡点 `docs/plan/014_training-kickoff.md`；训练机 RunPod + 网络存储盘（D96，人授权 AI 定）。批次 `_tmp/20261116-b19/`，tmux 工作区 `vdn`。b18（真实会议评测集 · 后处理）暂停，不在本窗口做。

| 手下 | 线 | 管的实体 | 状态 |
|---|---|---|---|
| evalcmp | 配对比较子命令 + 早期回声参考轨 · #155 · `feat/eval-paired-compare` · `../noise_canceling-evalcmp` | 评测器 · 评测参考轨 · 成绩单 | 已报到（noise-canceling-evalcmp-aa） |
| traindata | 训练数据下载 · 切分 · 混音配方 · #156 · `exp/025-train-data` · `../noise_canceling-traindata` | 训练数据集 · 数据切分 · 混音配方 | 已报到（noise-canceling-traindata-cc） |
| trainer | 训练器 · 损失 · 注意力头与条件输入 · #157 · `exp/025-trainer` · `../noise_canceling-trainer` | 训练器 · 训练损失 · 模型变体 | 已报到（noise-canceling-trainer-95） |
| cloudrun | Chrome 开 RunPod · 网络盘 · 开关机脚本 · #158 · `feat/cloud-runpod` · `../noise_canceling-cloudrun` | RunPod 账号与密钥 · 网络存储盘 · 云训练机 | 已报到（noise-canceling-cloudrun-8b）；花钱动作先报 |

- 2026-11-16 定稿计划 014 + 调研 034 · 035 + D96–D99 经 PR #154 合并；四个手下从 main 6abdbcc2 开 worktree

## 上一件（b10–b18，2026-11-03 起）

### 降噪效果（2026-11-03 起）

**降噪效果**（D80，人「a，我觉得做这个吧」）：在难场景里比 GTCRN 与其他候选，定训练 / 改进 / 换模型。第一步：盘点评测集对难场景的覆盖（人追问「评测集是否覆盖了很多难的场景」）。批次 `_tmp/20261103-b10/`，大总管 `5-app-5e`，tmux 工作区 `vdn`。

| 手下 | 线 | 管的实体 | 状态 |
|---|---|---|---|
| scenes | 021 开会场景目录 · #80 · `research/021-meeting-scenes` · `../noise_canceling-scenes` | 会议场景 · 噪声类别 · 场景声学条件 | 完成，验收过（25 测试 · 0 问题 · 路径清零），窗口已关；PR #83 已合并；4 题待拍板 |
| macmic | 022 Mac 内置麦克风 · #81 · `research/022-mac-mic` · `../noise_canceling-macmic` | 麦克风（设备链）· 设备链模拟 | 完成，验收过（12 测试 · 21 键 0 问题 · 路径清零），窗口已关；PR #84 已合并；1 题待拍板 |
| mtgdata | 023 真实录音数据集 · #82 · `research/023-meeting-datasets` · `../noise_canceling-mtgdata` | 真实数据集 · 真实锚 | 完成，验收过（25 测试 · 44 卡 0 问题 · codex 5 轮、4/5 轮无 P0/P1 · 无大文件无下载），分支已推送，窗口已关；PR #85 已合并；4 题待拍板 |

**b11（D81：按场景成绩单推进）**，批次 `_tmp/20261103-b11/`：

| 手下 | 线 | 管的实体 | 状态 |
|---|---|---|---|
| scenesuite | exp013 场景测试集 · #86 · `exp/013-scene-suite` · `../noise_canceling-scenesuite` | 场景测试集 · 合成数据生成器 · 设备链模拟 | 完成，PR #91 已合并（#86 关），窗口已关；1 题待拍板（会议室） |
| scorecard | 场景成绩单：评分模型 + 补评分项 + 标准 · #87 · `feat/scorecard` · `../noise_canceling-scorecard` | 评测器 · 成绩单 · 定标等级 | 完成，验收过（大总管复跑 131 测试 · tidy · schema 一致），窗口已关；PR #88 已合并（#87 关）；1 题待拍板（暂定过关线先用 vs 先盲听） |

两条已合并。

**b12**，批次 `_tmp/20261103-b12/`：

| 手下 | 线 | 管的实体 | 状态 |
|---|---|---|---|
| card1 | exp014 第一张场景成绩单（GTCRN）· #92 · `exp/014-scorecard-gtcrn` · `../noise_canceling-card1` | 成绩单（报告）· 降噪模型 GTCRN · 评测器（只用） | 完成，已收尾（窗口已关）· PR #97 待合并 |
| evalbp | 调研 025 成绩单评分方法对照业界做法 · #105 · `research/025-eval-best-practice` · `../noise_canceling-evalbp` | 评测器（只读）· 成绩单标准（只读）· 调研 025 | 完成，已收尾（窗口已关）· PR #108 待合并 · 开 issue #109 #110 |

**b15（2026-11-04，人「就是第一个大事情 / 就是评测集这个」）**：修好成绩单的评分方法 + 候选模型上同一张成绩单。批次 `_tmp/20261104-b15/`，大总管 `noise-canceling-84`，tmux 工作区 `vdn`。G-1..G-7 按默认推进，待人确认。

| 手下 | 线 | 管的实体 | 状态 |
|---|---|---|---|
| evalfix | 成绩单评分方法修正（025）+ 重出 GTCRN 成绩单 · #111（含 #109 #110）· `feat/scorecard-v2` · `../noise_canceling-evalfix` | 评测器 · 成绩单 · 定标等级 | 已报到（noise-canceling-evalfix-07）；#109 #110 修完；D85 新规则写完，对照表 runs/20261104-231355-da5821a4-resum-v2/compare.md；中途评审①（2 轮，P1×4 已修）；第 3 组写完，下一步中途评审② → 1 场景冒烟 |
| cands | exp016 候选模型（DFN3 低延迟版 · DPDFNet-2 · NoNoise-Mac）上同一张成绩单 · #112 · `exp/016-candidates` · `../noise_canceling-cands` | 降噪模型候选 · 外部输出入口 · 成绩单（只用） | 已报到（noise-canceling-cands-7f）；入口 PR #115 开（大总管复跑 0 失败 · tidy 过），P2 → #113 #114；两候选冒烟过（每段约 0.8–0.9 s，480 段各约 15 min）；下一步中途评审② → 跑 480 段；NoNoise-Mac 待人 |

> 2026-11-13 清理：PR #93 合并（收拢 b10 · b9 · fe 三条账本分支，补 D82–D84）；删 worktree cands · mixretest · coord99 · coordfe；删已合并分支 本地 24 · 远程 10；scratch 存档 `_tmp/archive-worktrees-20261113/`。

**b18（2026-11-13，人：合成数据有问题、完全没有降噪；要真实会议录音与真实降噪输出做评测；不能混回、换办法保持真实感；没用的数据集可删 → D94）**：批次 `_tmp/20261113-b18/`，大总管 `noise-canceling-68`，tmux 工作区 `vdn`。

| 手下 | 线 | 管的实体 | 状态 |
|---|---|---|---|
| realmtg | 调研 032 / exp024 公开真实会议录音评测集 + 本机数据集清点 · #151 · `research/032-real-meeting-eval` · `../noise_canceling-realmtg` | 真实数据集 · 真实会议评测集 · 本机数据存储 | 已报到（noise-canceling-realmtg-03）；选集 ICSI · AMI · AliMeeting，人批全下 6.0 GB（2026-11-13）；删除只出清单 |
| natural | 调研 033 / exp023 去掉混回、换办法保持真实感 · #152 · `exp/023-no-mixback` · `../noise_canceling-natural` | 引擎后处理 · 降噪模型输出 · 评测器（只用） | 已报到（noise-canceling-natural-b5）；options.md 初稿：A 舒适噪声 · B 字头放宽 · A+B，下一步冒烟；前 1–2 名要在 exp024 真实会议集上复跑；改引擎默认值前等放行 |

**b17（2026-11-13，人：按 hamel.dev《field guide》查评估器测一致性是否忽略假阳性 / 假阴性等问题，有问题就修）**：批次 `_tmp/20261113-b17/`，大总管 `noise-canceling-68`，tmux 工作区 `vdn`。

| 手下 | 线 | 管的实体 | 状态 |
|---|---|---|---|
| evalaudit | 调研 031 评估器体检 + 修复 · #142 · `research/031-eval-judge-audit` · `../noise_canceling-evalaudit` | 评测器 · 人耳标注 · 成绩单标准 | 完成，验收过（大总管复跑 vdn-eval 全过 · clippy · fmt · tidy · Python 34 条；codex 4 轮第 3、4 轮无 P0/P1）；窗口已关；PR #149 已合并（#142 关），worktree 与分支已删；P2 → #143–#147，范围外 → #148；人待做：20 题校准听测 `_tmp/exp022-listen/20261113-122017-3126/listen/` |

⚠️ 人要真实数据集与 D62「开发阶段不用真实录音」可能冲突 → mtgdata 出选项，进待拍板。

## 上一件大事（2026-11-02，已收口）


**推理引擎：降噪模型在 Mac 上用什么跑最快、最稳、最省电**（「轻快」尺子 · D53）。人定「可以先做1」。批次 `_tmp/20261102-b8/`。**✅ 2026-11-02 四条线全部合并（#55 #59 #66），窗口全关；下一件大事待人定（建议「降噪效果」）**

| 手下 | 线 | 管的实体 |
|---|---|---|
| applebe | 019 苹果引擎（Core ML · BNNS Graph · MLX）+ 总方案 · #45 · ✅ PR #59 已合并 | 推理后端 · 模型 · 评测器 |
| rustbe | exp010 纯 Rust（手写 GTCRN · tract / candle / burn）+ 基准程序 · #51 · ✅ PR #55 已合并 | 推理后端 · 模型 · 评测器 |
| fastpath | 020 / exp012 数学上更好 · #58 · ✅ PR #66 已合并 | 推理后端 · 模型 · 评测器 |
| hygiene | **旁支（人 2026-11-02 点名「也让你来管理，然后修复吧」）** 代码卫生：600 行上限进 tidy · cli 同名类型 · 拆 cli 大文件；第二段等 #57 合并后做采样率只写一处 · 阈值比对 · #62 · `feat/code-hygiene` · `../noise_canceling-hygiene` | xtask · vdn-cli · vdn-types（采样率）· vdn-eval（阈值） |

上一件大事「把效果好不好变成能量的尺子」✅ 2026-11-02 收口（#47 #48 #49 #50）。

## 手下

| 窗口 | 任务 | 交代文件 | 现状页 | 状态 |
|---|---|---|---|---|
| model | 002 起步模型与代码 | `_tmp/20261029-b1/model.md` | `state/handoff/model.md` | 完成，已收尾（窗口已关）；剩 3 题 + 三命门待人拍板 |
| pipeline | 003 Mac 音频管线 | `_tmp/20261029-b1/pipeline.md` | `state/handoff/pipeline.md` | 完成，已收尾（窗口已关）；剩 10 条待人拍板 |
| pse | 005 个性化降噪（PSE）调研 · issue #1 · 分支 `research/005-pse`（主目录） | `_tmp/20261030-b2/pse.md` | `state/handoff/pse.md` | 完成，已收尾（窗口已关）；7 条待人拍板 |
| abtest | exp003 DPDFNet-2 vs GTCRN 离线 AB 听测 · issue #2 · 分支 `exp/003-offline-ab`（worktree `../noise_canceling-exp003`） | `_tmp/20261030-b2/abtest.md` | `state/handoff/abtest.md` | 完成，PR #7 已合并（issue #2 关），窗口已关 |
| sota | 006 降噪前沿全景 · issue #3 · 分支 `research/006-sota-landscape`（worktree `../noise_canceling-sota`） | `_tmp/20261030-b2/sota.md` | `state/handoff/sota.md`（在其 worktree） | 完成，PR #6 已合并（issue #3 关），窗口已关；4 题待人拍板 |
| rubric | 007 降噪评分标准 rubric · issue #4 · 分支 `research/007-denoise-rubric`（worktree `../noise_canceling-rubric`） | `_tmp/20261030-b2/rubric.md` | `state/handoff/rubric.md`（在其 worktree） | 完成，PR #8 已合并（issue #4 关），窗口已关；4 题待人拍板 |
| evaltool | 004 评测工具链 | `_tmp/20261029-b1/evaltool.md` | `state/handoff/evaltool.md` | 完成，已收尾（窗口已关）；剩 11 题待人拍板 |
| p1 | P1 离线原型（Rust · GTCRN · 三件保命）· issue #10 · 分支 `feat/p1-offline-gtcrn`（worktree `../noise_canceling-p1`） | `_tmp/20261030-b3/p1.md` | 其 worktree `state/handoff/p1.md` | 完成，PR #13 已合并（issue #10 关），窗口已关；3 题待人拍板 |
| rustarch | 008 Rust 架构（含 AST 模块化）· issue #11 · 分支 `research/008-rust-architecture` | `_tmp/20261030-b3/rustarch.md` | 其 worktree | 完成，PR #15 已合并（issue #11 关），窗口已关；7 题待人拍板 |
| rusteco | 009 GitHub 上可学的 Rust 项目 · issue #12 · 分支 `research/009-rust-ecosystem` | `_tmp/20261030-b3/rusteco.md` | 其 worktree | 完成，PR #14 已合并（issue #12 关），窗口已关；4 题待人拍板 |
| align | 架构对齐 + 智能体部件接口 + 延迟账 · issue #17 · `feat/arch-align` | `_tmp/20261031-b4/align.md` | 其 worktree | 完成，PR #26 已合并（issue #17 关），窗口已关；待人拍板：IO 96 帧（延迟账 47.00 → 43.67 ms） |
| p2 | P2 认出你的声音（离线）· issue #18 · `feat/p2-speaker` | 完成，PR #32 已合并（issue #18 关），窗口已关；4 题待人拍板；盲听页 v2 在人桌面 |
| scene | 场景识别与路由 + 修音链 + 模拟环境 · issue #19 · `feat/scene-polish` | 完成，PR #35 已合并（issue #19 关），窗口已关；6 题待人拍板；盲听页在人桌面；_tmp 音频已移到主目录 |
| ondevice | 010 设备端自适应 + 可靠性调研 · issue #20 · `research/010-ondevice-adaptation` | `_tmp/20261031-b4/ondevice.md` | 其 worktree | 完成，PR #23 已合并（issue #20 关），窗口已关；3 题待人拍板 |
| multitalker | 011 一大堆人同时说话（调研）· issue #21 · `research/011-multitalker` | `_tmp/20261031-b4/multitalker.md` | 其 worktree | 完成，PR 已合并（issue #21 关），窗口已关；6 题待人拍板 |
| evalstd | 012 工业级 rubric 与评测的行业标准 · issue #22 · `research/012-eval-standards` | `_tmp/20261031-b4/evalstd.md` | 其 worktree | 完成，PR #27 已合并（issue #22 关），窗口已关；9 题待人拍板 + rubric 修改清单 R1–R14 |
| rlenv | 013 强化学习环境与分场景训练方案 · issue #25 · `research/013-rl-environment` | `_tmp/20261031-b4/rlenv.md` | 其 worktree | 完成，PR #29 已合并（issue #25 关），窗口已关；9 题待人拍板 |
| datasets | 014 真实录音公开数据集 · issue #30 · `research/014-real-datasets` | `_tmp/20261031-b4/datasets.md` | 其 worktree | 完成，PR 已合并（issue #30 关），窗口已关；6 题待人拍板 |
| evalimpl | eval 实现：vdn-eval · CI / QA / 人工三层 · 回归集与能力集 · issue #31 · `feat/eval-verifiers` | 完成，PR #38 已合并（issue #31 关），窗口已关；CI 每个 PR 跑 eval ci（回归 13/17 · 能力 0/10 · 探针 5/5）；4 题已并入待拍板清单 |
| prefs | 人耳结果 → eval 任务 · 偏好数据集 · 分场景默认 · `specs/rubric/preferences.md` · issue #37 · `feat/eval-prefs` | `_tmp/20261031-b4/prefs.md` | 其 worktree | 完成，PR #43 已合并（issue #37 关），窗口已关；待拍板 4-7 / 4-8 已并入；worktree `../noise_canceling-prefs` 保留待清 |
| benchsynth | **b7 重派（2026-11-02，交代 `_tmp/20261102-b7/benchsynth.md`）· 已报到（noise-canceling-benchsynth-19），完成，PR #47 已合并（cabf3d0，issue #41 关），远端分支已删，窗口已关；worktree `../noise_canceling-benchsynth` 保留待清（手下自己提交并推送了现状页 780eea3，越过「手下不做 git 写」，内容无害，已记）** · 016 评测基准 + 合成数据标准（按评测集倒推合成数据，D50）· issue #41 · `research/016-bench-synth`（worktree `../noise_canceling-benchsynth`） | `_tmp/20261031-b6/benchsynth.md` | 其 worktree `state/handoff/benchsynth.md` | 已报到（noise-canceling-benchsynth-49）|
| ears | **b7 重派 · 完成，PR #48 已合并（issue #42 关），远端分支已删，窗口已关；worktree 保留待清；人答卷回来后由大总管放 exp009 results/** · 017 覆盖更多人耳反馈（公开人评数据集 · MOS 预测器 · 音频 LLM 评委 · 作者听测提效 · 少量现场真人）· issue #42 · `research/017-more-ears`（worktree `../noise_canceling-ears`） | `_tmp/20261031-b6/ears.md` | 其 worktree `state/handoff/ears.md` | 已报到（noise-canceling-ears-03）· 实验编号 exp009 |
| judgeloop | **b7 重派 · 完成，PR #49 已合并（issue #44 关），远端分支已删，窗口已关** · 018 本机评分模型 + 调节模型闭环（D52）· issue #44 · `research/018-ondevice-judge`（worktree `../noise_canceling-judge-loop`） | `_tmp/20261031-b6/judgeloop.md` | 其 worktree | 已报到 |
| engine | **停（2026-10-31 会话中断）→ 2026-11-02 由 b8 applebe / rustbe 接续** · 019 推理引擎 Core ML / MLX / 自写 Rust 对比（D53）· issue #45 · `research/019-apple-inference`（worktree `../noise_canceling-engine`） | `_tmp/20261031-b6/engine.md` | 其 worktree | 已报到 |
| p2fix | 让 vdn-speaker 过架构闸门（拆出离线实验工具 crate · 改 tier） | `_tmp/20261031-b4/p2fix.md` | p2 worktree | 完成（tidy / check-deps 全绿），随 PR #32 合并，窗口已关 |
| applebe | b8 · 019 苹果引擎 + 总方案 · #45 · `research/019-apple-inference` | `_tmp/20261102-b8/applebe.md` | engine worktree `state/handoff/engine.md` | 完成，PR #59 已合并（issue #45 关），远端分支已删，窗口已关；worktree 保留待清 |
| rustbe | b8 · exp010 纯 Rust + 基准程序 · #51 · `exp/010-rust-backend` | `_tmp/20261102-b8/rustbe.md` | rustbe worktree `state/handoff/rustbe.md` | 完成，PR #55 已合并（issue #51 关），远端分支已删，窗口已关；worktree 保留待清 |
| fastpath | b8 · 020 / exp012 数学上更好 · #58 · `exp/012-fastpath` | `_tmp/20261102-b8/fastpath.md` | fastpath worktree `state/handoff/fastpath.md` | 完成，PR #66 已合并（issue #58 关），远端分支已删，窗口已关；剩余 P2 → #67 |
| hygiene | b8 旁支 · 代码卫生 · #62 · `feat/code-hygiene` | `_tmp/20261102-b8/hygiene.md` | hygiene worktree `state/handoff/hygiene.md` | 已派（2026-11-02 22:0x）；第二段等 99 的 #57 合并后由大总管放行 |
| hygiene | **归另一位大总管 noise-canceling-8d**（人在 8d 窗口点名；交代误写 e3，已更正）· #62 代码卫生：600 行上限进 CI · cli 同名类型 · 采样率只写一处 · 阈值比对 · `feat/code-hygiene` | `_tmp/20261102-b8/hygiene.md` | hygiene worktree | 不归本账本，进度见 hygiene worktree `state/coord-8d.md` |

## 规矩

- 见 `_tmp/20261029-b1/common.md`；本账本只记人后来改过的条目（标「人定 <日期>」）
- 调研必须用 workflow / deep research 做，要非常完整（人定 2026-10-29，原话：「需要用 workflow来做 researrch deep research 来弄，就是这个研究需要非常完整」）
- 一切走提交 · issue · PR（人定 2026-10-30，CLAUDE.md 铁律 15）：每条线一个分支 + worktree（人 2026-10-30 追加「现在必须开分之 调研分支」）：research/005-pse（Closes #1）· exp/003-offline-ab（Closes #2），各自 PR、CI 过后自己合并
- 提交由 hook 自动做（人定 2026-10-29，CLAUDE.md 铁律 14）；手下不做 git 写操作
- **大总管一次只做好一件大事，每个手下只管 2–4 个实体**（人定 2026-11-02，改 2026-10-31 版，见 CLAUDE.md 第五节第 4 条）：线 / 题 / 讨论都挂在当前实体下，其余按实体记进 `state/backlog.md`

- **自审改用 codex 换谱系评审**（人定 2026-11-02「审可以让codex来做」）：手下收尾前用 codex-review skill，连续两轮无 P0/P1 即停，结果落 `docs/reviews/`
- **codex 评审中途插入**（人定 2026-11-04「记住有的时候或者说合适的时候，需要插入 codex的交叉评审」）：耗时 ≥ 1 h 的重跑前 · 开 PR 前 · 结论给人前各插一次；派活交代里写明评审点。**中途只跑 1–2 轮**，修掉 P0/P1 就继续；多轮（连续两轮无 P0/P1）只在最后验收前（人定 2026-11-04「这种评审，基本上就是1-2轮就好……最后验收之前需要这种多伦评审」）

- **记决策号前先 `grep -n '^### D' docs/plan/001_decisions-20261029-b1.md | tail -1` 看文件最大号，并向另一位大总管发「占用 Dxx」**（2026-11-02 两次撞号：47 方 D66–D68；主检出 D77 被另一会话先用，我方改 D78）

- **所有代码文件 ≤ 600 行**（人定 2026-11-02，经 8d 转，随 #62 写进 CLAUDE.md 第五节第 7 条；不设基线、不留豁免，含 docs/experiments）：fastpath 合并前把 gtcrn_native.rs 1926 · main.rs 1280 · gtcrn_native/v2.rs 605 拆到 600 以下；#58 合并后通知 8d 扩扫描到 docs/

## 名额

| 名额 | 当前持有 |
|---|---|
| 重编译 / 全量测试 / 跑模型（1 个） | 空（a2·fe3 借用跑评测器收口对拍后已归还；cafe 10 段成绩单改前改后逐字同；此前 card1 02:39 归还，run 20261104-000444-e4511abc） |

排队：evalfix 冒烟（咖啡馆 32 段，约 20 min）排在 cands 480 段 + DSP 草稿之后

**另一位大总管 noise-canceling-a2**（2026-11-04 起）：「前端只算一次」（D71），批次 b13 · exp015 · tmux vdn-fe · 检出 `../noise_canceling-coordfe` · 账本 `state/coord-fe.md`；我方下一个实验 exp016；会改 vdn-dsp · vdn-models · vdn-scene · vdn-speaker · vdn-engine，承诺 GTCRN 输出逐样本不变。a2 经人同意删了 16 个已合并 worktree（card1、coord99 保留）。

**跨大总管约定**（与 noise-canceling-47，tmux vdn-rust，2026-11-02）：任一方跑计时基准前后互发「基准开始，约 N 分钟」/「基准结束」，期间对方不起编译、测试、推理；普通编译测试不打招呼。加锁文件：mkdir 主目录 `_tmp/heavy.lock`（内写 owner · 开始 · 预计结束，跑完 rmdir），由各自大总管放名额时建、收回时删，手下不碰（47 已确认）

## 进度板

进度（HH:MM）
- 2026-11-06 00:xx #134（030，Closes #124）合并，aux 关窗清理；开 #135（sweep 指纹 P2）· #133（hook）。四条路总览 PDF 上桌面；人选 D90：H-1 先重测再盲听（派 cands，分支 exp/021-mix-retest）· H-2 微调与注意力头一起做 · T-1 音色线 3 暂定 · L-1 盲听页已复制到 ~/Desktop/20261106-blind-listen-gtcrn-dfn3/
- 2026-11-05 16:0x 已合并 #130（016 勘误）· #131（027 微调，Closes #121）· #132（028 改结构，Closes #122）；main 全量 746 过 0 败。人定 D88 云 GPU 训练（数据等开训练线再下到云上）· D89 旁人说话交给另外的小模型（backlog）。finetune · arch · rl · timbre 关窗清理；剩 aux（扫 GTCRN 中）与 cands（等盲听）。桌面 PDF：026 · exp016（含勘误版）· 029 · 027 · 028
- 2026-11-05 15:4x 人定 D87：训练数据先不下；CI 账单停摆期按本机验收合并 → #120（81730e0f）· #127 · #128 已合并（PR 留言写明），#119 #112 #123 关闭；索引冲突由我两行都留。待：main 上全量测试（排在 aux → finetune 测速 → arch 测速之后）。三份结论 PDF 放桌面（026 · exp016 · 029）。timbre 关窗；cands 留着等盲听揭盲
- 2026-11-05 15:2x PR #120（timbre）· #127（cands）· #128（rl）都已开、本机亲手验收全过；⚠️ GitHub Actions 因账单付款失败不启动（「recent account payments have failed or your spending limit needs to be increased」），已问人：修账单或授权按本机验收合并。rl 收尾关窗（结论：RL 现在不做，排在微调之后）。名额 aux 扫混回（砍 DPDFNet-2，改扫 GTCRN）
- 2026-11-05 15:4x 人要多开手下比较 GTCRN 改进的几条路 → 四线：finetune 027 #121（微调+数据）· arch 028 #122（改结构/注意力头）· rl 029 #123（强化学习）· aux 030 #124（辅助判场景 + 混回比例，不重训）。共同交代 _tmp/20261104-b15/gtcrn-options-common.md，统一比较卡。exp 号预分：018 finetune · 019 arch · 020 rl · 021 aux
- 2026-11-05 15:2x 人定 D86：加训 GTCRN（微调 · RL · 加注意力头都在范围），不换模型；DPDFNet-2 前视 4 帧结构定死出局，DFN3 留作对照。开调研 027 #121，手下 finetune（vdn:finetune，worktree ../noise_canceling-finetune，实体：GTCRN 模型 · 训练数据集 · 训练方法）。timbre PR #120 已开（我在 1265fe37 亲手验收 745 过 0 败），等 CI
- 2026-11-05 12:4x skillfix 收尾：codex-review 隐私扫描已修（iconv → perl 严格校验；23 测试我亲手重跑全绿；timbre 原文件过、假密钥仍拦；codex 2 轮无 P0/P1）。技能真身在 2-aartifacts/skills/（不在 git，备份为按记录还原版）
- 2026-11-05 12:2x 人要「专门让一个手下来修」codex-review 隐私扫描误拦（P1/P2 开头被 file 认成图片，第二次）→ 起手下 skillfix（tmux vdn:skillfix，交代 _tmp/20261104-b15/skillfix.md，实体只一个：该技能的隐私扫描；先备份、先写红测试、不放松规则）
- 2026-11-05 11:57 timbre 名额 11:48–11:56 用完：旧代码三系统 243 项逐项同基线；新 ERB 量法提交 88de9880，对拍 0.000 dB；golden 只 V-TIMBRE 变；基线只 36 项 V-TIMBRE 变、通过数不变（GTCRN 2.27 · FE-M 2.02 < 3）。名额 → cands 跑 DPDFNet-2（约 13:15），之后 timbre 全量测试
- 2026-11-05 11:48 cands DFN3 成绩单跑完（run 20261105-103000-4cf04ac1，77 min，0 段失败，缓存 1920 条原样 + 新增 960）；DFN3 降噪 +2.16 dB、听感 +0.05、可懂度 +0.01，咔哒 +6/min、字头 −0.93 dB、背景稳 −0.74 dB；组合 过1/不过42/待测17 vs GTCRN 0/40/20。名额 → timbre（第 1 段半 + 第 2 段），之后回 cands 跑 DPDFNet-2（约 80 min）
- 2026-11-05 00:59 evalfix 全量重出 run 20261105-005916-4ccf0638 开跑（权重哈希 · 工作区干净 · 接电源 · build 17f5 已核），预计 03:30；延迟预算 planned_platform_for 进 vdn-types（只加法，16 kHz 逐位不变）；cands 等合并后跑两候选最终版
- 2026-11-05 00:07 evalfix 中途评审② 2 轮 P1×3 已修（SI-SDR 全零 · 干净人声掩码 · 重叠段桥接），申请冒烟名额 → 排在 cands 后；cands 草稿只跑 DSP 项，最终版只跑两候选、与 evalfix 的 GTCRN run 配对
- 2026-11-04 #115 外部入口 CI 过、已合并（分支保留）；名额给 cands 跑 DPDFNet-2 + DFN3 低延迟版 480 段（约 30 min）；NoNoise-Mac 人未选 → 默认 C 推迟；待告诉 a2：spectrum_golden 改冻结法（a2 会话现不在线）
- 2026-11-04 23:3x 会话重启，大总管改名 noise-canceling-26，已通知两手下；cands 入口 PR #115；evalfix spectrum_golden 改冻结法（技术题我定，要告诉 a2）
- 2026-11-04 人逐题定评分方法 → D85（G-1 B · G-2 B 干净人声单独跑 · G-3 C 单段 ≥ 5 字否决 · G-4 A · 4 dB · 0.1 · 不听咔嗒）；已转 evalfix。evalfix 首次编译名额已还；对 cands 外部入口提 3 处公平性（延迟标声明值 · 最坏一帧判不知道 · 截断查偷看未来），我同意
- 2026-11-05 人问音色项「代码和文档到底谁对，要研究和证据，开手下做，有错就修」→ 派 timbre（调研 026 · #119 · worktree ../noise_canceling-timbre · 分支 research/026-timbre-measure；实体：音色项 · N4 条文 · 判定线）；交代 _tmp/20261104-b15/timbre.md；名额排在 cands 后。更正 #119「没抓到」→ 已在 PENDING 登记
- 2026-11-05 机器 06:59 关机 07:00 重启（shutdown_stall 报告，起因未查）：tmux 与手下会话全断，大总管改名 noise-canceling-74；两个候选离线新 run 完整（各 mix/clean 480），锚点成绩单 065944 中断作废；名额重发给 cands，`claude --continue` 接回（交代 `_tmp/20261104-b15/msg-cands-resume.txt`），从锚点成绩单接着跑。evalfix 窗口随重启消失，worktree/分支仍待人删
- 2026-11-05 #116 CI 过（macos 4m18s）→ 合并 90ed08f2；关 #111 #109 #110；开 #117（e2e 夹具并发）#118（候选复位）；evalfix 验收通过、worktree 干净，笔记另存主目录 _tmp/evalfix/worktree-scratch-20261105/；关窗 + 删 worktree / 分支被权限拦下，等人处理；通知 cands merge main 后申请名额（估 3–3.3 h，含直通锚点 + 识别漂移核对）
- 2026-11-05 合并提交 bdf0ad57 + 987a3af8（cands 的 clean/ 入口补丁 + runner 没给 clean 时那 3 项只报不判、开头写明）；我亲跑 fmt · tidy · clippy 过，全量只一次 external_e2e 假红（与 evalfix 并发互删夹具目录，开 #117 P2），单跑 2 次 11/11 过；推送开 PR #116，等 CI。cands 最终跑定为另开新 run（mix + clean 一次跑全，不补旧 run、不写 amend），估 2.5–2.8 h，开跑前 codex 审 1 轮
- 2026-11-05 evalfix 收尾（codex 收尾 2 轮无 P0/P1，P2×5 已修，e3be788d）；待人 2 题记为 G-8 G-9。我在其 worktree 合 origin/main：解 main.rs · 评审索引冲突，system.rs:471 测试补 build 第二参数；全量只红 external_e2e 主测试（外部入口 × v2 干净人声路查不到输出，推断）→ 交 evalfix + cands 对齐修，合并未提交
- 2026-11-05 我验收 evalfix：tidy 过；全量测试首跑 vdn-schema 红（eval-suite.schema.json 少导出 4 个新评分项名）→ evalfix 重导出；--no-fail-fast 全量 0 红；名额释放；evalfix 开收尾多轮 codex 评审。教训：亲跑一律 --no-fail-fast（已记 memory tests-by-default）
- 2026-11-05 evalfix 全量 run 20261105-005916-4ccf0638 跑完（9986 s，1440 段，0 没跑成，规则 v2，供电 ac），名额归还；我核 clips.jsonl 1440 段齐；GTCRN 场景 0 过 / 40 不过 / 20 待测（只汇总版 1 / 42 / 17，请它说明变化），PSE 重叠项 passthrough 均值 0 与失败率 = 1 的 242 段待它说明；我占名额亲跑 tidy + 全量测试
- 2026-11-04 人选继续「降噪效果」（评测集）→ 合并 #97 #108；开 #111 #112、两个 worktree；派 b15 evalfix · cands；G-1..G-7 按默认推进，待人确认；合并顺序 cands 入口小 PR 先、evalfix 后
- 2026-11-04 evalbp 收尾：025 结论「算法大多对得上，偏在汇总（任一段不过 vs 均值 + 区间）」；codex 9 轮清零；待定 G-1..G-7 合进清单（替代 F-9 F-10）；开 #109 延迟测量器、#110 V-WEAK 低采样率；PR #108
- 2026-11-04 a2：#107（评测器 4 处改调统一频谱模块）CI 真跑通（run 41866359378，main+#107，跳过 0），已合并 8fea2ef2，fe3 worktree 与分支已删，a2「前端只算一次」收口、暂不碰 src/eval；a2 会话 auto-commit 在主检出替我提交了 207a847f（coord + 待定，原样，不丢东西），提交信息照留
- 2026-11-04 人（经 a2 转）「具体的评测方法，要看是否和好的 best practice 一致」→ 评测器归我方，派 evalbp 做调研 025（#105，b14，以 012 为底，给 F-9 / F-10 业界依据）；a2 派 fe3 做评测器频谱收口 #104（只换计算）
- 2026-11-04 允许 a2（D82 第二段）把评测器 estoi.rs · speech.rs · system.rs 的频谱计算收进 vdn-dsp：单独 PR、不改评分逻辑，cafe 常见档 10 段成绩单 JSON 逐位对拍；开工、合并前通知我；我方 F-9 或评测器 issue 动这些文件前先找 a2，先开工者先做
- 2026-11-04 #97 与 main 冲突（评审索引）→ 两边都留，08c59771 已推
- 2026-11-04 a2 fecore 对拍：基准在 990e7843 生成，改后 GTCRN 输出与引擎最终输出都逐位相同（src/models/tests/golden.rs）；exp014 成绩单在 a2 改动后仍可比
- 2026-11-04 a2 占用 D82（认人收进统一频谱模块）、D83（放弃认人门控，改做个性化降噪 PSE：同时说话也只留用户）→ a2 再占 D84（E-4 按需启停）→ 我方下一条从 D85 起；a2 占用调研 024（个性化降噪 / 目标说话人提取）→ 我方调研从 025 起；V-SIM-GATE / V-SIM-FA 这类门控评分项的意义要随 D83 重看（F-9 一起问）
- 2026-11-04 card1 收尾：成绩单 run 20261104-000444-e4511abc；评分项自检（V-SIM-GATE 对原声应「不适用」；V-PUMPV/V-TIMBRE 把残留噪声算成人声变化 → 看配对差值；V-INTF 口径对）；codex 3 轮清零；PR #97；人耳 7 题放桌面 20261104-vdn-gtcrn-listen；待定 F-9 F-10
- 2026-11-04 card1 带 --qa 10 段实测 193 s（3 系统，CPU 约 56%，吃字与听感都出分）→ 480 段约 2 h 35 min，开跑
- 2026-11-03 card1 冒烟过（cafe 常见档 ref 2.6 s · GTCRN 7.5 s）；名额给它正式跑（约 1–2.5 h，先量 10 段实测耗时）。观察：原声直通在 cafe 上 V-TIMBRE · V-PUMPV · V-SIM-GATE 也不过，待分析
- 2026-11-03 人「你直接帮我merge」→ #88 #91 合并（#91 前在其分支 merge main、解索引冲突、DATA_FILES 登记 scenes.json，131 测试过）；人「就留下第五版吧」→ 删 _tmp/exp013 前四版音频（约 13 GB，清单仍在仓）；人要手下跑成绩单 → 派 card1（b12）
- 2026-11-03 scenesuite 收尾验收过，窗口已关；b11 两线全收尾，tmux 无窗口。卡在人：#88 合并 · skill 第 269 行修复
- 2026-11-03 scenesuite 第五版（正式）build 20261103230756-17f5 通过（480 段 · 混响 0 不过 · SNR 99.4% / SIR 98.6% 段差 ≤ 1 dB · 68 测试 · 本机路径 0）；scenes.json 指向它；五版音频共约 16 GB 都在 _tmp，去留待定
- 2026-11-03 scenesuite codex 4 轮达停止线（15 条全属实，改 13，剩 2 条 P2）；第五版（最后一版）build 名额给它；开 issue #89（设备链后有效 T60 / DRR）· #90（codex-review 位图误判，skill 改动等人执行）
- 2026-11-03 codex-review 误判位图根因【实测】：macOS iconv 输出直接写 /dev/null 且超过约 100 字节就报「Inappropriate ioctl for device」，privacy-scan.sh:269 的 UTF-8 复核因此失败 → 长的 codex 输出被拦。修法：`iconv … -- "$r" 2>/dev/null | cmp -s - "$r"`。改 skill 被权限检查拦（自我修改），等人。016 synth-standard 第 45 行改为按时段切（S10①）
- 2026-11-03 scenesuite 第四版 build 20261103223725-72df 通过（同房间 37.5% · 混响 0 不过 · SNR 99.2% / SIR 98.2% 段差 ≤ 1 dB · 63 测试）；codex-review 隐私扫描把「P1」开头的输出误认成位图，第二次出现（macmic 一次）→ 改结构
- 2026-11-03 scenesuite codex 第 1 轮 P1×3 P2×2 + 实测房间自审已修（DEMAND 4 个未用环境按时段切 · ESC-50 截尾 · 4 条 MIT IR 直达起点 · build 自验电平 · 混响检查按声音类别）→ 第四版 build 名额给它；63 测试过。大总管定技术题：第 5 题按时段切（S10① 允许：前一半测试份、后一半裁判原料）· 第 2 题合成不像的声音在成绩单标「合成，待真实录音校」· 第 3、4 题已定（人选 A；阈值暂定）
- 2026-11-03 scorecard 收尾：大总管复跑 vdn-eval + vdn-schema 131 过 · tidy 过 · schema 一致 · levels 原 16 项未变；开 PR #88，CI 过；合并被权限检查拦（上次「可以 merge」只覆盖 #83–#85），等人；窗口已关。转交：scenesuite 合并时在 src/schema/src/eval.rs DATA_FILES 加 scenes.json 一行；ci / qa / calib 报告会覆盖旧文件（旧代码）→ backlog
- 2026-11-03 scenesuite 第三版 build 20261103222950-de56 通过（480 段 · 同房间 37.5% · 混响检查 0 不过 · 54 测试 · SNR/SIR 99.2% 段差 ≤ 1 dB）；在查「三版削波都是 0」
- 2026-11-03 scorecard 合并前复跑：nrmos_parity 3/3（SCOREQ 差 0 · Distill-MOS 0.00225）· 全量 release 84 组过；名额转 scenesuite
- 2026-11-03 scenesuite 混响修法实现（54 测试过；三包大小与方案一致；预演 240 段约 37% 人声与底噪同房间；reverb_check 480 段 0 不过、6 个负对照全红；修 MIT 列车 IR 直达峰误判；SCAFE 户外露台拆出咖啡馆类）→ 申请第三版 build，排队等 scorecard
- 2026-11-03 scenesuite 混响方案批（一段 = 一个房间；6 个地点同房间实测 RIR + 噪声：ACE · McVAMPIRE；其余 MIT 271 条实测 IR 按 T60 区间配 DEMAND；公交 / 地铁 / 机舱 / 候车厅标「非同房间」；检查改生成端约束 + 清单比对）。人在问答里选下载 A 约 685 MB；T60 阈值 ×[0.8, 1.25] 大总管定为暂定
- 2026-11-03 scorecard V-CLICK 排查：自造平滑增益负例原误报 1746 次 / 分钟 → 修算法（离群跳变 · 干净人声解释不了 ≥ 一半 · 背景分轨排除）+ 两条负例测试；参考降噪器 cafe 约 100 → 28 次 / 分钟，剩余机器分不开，5 处样本在 `_tmp/scorecard/click-check-20261103/`。大总管定：V-CLICK 先只报不判，等 GTCRN 成绩单再决定要不要人听；P06 拆为 30% xfail + P10 40% 必须判不过；scorecard 起 codex
- 2026-11-03 scenesuite 第二版 build 20261103215813-c025 通过（480 段 · 40 测试 · 0 削波 · scenes.json 60 条）；两版音频共 6.5 GB 都留；codex 推迟到混响修完
- 2026-11-03 人试听 b22d 反馈：说话声与场景底噪的混响不一致（原话「很多说话声和场景实际上能给的环境混响不一致啊」）。原因：底噪是真实地点录音、人声套随机 T60 的模拟长方体房间。已转 scenesuite 出修法方案（同房间实测 RIR + 噪声如 ACE · 实测 RIR 库 · 加「人声 vs 底噪混响一致」机器检查）
- 2026-11-03 scenesuite 自审修 7 项（干轨提前 1–2 ms · 会议室电平 · 补 7 种声音 · 风噪 · 有规律声音电平 · 方位角 · 防泄漏加对照 exp006 test/seq 只报告）+ 场景任务改 60 条（加外接麦对照）→ 名额给它出第二版 build；第一版保留
- 2026-11-03 scorecard 名额归还（通过）：eval ci 门禁过、探针 9/9；全量 release 83 组过；gtcrn 因 worktree 无权重被跳过 → 告知 VDN_GTCRN_ONNX；P06 由 30% 改 40% 打回 → 30% 留 xfail 记局限 + 40% 必须判不过
- 2026-11-03 scorecard：成绩单命令 · scorecard.md（与代码比对）· 片段清单 schema 写完；cafe 常见档试跑能出表；V-CLICK 在参考降噪器上约 100 次 / 分钟（直通为 0），疑误报待查；external-mic 240 段未进任务 → 转 scenesuite；名额给它跑 eval ci + 全量测试
- 2026-11-03 人要试听 → 大总管从 build b22d 挑 11 段（8 个场景常见段 + 家里补一段 + 咖啡馆压力段 + 不加麦模拟对照）调到约 −23 dBFS 复制到 `~/Desktop/20261103-vdn-scene-samples/`（原件不动，非盲听），等人反馈「像不像真的」
- 2026-11-03 scenesuite 第一版 build 20261103214702-b22d 通过（480 段，18 s，音频 3.2 GB 在 _tmp；清单 / 哈希进仓；39 测试 · 防泄漏三项交集 0 · SNR / SIR 98.2% 段差 ≤ 1 dB）；scenes.json 30 条 graders 待 scorecard 填；锁已删
- 2026-11-03 scenesuite 下载完成实测约 447 MB（单包最大 130 MB），登记 materials.json；自报冒烟跑满规模 17 s 未申请名额（已记，以后整批先申请）；名额给它跑第一版 build（480 段 = 15 地点 × 16 段 × 2 设备，约 2.5 GB）
- 2026-11-03 scorecard 名额归还（通过）：Distill-MOS 导出 ONNX（复数 STFT 换实数卷积，对原模型差 1.4e-6，17.6 MB 在 ~/vdn-data，哈希进仓）；对拍 6 段 SCOREQ 差 0、Distill-MOS 0.00225；onnx 包另装在主目录 _tmp 29 MB；锁已删
- 2026-11-03 scorecard：4 个新评分项 + 探针 36 测试过（ESTOI 对 pystoi 差 0）；批改 src/schema/（片段清单 schema 导出与正负例）；levels.json 手加 6 条打回，改为 calib --write-levels 自动补新项为 L0 + 测试
- 2026-11-03 人「可以 merge」→ #83 #84 #85 按序合并（#84 #85 与评审索引冲突，保留两行解决），#80–#82 关；两个 b11 分支已 merge main。scorecard 方案批（SCOREQ ONNX · Distill-MOS 导 ONNX 后对拍）；scenesuite 方案批（15 × 16 段 × 12 s = 240 段；防泄漏按 LibriSpeech 奇偶位 + DEMAND 后 40%；下载 ESC-50 约 75 MB + DEMAND 三包约 350 MB，累计约 425 MB，大总管批）
- 2026-11-03 人定 D81（按场景测能力 → 成绩单 → 针对优化；听感用 SCOREQ 主 + Distill-MOS 交叉）；派 b11 两线 scenesuite · scorecard
- 2026-11-03 macmic 路径清零复查过，窗口已关；开 PR #84（022）· #85（023）。三线全收尾；合并被本机权限检查拦，等人。人新方向：按场景测能力 → 成绩单 → 针对优化（待确认后记决策）
- 2026-11-03 macmic 报收尾（codex 5 轮，4/5 轮无 P0/P1，22 条全改；12 测试 · 21 键 0 问题，大总管复跑过）；打回 1 处：findings/ 10 处本机路径。同类第二次 → 新记忆 `state/memory/20261103-no-local-paths-in-research.md`。另记：codex-review 隐私扫描把「P1」开头的输出误判为 PBM 位图（macmic 现状页「发现」），属 skill 问题，待告诉人
- 2026-11-03 macmic 发现 devices.md 第二节模式值被当设备键读（25 → 21 键），已修并加检查；大总管复跑 023 检查 0 问题，改 addendum 一处 unknown → non-laptop-unknown（3c9b779）；macmic codex 第 4 轮无 P0/P1，第 5 轮在跑
- 2026-11-03 PR #83 CI 过；大总管合并被本机权限检查拦下（「未经评审合并」），等人放行或人手动合并
- 2026-11-03 scenes 路径清零复查过，推送、开 PR #83（先于 022 / 023 合并），窗口已关
- 2026-11-03 scenes 报收尾（codex 5 轮，4/5 轮无 P0/P1，23 条全改）：空格 43 → 40；电视人声 SIR 改为「未知，0 ± 6 dB 只是测试假设」；三处不再写「只能自录」。验收打回 1 处：raw/ 三处本机绝对路径（铁律 12）。DNS 2020 实录 · Krisp 测试集两条候选记 backlog
- 2026-11-03 macmic 5 份交付齐，codex 第 1 轮在跑。关键发现【读系统文件】：本机系统调音文件显示，第三方普通采集拿到的 1 路内置麦已经过「每麦降噪 + 固定波束成形 + 均衡」（022 `findings/tunings.md`）。转交 mtgdata 的 DR-VCTK 改判由大总管在 023 分支改（d3743ac）并回写 D65；1 题待拍板（要不要在人的 Mac 上实测）
- 2026-11-03 scenes 五样产出齐，codex 第 1 轮在跑：无公开「按开会地点」分类，15 地点为本项目自定；15 地点 × 9 因素有 43 个空格（距离 · 突发 · 声级与 SNR 联动整列空；家里客厅、会议室 0 条）；4 题待拍板。mtgdata 已关，其转交（catalog v2 只加列 · DCASE 2016 声景线索 · AliMeeting RT60）由大总管接：catalog v2 下 check_cards 复跑 44 卡 0 问题；线索记 backlog。转交大总管：噪音 7 类缺 4 种声音 → backlog 场景分类器
- 2026-11-03 mtgdata 收尾验收过，窗口已关
- 2026-11-03 mtgdata codex 第 3 轮 P1×1 P2×5 全改；「没有…公开集」说法过强第三次出现 → 按规矩改结构（三份汇总页首加措辞口径）；第 4 轮在跑
- 2026-11-03 mtgdata codex 第 2 轮 P1×2 P2×4 全改；发现调研代理沿用已作废 D26（SA 只评测）→ 按 D64 改 5 张卡为可训练；放开它改 014 cards/README.md「结论」列（铁律 5）；第 3 轮在跑
- 2026-11-03 mtgdata codex 第 1 轮 P1×7 P2×3 全改（补 MOBIO Mac 录音 · DR-VCTK 只评测 · ACE 移出真实锚 · 下载估计改为 < 10 GB / 含 LIVETALK 整包约 20–25 GB）；第 2 轮在跑；检查脚本修复已验收
- 2026-11-03 mtgdata 6 份交付写完、codex 第 1 轮在跑；4 道待拍板（开发阶段用不用真实录音评测 · 下多少 · 三格要不要自录 · 申不申请 Ego4D）等三线齐了一起问。打回 1 处：check_cards.py 去旁边 worktree 找键表 → 改只认本仓库 + 环境变量显式指；合并顺序 021、022 先于 023
- 2026-11-03 macmic 调研已起（wf_16dd3e65-ebc）；设备键表 v1：加 mac-unknown 与 non-laptop 8 个子键，原 12 键不改名
- 2026-11-03 scenes 调研已起；键表 v1：15 个地点 + 兜底 other（加 bus-metro-cabin），三方已对齐
- 2026-11-03 macmic 设备键表 v0（12 个键）已发；调研计划批准（4 路 + 4 怀疑派 = 8 代理；补：Air 单列 · 嘈杂环境录音什么样 · 可执行的 Air 麦模拟步骤）
- 2026-11-03 scenes 草稿键表 v0（14 个地点）已发；调研计划批准（5 路 + 2 怀疑派 = 7 代理）
- 2026-11-03 mtgdata 四路调研完（44 张新卡，检查 0 问题）：无「Mac 内置麦 + 会议 + 设备标签」公开集；开放办公 · 机场车站 · 街边只能自录；家里 MISP2021；笑声附和 ICSI；约 20 项要注册。Mac 材料已转 macmic。scenes 因大总管漏回报到停了约半小时，已催
- 2026-11-03 mtgdata 调研计划批准（4 路 + 4 怀疑派 = 8 代理；补：按设备筛笔记本段 · 笑声 / 附和 / 情绪语音 · 与 D62 关系只列事实）
- 2026-11-03 b10 派三条调研线（scenes · macmic · mtgdata）补评测维度；名额不需要（只调研）
- 2026-11-02 约 22:40 e3 窗口收工：人「这些东西下一阶段要做的东西，都记下来，后面的窗口可以再定」→ 待拍板第〇·五组 E-1–E-3 · backlog · board 接续点已写；名额空、锁无
- 2026-11-02 fastpath 收尾：PR #66 合并（默认 native-v4i · codex 3 轮 · 600 行拆分）；剩余 P2 → issue #67；转交「接起来」：产品接入 v4i、src/dsp 重采样多累加器；测速提醒：rt 连续跑会被降级，连续峰值用 --qos ui，长计时 caffeinate + 查电源
- 2026-11-02 fastpath 600 行拆分完成：gtcrn_native.rs 1926 → 445（+ weights / cost / kern / ops / block / dpgrnn / simd / tests）· main.rs 1280 → 485（+ alloc / nets / util / parity），最大 532；35 测试过、11 个后端对 ORT 指标拆前后一字不差；已 merge main 并删 fields.rs 三条 APPLE_ONLY。下一步结论 + codex
- 2026-11-02 22:13 fastpath v4short（电池，3 轮，第 2 轮受干扰）：16 ms 节奏每帧平均 v2-fast 0.091–0.135 · **v4i 0.073–0.092 ms**（同轮比 0.62 / 0.93 / 0.80），CPU 0.5–0.7%，0 帧 > 3 ms；ui 整帧 v2-fast 43.7–48.7 → v4i 35.8–36.2 µs（快 17–26%）。逐层：两输出一组卷积 en0 −30% · 深度卷积 4.35 → 2.77 · LN 2.59 → 0.48 / 3.18 → 0.99 · GRU 交错仅 −7%。**AI 定默认候选 v2 → v4i**。600 行拆分进行中
- 2026-11-02 22:03 fastpath v3short（电池，3 轮有效，负载 2.90）：16 ms 节奏 rt 每帧平均 **ORT 1.77–1.92 ms（CPU 11–12%，2 轮有 > 3 ms 帧 4 / 7 帧）** · v2-fast 0.125–0.130 ms（0.9%，约快 14 倍，0 帧 > 3 ms）· v3 0.130–0.134（没快）。分拆：深度卷积 3.8 → 2.7 µs、LN 2.3 → 0.45 / 2.8 → 0.95 µs 有效；倒数代除法让 GRU 7.7 → 8.8 µs 变慢（假设被推翻）。下一步 v3 改回除法 + GRU 显式交错（v3i）
- 2026-11-02 22:00 手下 hygiene（#62 代码卫生）归大总管 noise-canceling-8d（人在 8d 窗口点名），交代误写 e3 已更正；已转 99 对齐要点；8d 计时前照旧打招呼
- 2026-11-02 fastpath v3（按能效核写）：sigmoid/tanh 除法换倒数估计 + 2 次牛顿 · 3×3 深度卷积向量化（原离下界 5.1 倍）· LN / ERB 4 路 NEON 累加（原离下界 10–12 倍）；133.12 dB、最大差 7.6e-6、0 分配、32 条测试过；短计时同场加 ORT
- 2026-11-02 人定停测：「我觉得不用测了，基本上效果非常好」→ fastpath 停 paced-batt2；随后人改「你可以继续优化，然后schema他们那个可以开始做」→ fastpath 不收尾、继续 A 类优化，机器先给 99；耗电 · 插电节奏组 · 预取整帧标「待产品接入时测」
- 2026-11-02 fastpath 电池组 v2batt（3 轮全有效）：16 ms 节奏 rt 每帧平均 原 0.50–0.59 · v2 0.18–0.21 · v2-fast 0.14–0.17 ms，均无 > 3 ms 帧；CPU 原 3.2–3.8% · v2 1.2–1.4% · v2-fast 1.0–1.2%；重采样产品 60 µs/帧 → NEON 14 µs（差 2.4e-7）；STFT 7.3 + 4.9 µs；电量 35 min 内显示不变（满电附近不更新）
- 2026-11-02 人定 D79：优化与测速以能效核为准；先做输出不变的改写，改输出的留到降噪效果大事
- 2026-11-02 人要测不插电性能（「我其实想测试一下不插电的性能」）→ 电池组与插电组分开跑、分目录
- 2026-11-02 更正：run_v2.sh「卡住」不是程序错误——20:07 拔电、20:12 空闲睡眠、20:54 唤醒；单调时钟睡眠时停走。round 2/3 是电池数据（性能核乘加吞吐 66.9 → 35.4 /ns），旧目录留作电池对照。fastpath 已加：睡眠检测作废 · wait_due 测试 · 脚本 caffeinate + 每轮查插电 · v2-fast sigmoid 夹 ±87 防次正规数；27 条测试过
- 2026-11-02 20:55 fastpath run_v2.sh 卡住：round 2 native-v2-fast pace 16 进程跑 43 min（应约 96 s），停在 main.rs:674 sleep → 让其自停、修等待计算、加测试、只补跑缺的；锁延到约 21:30
- 2026-11-02 fastpath peak1（3 轮 × 6000 帧，插电，负载 5.7 → 1.1）：实时节奏 + rt 手写每帧 0.38–0.55 ms ≈ 能效核 0.59 ms，是连续跑 0.091 ms 的 4–6 倍 → 推断实时节奏下在能效核约 1 GHz（乘加延迟 E 4.4 ns / P 0.77 ns），下界与耗电按能效核算；两项微基准量错待重跑
- 2026-11-02 19:49 applebe 收尾：PR #59 合并（codex 8 轮 41 条全改，7、8 轮无 P0/P1）；fastpath 编译 + 17 条单元测试过、端到端仍 134.00 dB，开始计时
- 2026-11-02 applebe：Accelerate 措辞已写；`apple-rs/tests/fields.rs` 以 bench 为唯一真相源比对 JSON 键（抓到 late_* ≠ release_* 同名不同义并改正）；main.rs 4 条 + power_parse 4 条测试通过；codex 第 6 轮在跑。转交：bench 补计时窗字段（win_start_unix / win_end_unix / wall_s），否则手写版耗电不进排名 → 派给「下界分析」手下
- 2026-11-02 rustbe 收尾：PR #55 合并（0 分配整数证据 6000 帧 · 10 条单元测试 · 形状交叉校验）。AI 定：Accelerate「cblas / vDSP 路线已不采用；BNNS 路线待证实」；JSON 字段交叉校验由 applebe 在 apple-rs 加测试
- 2026-11-02 19:25 rustbe 报可以收尾（codex 5 轮，P1×7 P2×20 全改，第 4、5 轮无 P0/P1）；缺口：评审后改动只 cargo check → 给 5 min 名额重编 + 小对拍再开 PR。其待拍板：①手写替换 ORT → AI 定「随『接起来』大事做，挡线补齐前不进产品」②FE-M 去留（已在总清单）③报 tract bug → 4-12
- 2026-11-02 19:01 rustbe rt1（单次 60 s，只看方向）：按节奏手写 p50 ui 0.39 · **rt 0.21** · ui+工作组 0.62 · rt+工作组 0.61 ms（工作组变差，但设备未跑音频 IO）；同为 ui，10 min 那次 0.61 vs 这次 0.39 → 单次波动大于设置间差；native-fast 过对拍（133.4 dB），连续 0.0838 vs 手写 0.0898 ms。名额超时约 8 min（重编 9 min）。issue #53（engine NaN）已转 47
- 2026-11-02 18:43 人跑 powermetrics 矩阵完成（`apple/results/20261102-183322-rt/`，9 设置 × 60 s，插电）：CPU 功率 native-blas rt 71 mW · native rt 81 · BNNS rt 97 · BNNS + 自建工作组区间 123–138 mW（但每帧 0.80 → 0.2 ms、核 4.8% → 1.4%）· 忙等 4.2 W（证实降频）。空闲基线 111 mW 高于多段 → 背景噪声约 ±30–40 mW，只作相对比较。结论：支持 D74（提速花电），功率最低 = 手写 + Accelerate + time-constraint
- 2026-11-02 18:31 ⚠️ applebe `impact.sh` 留下 21 个孤儿基准进程（`eval "$CMD" &` 的 `$!` 是子 shell，kill 没杀到程序），18:10–18:31 一直按节奏跑约半个核 → BE-IMPACT 数据作废；人授权由大总管 pkill 清理；脚本已改（exec · kill+wait+kill -0 · trap）。教训：后台起进程的脚本必须 trap 清理并核实退出
- 2026-11-02 applebe：ECAPA 转不出 Core ML（补了 onnx2torch Clip 后又卡在 coremltools 不支持 prod），记「转不出」；BE-IMPACT 不能下结论：7 次「关」之间离散 10–22%，BNNS rt 慢 5.9%（噪声 10.6%）、手写 rt −0.6%（噪声 22%），都在噪声里 → 测法要改（前台负载不占满核 · 多跑几对 · 取最小值），留下次。暂停让 47 陪人跑真设备小测试（约 2 min），之后人跑 powermetrics
- 2026-11-02 18:02 rustbe 实时节奏 10 min（37 500 帧，ui，插电）：手写 p50 0.61 ms（连续跑 0.088）· p99.9 0.87 · max 6.95 ms · 6 帧 > 3 ms（BE-DEADLINE 不过）· 3.2% 核 · 0 分配；Accelerate 版 p50 0.44 · max 4.17 · 1 帧 > 3 ms · 2.5% 核（实时节奏下比手写快约 21%，原因未查）。结论：连续跑的帧耗时在产品节奏下不成立
- 2026-11-02 人答 D69/D74 冲突 → D75：看实际耗电（mW）+ 对其他程序性能的影响（固定负载变慢 ≤ 1% 目标 / 2% 上限），活动监视器 CPU% 只作参考
- 2026-11-02 47 方决策（其分支，编号已顺延）：D73 最低系统 14.4；D74 降噪线程接受低频（能效核约 1.1 GHz，0.7 ms 计算变约 3 ms；功耗 72 / 77 / 101 mW；time-constraint 默认开、Workgroup 默认不加）。⚠️ D74 与 D69「CPU 1%」口径打架：低频下 CPU% 高、耗电低 → 待问人。编号约定：记决策前看对方最大号、发「占用 Dxx」；我方下一个从 D75 起
- 2026-11-02 rustbe ①：Accelerate 版逐值一致（134.2 dB）但只快 4.7%（0.0844 vs 0.0886 ms），每帧 11 次分配（Accelerate 内部），过不了零分配；全进程每帧分配：手写 0 · ORT 1557（FE-M 1023）· tract 2247；bench 加了 `--qos rt` 与 `frames_over_3ms`。② 实时节奏长跑到 18:07
- 2026-11-02 17:42 applebe 归还：苹果引擎最快 = BNNS Graph + GRU 展开，GTCRN p50 0.155 ms（ORT 0.384，快约 2.5 倍）、每帧 0 分配、134 dB；手写 Rust 0.088 仍最快。Core ML CPU fp32 0.39 / 展开 0.21 ms、每帧约 300 次 malloc、所有算子落 CPU、fp16 54 dB 不过；MLX Python 5.7–6.2 ms；FE-M 转不了 Core ML（view_as_complex）；修了 coremltools 分组 ConvTranspose2d 错转。⚠️ **按实时节奏 16 ms/帧跑 10 min：p50 0.82 ms（连续跑 0.155）、max 11.8 ms、4.8% 核，超 D69 上限，BE-DEADLINE 不过**——推断降频或被挪到能效核。DFN3 `_ll` 下界：连续跑三图 p50 0.61 ms / 10 ms ≈ 6.1% 核 → 不做流式重导出（AI 定），盲听用离线处理即可
- 2026-11-02 人同意：GTCRN 主模型（D33）当假设继续验证 → 下一轮盲听放 DFN3 `_ll`（backlog 人耳）；019 把 DFN3 加进必测，看 1% 预算内跑不跑得动
- 2026-11-02 17:30 applebe 主基准跑完，在跑 10 min 实时节奏超时帧检查（到约 17:40）。venv 核清：实际下载约 270 MB（exp010-venv 约 200 MB + 新建转换用 exp010-venv-ct 约 73 MB，因 coremltools 9.0 在 py3.13 崩），无单次 > 500 MB；du 982 MB 是 torch 解压后体积
- 2026-11-02 17:13 rustbe r5b：手写 GTCRN 逐位不变优化后 p50 0.0875 ms（D69 预算 ≤ 0.08 ms，差约 10%）；Python ORT p50 0.40 vs Rust ORT 0.38 ms（Python 慢约 5%，输出逐位相同）；10 min 长跑 133 dB · reset 逐位相同 · FE-M 改写图逐位相同；Accelerate 小矩阵 11 µs vs 手写 21 µs，下一步接进去
- 2026-11-02 人补「或者说最高2%」→ D69 改：目标 1%、硬上限 2%（AI 理解，待确认）；已转 applebe
- 2026-11-02 applebe 写 standard.md §6.1 CPU 分摊（合计 1.00%）：降噪推理 0.50 · 认人 0.15 · VAD 0.06 · 场景 0.07 · STFT 与重采样 0.07 · 采集输出 0.05 · 修音 0.05 · 余量 0.05。风险：认人 1.2% 超总线（→ backlog 认人）；手写 GTCRN 0.63% 超 0.50%（019 内看）；FE-M 在 ORT 上约 3.7%，D33 备选要重估（收尾时出题）；四项未量（→ backlog）
- 2026-11-02 人定 D69「我的底线是1%」→ 整个降噪软件常开 ≤ 0.01 核（AI 理解口径，待人确认）；已转 applebe 改 BE-CPU
- 2026-11-02 applebe 调研收回（8 代理，各过怀疑派，本机未测）：只有 BNNS Graph 能在推理线程每帧直接调（单线程、预分配后不分配）；Core ML 每次预测新建 ObjC 对象，只能登记豁免，神经引擎 fp16 且 GRU 上不去；MLX 每帧加锁等后台线程，长处是本机微调。补了 GRU 手动展开变体。题 2-8（最低系统版本）已登记，等实测再问
- 2026-11-02 人问「苹果引擎怎么写的 · 参照标准是啥」→ D68：先写评判标准（applebe，standard.md）· 一切测速从 Rust 调 · Python 数字量出与 Rust 的差（rustbe 测 Python ORT vs Rust ORT）
- 2026-11-02 16:33 rustbe 基准结束（正式版 r4，16:32:36 开跑，在干扰时段之后，负载 2.25 → 2.04；r1–r3 留作参考）：GTCRN 手写 Rust p50 0.10 ms、最大 0.13–0.28 ms、每帧零分配，比 ORT（p50 0.37–0.38 ms、最大 0.43–1.0 ms）快约 3.7 倍，对拍 SNR 134 dB；tract 跑 GTCRN p50 0.37–0.56 ms、每帧分配 2247 次，不如 ORT；FE-M tract p50 0.58–0.68 ms vs ORT 0.36–0.38 ms，ORT 更快。名额收回转 47
- 2026-11-02 rustbe：tract 对拍过（GTCRN SNR 130 dB；FE-M 缺 SplitToSequence，等价改写为 Gather 后对原图 110.8 dB）；冒烟 GTCRN p50 tract 0.47 ms / ORT 0.51 ms（非正式）。另一位大总管 noise-canceling-47（tmux vdn-rust，Rust 骨架线 rs-shm / rs-entry）的 miri 占满 1 核 → 已结束；已向 47 提议两边「计时基准前互相打招呼」
- 2026-11-02 rustbe：手写 GTCRN 编译过、与 ORT 逐值对拍过（37 段，最差 SNR 119.2 dB，最大差 1.6e-4，无一帧差 > 1e-3）；下一步加 tract 后端（吃 ONNX · 支持 GRU · 面向流式），再申请基准名额。applebe 已报到（M5 · macOS 27.0.1 · 插电），起调研 workflow：Core ML · BNNS Graph · MLX · 实时线程可调性与 Rust 绑定，各配怀疑派
- 2026-11-02 judgeloop 收尾：exp011 三参数自动调无收益（SCOREQ −0.027 [−0.037, −0.016]，41 段 / 10 说话人；上界 +0.008）→ 第一版不做；PR #49 合并；转交两条已登记（3-6 · backlog 下一轮盲听）
- 2026-11-02 15:55 judgeloop：14:15 电脑睡眠中断回复，空闲约 1.5 h，已催续跑。停在 exp011「留出评分 + 吃字」：奖励打分 · 拼接 · 红线已提交；留出评分因识别读不了 32 位浮点 WAV 超时没落盘 → 改 judge（转 16 位 · 60 s 超时重试 2 次 · 先落盘）续跑，推算约 25 min
- 2026-11-02 ears 收尾：PR #48；E2 按人「可以」记 D66；E6 登记 4-11
- 2026-11-02 ears ①② 完成：① `notes/I-why-scorers-pick-dpdfnet.md`（实测 12 段：停顿处背景 DPDFNet-2 −7.8 dB vs GTCRN −5.1 dB；GTCRN 人声音色近原声 0.6 dB；高频、吃字无差）② 2 道众人锚点题 build 20261102132015-ccd3，揭盲表已提交；已查无答案后复制到 `~/Desktop/20261102-vdn-crowd-anchor-listen/`。揭晓时要告诉人：第 1 题两边响度差约 9.5 dB；两题众人都选 Y 是随机分配。答卷 `answers-20261102132015-ccd3.json` 交回给 ears 放 results/
- 2026-11-02 ears 自审更正：「作者偏离大众」参照线抽样结构与作者答卷不同；换同构参照线后作者 0.40 vs 线 0.389 → 结论由「有证据」改为「边缘，不能说作者偏离」，decision 已改。①② 在做：① 12 段纯信号量 GTCRN vs DPDFNet-2（不跑模型）② 盲听用 URGENT 2026 配对打分集（CC BY 4.0），按行取 2 对，几 MB
- 2026-11-02 人新提（转 ears，优先于自审）：「我们到底用什么模型 / 为啥评分器选择的都是dfn 的模型，但我选择的是另外的 / 评分器用的这个模型的逻辑是啥 / 帮我找两个大众都弄过的，让我听一下」→ ① 评分器逻辑短文 + GTCRN vs DPDFNet-2 实测差别 ② 2 道大众已评分的盲听题
- 2026-11-02 benchsynth 收尾：PR #47（Closes #41）；第②段续跑与 LibriSpeech 6.6 GB 下载转 backlog；7 题登记为 4-9
- 2026-11-02 ears 第二段：作者 vs SCOREQ 一致率 0.375（48 对 · 9 屏，区间 0.14–0.64，事先定的线 0.516）；~~Distill-MOS 0.562；两台评分机器不一致~~（ears 更正：三台评分机器彼此一致 0.76–0.81，作者对三台都偏低 0.375 / 0.562 / 0.478；分歧集中在 GTCRN vs DPDFNet-2，作者 16 次里 13 次选 GTCRN，三台都排 DPDFNet-2 第一；英文 6 段两者各吃 7 词。作者与大众不同 vs 机器在这类片段不准，分不开，要靠 E2），结论强度低。名额转 judgeloop
- 2026-11-02 judgeloop：r1 / r2 / r5 补完（各经怀疑派核对）；decision.md 与 exp011 设计已写（`docs/research/018_ondevice-judge/decision.md` · `docs/experiments/exp011-ondevice-loop/README.md`）；申请名额跑 exp011 第 1–3 步
- 2026-11-02 benchsynth 第①段完成（4 系统 × 348 段，838 s，0 错误）：阶梯 12 → 15 系统；交互一致性结论不变——SNR / 噪声 / 邻座干扰三轴两套生成器一致（多数 r 0.5–0.9，p ≤ 0.025），混响轴不一致（r −0.07–0.61，p ≥ 0.13）；新发现 DNSMOS SIG 在邻座干扰轴 r 0.04；已答 judgeloop 三问。名额转 ears
- 2026-11-02 ears 第 3 步完成：017 待定题 7 → 2（5 题被 D58–D62 答掉，已划并写依据）；剩 E2「每轮盲听多听 4–6 道大众已评题，多约 2–3 分钟」· E6「用人的 GitHub 账号向上游报两处数据错误」，默认都不做，收尾时并入待拍板清单；与 D62 冲突 5 处已改；等名额跑第二段
- engine workflow 已起（7 代理）：Core ML · BNNS Graph（macOS 15+ 实时音频 CPU 推理，号称零分配）· MLX · 纯 Rust（candle / burn / tract / Accelerate / Metal）· 公开实测 · 五类模型盘点 + 1 核实员；自写 GTCRN Rust 先行
- judgeloop workflow 已起（7 代理）：R1 评分模型小型化 · R2 评分当奖励 / 在线调参先例 · R3 声音→效果参数与助听器在线偏好学习 · R4 本机微调风险与护栏 · R5 本机盘点 + 2 怀疑派
- benchsynth 自审改结论：S7「自身稳」被打掉（错配格 τ 也 0.82，无区分力）→ 改交互一致性 S7b：SNR / 噪声 / SIR 轴 A/B 一致（r 0.5–0.9，p ≤ 0.04），混响轴不一致；S8「反向」降为「判不了」；红队 P0：exp008 素材与 exp006 训练段重叠，项目模型上阶梯前要换素材池；D51 合成好坏配对 P1–P7 已写；第二轮 RNNoise / WebRTC 出音频，torch 组在跑（负载 34）；engine 给 exp010、judgeloop 给 exp011
- 人定 D52（评分模型放到用户电脑上，调节模型取代场景查表，本机微调）· D53（推理必须 Core ML / MLX 或自写 Rust，推翻 009）→ 派 judgeloop（018 #44）· engine（019 #45）
- ears exp009 第一段：CHiME-7 32 人单人 vs 其余 7 人一致率中位 0.79；DNSMOS vs 单人 0.45；作者的 0.48 说明不了偏好特殊；SCOREQ 可真检验「作者 vs 大众」
- prefs 收尾验收过（自测 18/18、无绝对路径、无音频）→ PR #43；偏好 K1–K9 均低 / 很低置信；⚠️ `exp006-scene-sim/unblind.py` 全同检验题撞名 bug（选任一槽都判通过）——exp006 答卷到了以 `human-prefs/build_dataset.py` 为准或先修；待拍板 4-7 / 4-8 已并入
- 人定 D51：评委不按作者微调，只校准作者 vs 大众听感；再用更多合成数据告诉模型什么好 → 已转 ears / benchsynth
- ears 补检索已派（人追问更多人耳数据）：CPC1/2/3 听写 · DNS5 WAcc 逐条 · SSI/AEC 逐条 P.835/P.804 · speecheval/speechjudge → notes/H-extra-sources.md
- prefs 恢复：偏好数据集 29 屏 / 219 对、eval 任务 20 个已完成；发现 ① exp005 c06 / c08「激进」与「只有 GTCRN」逐字节相同，c08 开会那 1 票随机、不算数 ② exp006 盲听页 12 屏中 10 屏「路由开」=「路由关」同文件，路由效果只 3 屏可测
- 巡检：benchsynth、prefs 因电脑休眠中断（API Error），已发消息让其从现状页续做；ears 调研 7/8 完成，D 笔记：免调开源音频 LLM 在噪声维与人相关≈0，闭源成对 70–74% 但为云端
- ears workflow 已起（8 代理）：A 通话类人评集 · B 增强语音人评集（逐听众评分？）· C 无参考预测器与人相关性 · D 音频 LLM 评委 · E 单人耳朵增效 · F 个体 vs 大众偏差 + 现场最少人数 · G 其他 + 1 完整性批评；之后做 exp009
- 人（2026-10-31）：「如果只有我一个人的话，我觉得肯定不够……我们必须做到这样」→ 派 ears（017）
- 人定（2026-10-31）：Hush arm64 预编译 dylib 允许（只作对照）· torch 现在就装（人选，非 AI 建议的「等第一轮」）
- benchsynth exp008 第一轮（12 系统 + oracle，348 段，6287 s，0 错）：生成器 A/B 排名一致 τ 中位 0.79–0.85（SI-SDR 0.55）→ 合成格自身稳；合成格预测 exp003 人耳配对一致率 0.25–0.38（48 对、3 系统，功效低），直接在 exp003 片段上 0.48–0.56 → 预测人耳尚无证据、可能反向
- benchsynth 系统阶梯：不装新环境可凑 16 个（5 个族）；名额给第一轮 12 个 + 理想掩码；批准 cargo 小 crate（nnnoiseless / WebRTC NS）与 OpenNC v1、FE VCTK ONNX 小下载；Hush 预编译 dylib、装 torch（约 0.5–1 GB，换架构独立的 FRCRN / MossFormer 等）待人定
- benchsynth exp008 数据侧（build 20261031-102406-0c67，348 段，A/B 两生成器）：可复现 60/60 · 可控 12/12 · 三轨残差 −149 dB 全过；统计对齐：exp006 合成杯碟不过（LTAS 距离 10.4 dB，线 5.3）· 合成音乐不过（9.0，线 2.5）· babble 临界；稳态噪声无真实参照只到 D0；两坑进标准（float wav 头带时间戳→用样本哈希；电平须在设备链后定，否则 SNR 偏 6.3 dB）
- 人定（2026-10-31，原话「可以多弄几个来对比」）：exp008 系统阶梯扩到 ≥ 12 个，独立模型为主；非因果 / 大模型可当对照，不进产品；已转 benchsynth
- benchsynth：MVP 实验编号给 exp008（`docs/experiments/exp008-bench-validity/`）；约束：vdn-eval 任务集编译进去、只有 3 个系统 → 排名效度要 ≥ 8 个系统（8 个时 τ ≥ 0.57 才显著）；MVP 先 Python 数据侧，`--suite` + 系统阶梯写成给实现线的建议
- benchsynth：四条诊断核实成立；新发现：所有带人耳答卷的片段都是合成（exp003 c01–c03 是 URGENT 2026 现成加法混合，其余与 exp005 全是本地合成），exp007 QA「真实片段」也是这 11 段 → 真实锚为零，效度只能先到「合成 vs 人耳」；workflow wf_4b3f7b2d-afd 已起：6 路调研（URGENT · DNS/P.835 · VB-DEMAND 批评 · 效度方法 · 倒推先例 · 因素自然分布）× 每路 1 怀疑派 = 12 代理
- align 全量：fmt / clippy 过；test debug 73 · release 71 全过；真权重冒烟（GTCRN · FE-M）debug / release 过；tidy / check-deps 过
- align 延迟账改逐项硬加：按 009 目标 IO 256 帧 = 47.00 ms（超 D32 2 ms，测试里钉成已知缺口）；提议 IO 96 帧（两模型 hop 公约数）= 43.67 ms → 待人拍板（代价：回调约 2 ms 一次的 CPU 开销、掉帧风险、蓝牙能否支持）
- 010 ondevice：最值得照搬 ReSound Learning VC（每场景一个偏移量 + 滑动平均 + 停手才算同意 + 不一致降学习率）；接口需求 13 条已给 align；要另开实验：powermetrics 耗电、一周空闲窗口计数；⚠️ 一路检索子代理违规跑了一行只读 python3 -c（已自报）
- ✅ evalimpl 真模型确认：GTCRN 上纯噪声停顿门控误开 noise_open 0.99；根因 `src/dsp/src/envelope.rs:91-97` + `src/engine/src/engine.rs:355`；已写成回归任务 R17（xfail，留给修复线）；任务 schema `docs/experiments/exp007-eval-suite/task-schema.md`
- evalimpl 首轮：CI 层 16 条，ref 回归集 pass@3 13/16、pass^3 12/16，能力集 0/10（设计如此）；5 探针全拿低分（P02 / P05 证明 V-NR 单独可被刷）；定标 0 条 ≥ L1（exp003 48 对，最好 Δ(del+sub) 一致率 0.64 [0.41, 0.84]，DNSMOS OVRL 0.48≈抛硬币）；整套 CI 层 35 s；⚠️ 发现：纯噪声停顿里 engine 门控约 50% 时间开着、混回 −6 dB 原声 → 停顿只压约 5 dB（推断是 exp005「都没降噪」的引擎层原因），真模型验证中
- scene 重跑（AGC τ 4 s）修音链开 vs 关（GTCRN，244 段胜负）：音量起伏 143:97 · 音乐噪声 186:57 · 背景忽有忽无 180:62 · 发闷 163:34；代价 DNSMOS BAK 40:204、OVRL 2.42 → 2.32、ESTOI 0.732 → 0.726；路由开 DNSMOS 61:18 但删除率 2.4% → 4.5%、FE-M 音乐段背景忽有忽无 +10 dB；盲听页生成中
- scene 第一轮打分（244 段，ASR 92 段）：修音链对数峰度比 1.74 → 1.02（188:55）、背景忽有忽无 9.2 → 6.8 dB（198:43）、发闷（142:56）；AGC 让电平更起伏（96:146）→ 时间常数 0.6 s 改 4 s（120 段对比 4 s 最平），整批重跑中；路由开 DNSMOS 更高（61:18）但删除率 2.4% → 4.5%，交人耳
- scene 4 版推理完（244 段，修音链约 0.05% 个核）；自审修 P0 1 + P1 3（底噪跟踪开头静音卡死 · 平滑方向反 · 时域 AGC 不工作 · 手动「会议」不生效），+5 回归测试共 15 过
- p2 build 7448 作废：人耳「所有的都没降噪」（与数据一致：GTCRN 只压邻座 0.6–5.6 dB、混回 −6 dB 原声、下限 −12 dB），反馈已提交 results/human-feedback.md；下一版四候选
- p2 段②：fbank 对拍最大差 1.4e-4、声纹余弦 1.000000；8 段锁定 8/8 都锁对主人（含「开头别人先说 25 s / 45 s」），锁定后主人独白 0 次判成别人；⚠️ 个性化只比不个性化多压邻座约 0.5–3 dB——门控要等 1.5 s 声纹窗确认，邻座每段 3–8 s，大半时间门开着
- p2 段①：vdn-speaker 13 测试过（含实时不分配断言，hop 256 / 160），clippy / fmt 过；段②进行中
- align：vdn-types（零依赖，模型接口 + 感知 / 策略 / 场景参数表 / 记忆 / 决策日志 / 延迟账，40 单测）；008 P1 五项完成；xtask 放 src/xtask/（避开铁律 10）；已要求删 `.cargo/config.toml`（新顶层目录，铁律 10），改写全命令
- multitalker ②（待自审核实）：MacBook 内置三麦对第三方只给 1 路、已被系统波束成形（本机 system_profiler 1ch/48k），AirPods 单声道 → 内置麦上自己做波束成形走不通，降为「外接多麦」实验线；语音突显只对开了 VPIO 的 app 生效、需用户手动选——可考虑用 VPIO 采集让系统先突显，VPIO 附加延迟与能否关其 AGC / 降噪待实验
- scene 滞回已修：已生效准确率（held-out，不含开机头 1 s）噪音大类 87% · 用户层 93%（5 s 后 95%）；换场景中位 3.7 s 生效、错切 0.88 次 / 分钟；参数 EMA 0.5 s / 确认 1 s / 置信 0.4 / 停留 3 s（已发 align）；算力约 0.07% 个核；「多人会议」只留手动占位，自动识别列待人拍板
- scene：exp006 模拟 856 段 / 2.6 h；特征 + 判断合计约 0.06% 个核；分类器（held-out 逐窗）细场景 73% · 用户层 85% · 蓝牙检出 93% 误报 1.3%；滞回「第一判即生效」有 bug（已生效准确率 41%）修复中。名额规则补充：单 crate 增量构建 + 秒级特征提取不占名额，推理 / 全量 / 超 1 分钟满载仍要申请
- 第四批 20261031-b4（人原话见 `_tmp/20261031-b4/common.md`；硬约束：延迟账 ≤ 45 ms · 察觉不到占用 · 无云端 · 不同线不改同一批文件）：align · p2 · scene · ondevice 已起；人追问「一大堆人」后追加 multitalker（011）；人要求「所有效果都要有工业级的 rubrics 和 eval」后追加 evalstd（012）；人提出「别人做不好的才做 · RL 环境分场景训模型」（D42 · D43）后追加 rlenv（013）；人要真实数据集后追加 datasets（014）；人问「verifier 开始写了吗」并指定参考 Anthropic《Demystifying evals for AI agents》后追加 evalimpl；大总管分支 `chore/coord-20261031-b4`
- 009 rusteco：进程内依赖 ort · realfft · rubato · rtrb · triple_buffer · biquad · earshot · hound；最值得学 voice-strip（Rust HAL 虚拟麦 + 共享内存环）；⚠️ 默认参数延迟账约 56 ms 超 D32，重采样与 IO 缓冲必须调参
- 008 rustarch 实测（RTSan）：ort 跑 GTCRN 稳态每帧约 1550 次 malloc、约 380 对 mutex——推理不能进 IO 回调线程，架构分档（IO 硬实时 / 推理软实时 + 截止时间送原声）；p1 的「0 次分配」只计 Rust 侧，exp004 README 需补注
- ⚠️ rustarch 的 Workflow 子代理未申请名额就构建运行了小探针（scratchpad，未动仓库），已主动交代；规则：起 Workflow 时提示里写死「不许构建，实测先申请」
- P1（p1 报，待抽查）：Rust 对 Python 对拍 GTCRN 最大误差 4.5e-7（SNR ≥124 dB）、FastEnhancer-M 逐样本相同；单线程每帧 p99.9/max GTCRN 1.20/1.32 ms · FE-M 1.02/1.20 ms（与 Python 持平）；GTCRN 推理每帧 0 次分配，⚠️ FE-M 7 次（ort 内部）；故障注入 4 类全接住；~~快开慢关 96–99% 帧判有声~~ 自审 P0（底噪钉 −120 dB）已修，但有声帧仍 96.0% / 94.6%——主因是只靠能量 + 逐帧最小值分不开停顿与说话（模型残噪逐帧起伏 10–25 dB）；建议 P1 默认关掉快开慢关，等 P2 用真 VAD / 声纹；交替 3 轮计时 GTCRN max 0.89–0.93 ms · FE-M 0.78–0.93 ms；接缝 48 点无咔声
- 第三批 20261030-b3 **全部收尾**：PR #13（P1）#14（009）#15（008）已合并
- 第三批 20261030-b3（人原话见 `_tmp/20261030-b3/common.md`）：p1 · rustarch · rusteco 已起；大总管分支 `chore/coord-20261030-b3`（含技术方案 003）
- 第二批 20261030-b2 **全部收尾**：PR #5 #6 #7 #8 已合并；人定 D32 延迟 ≤ 45 ms · D33 主模型 GTCRN、FastEnhancer-M 备选 · D34 个性化前移
- 第二批追加 sota（006）、rubric（007）：人原话见 `_tmp/20261030-b2/sota.md`、`rubric.md`「人的原话」
- 第二批 20261030-b2（人原话「好可以的」）：pse must-know 已起草，workflow 批准约 12 代理（原计划 18，怀疑派合并）· abtest 素材定 12 段（casino 3 + LibriSpeech 合成 7 + 中文 2）；批准下载 whisper large-v3-turbo 1.6 GB 到 ~/vdn-data/models/（超 500 MB 线，大总管批：吃字率是 D01 关键旁证）
- 21:20 model：完成，大总管验收通过，窗口已关
- 21:05 pipeline：完成，大总管验收通过，窗口已关
- 21:12 evaltool：完成，大总管验收通过，窗口已关

## 发现

- 17:35 首派失败：spawn-worker.sh 不识别新版信任提示 → 超时退出，后两窗未开；已修脚本 BLOCK_RE（人定 2026-10-29）
- exp001 重跑（M5 · ORT 1.31.1 单线程 · 真实带噪语音 · 真 state · 0 NaN · 含 STFT/iSTFT）p99.9/max ms：baseline 0.37/0.56 · dpdfnet2 0.84/0.89 · dpdfnet4 1.32/1.40 · dpdfnet8 2.26/2.52 · 2_48k 1.18/1.25 · 8_48k 3.47/3.99 · GTCRN 0.48/0.62；全部在 5 ms 线内，2 ms 线只 dpdfnet8 两版超；与首跑基本一致 → docs/experiments/exp001-model-frame-time/（大总管抽查：state 按元数据初始化 bench.py:51-53、逐帧 isfinite 检查 :109、合计 max 为两项 max 相加属保守上限、旧版见 89bf562，验收通过）
- evaltool 收尾补充：回归门禁两基线（对原声直通用绝对判据；对上一版用相对容差 + 配对 bootstrap）；吃字率任一家 ASR 报警即拦；SCOREQ 在 URGENT 2024 逐句相关 .79、真实录音 .75（已核原表），走 ONNX 不需 PyTorch
- evaltool 取舍：每把尺子「主指标 + 交叉指标」、分 CI 层 / 本机层；吃字 = whisper.cpp 删除率（中文加 SenseVoice 第二意见）；自然整体 = SCOREQ + UTMOS（DNSMOS 降为冒烟）；NISQA 权重 NC-SA 只作用户自装；PESQ 不进仓；附加延迟现成工具全不覆盖，要自写
- model 发现：DPDFNet 流式输出落后输入 4 帧（mask 2 + DF 2），前瞻 40 ms；分三列：窗长+前瞻 60 ms · DNS 口径（窗长+步长+前瞻）70 ms · 端到端推算约 65–70+ ms（DNS 定义已对 PDF 原文核实）
- exp003 新 build 20261030110755-f8c3（DPDFNet-2 · GTCRN · FastEnhancer-M；FastEnhancer-M 最坏一帧 1.15 ms、端到端约 38–42 ms）：对照表已提交（8d71693、f2cff86），已复制到人桌面 `~/Desktop/20261030-vdn-ab-listen/`
- exp003 build f8c3 客观分（人听完前**不转述**）：OVRL FastEnhancer-M 2.81 ≈ DPDFNet-2 2.75 > GTCRN 2.45；ESTOI DPDFNet-2 0.63 > 两者 0.59；删除率 GTCRN 4.3 · DPDFNet-2 4.6 · FastEnhancer 6.1（原声 3.2），去掉 c01–c03 后 0.9 / 3.1 / 4.8；替换率 FastEnhancer 30.1 最高；Qwen 84/84 两次一致
- 006 sota 待转 pse 线（已收尾，留给 005 后续）：arXiv 2610.35272 开源因果主讲人隔离器（Krisp 基准 WER 5.74% 对 Krisp 5.63%，权重许可 other）；FVAD / EEND-SAA 无注册前景说话人检测，可补门控「开头别人先说」
- 007 rubric：`specs/rubric/denoise.md`（406 行）+ 筛选表；现只能比「轻快」（GTCRN 22/25 > DPDFNet-2 16/25），清楚、自然等人耳；⚠️ dryrun 里对具体模型的判断**人听完 AB 前不转述**
- exp003 两模型轮（abtest 报，待抽查）：DNSMOS OVRL DPDFNet-2 2.75 vs GTCRN 2.44（9/12 段赢）· ESTOI 0.63/0.59 · SI-SDR 6.6/3.7 dB；⚠️ 删除率 4.6% / 4.3% 都高于原声 3.2%（踩「从不吃字」），已要求逐段列被删词；Qwen3-ASR 两次转写 48/48 逐字一致；页面 ../noise_canceling-exp003/_tmp/20261030-exp003/index.html
- 005 pse：VoxLock（Apache-2.0、因果、ONNX、自动注册）是唯一现成个性化开源模型，Xeon 单线程算力是预算 3–5 倍 → 并进 exp003 实测 + 进 AB 页（大总管定，issue #2 已注）
- pipeline 结论：开发期 cpal 双流写 BlackHole + rubato 按水位补漂移；最终自写极简 C 回环插件，推理永不进插件；不用共享内存 / DriverKit
- pipeline 转交：结论进 vault/truth/（等人拍板后由大总管做）；推理预算 → 已转 model；旁路交叉淡化时长怎么评 → 已转 evaltool
- pipeline 核实：第三方 HAL 插件由独立 helper 进程加载、不在 coreaudiod 里（开机日志实测）→ 设计稿「崩了整机没声音」前提过时；开源先例断供都送静音，违背「从不吃字」；异步推理线程应自建 work interval；本机缺 meson
- exp002（M5 CPU）：DNSMOS 每段约 10 s 音频打分约 0.05 s，PESQ/STOI 各约 0.05 s——评测几乎零成本；坑：DNS 仓 dnsmos_local.py:53 与 librosa≥0.10 不兼容，非 16 kHz 输入报错，需先自行重采样（smoke.py:80-86）→ docs/experiments/exp002-eval-smoke/（大总管已抽查：clean 自检 PESQ 4.64 / STOI 1.000，验收通过）
- 交代里大总管名 5-app-89 失效，现为 noise-canceling-69，批次文件已改

## 待定清单

**已移到唯一清单 `state/pending-decisions.md`**（2026-10-31，人要求「要问我的问题单独放在一个地方」）。本账本不再列题。

- [ ] 待开实验（011）：① VPIO / 语音突显 + 4 声道 + 蓝牙麦延迟（随 dev-4，P0）② babble 人数×SNR 曲线（dev-3）③ 近 / 远特征 AUC ④ 会议室识别回归 ⑤ 商业对照；提醒 dev-4：别的进程在内置麦开 VPIO 时 HAL 读到的电平骤降
- [ ] 规约跟进（下一批接入线）：`specs/rust/architecture.md` §2.1 / §4 补 vdn-speaker（B 档）、vdn-speaker-lab、vdn-scene、vdn-polish；speaker-lab tier；CI 补 `--features onnx`；ORT 一个进程只许一个 Environment
- [ ] 008 给 P1 后续改动第 5 项（exp004 README 补注「0 次分配只计 Rust 侧」）是否已由 align 完成——下一批核对

> 2026-11-13 14:xx 删除（人批，选择题两题都选「删」）：`~/vdn-data` 已解压的压缩包（demand 10 个 zip · rir 3 个 · librispeech tar，删前逐个核对成员都在解压目录）· `_tmp` 三个 venv（exp008-torch · exp010 · exp010-ct）· `_tmp/030` 混回旧产物（dfn3 · gtcrn · gtcrn-h · gtcrn-raw · check-* · smoke-* · mixretest 两轮 · sweep-*），保留 natural 在用的 `gtcrn-h-raw` 与 `scenes-safety-off*.json`。系统盘剩余 69 → 103 GB。清单 `docs/research/032_real-meeting-eval/storage-inventory.md`（realmtg 分支）。
> 2026-11-13 删除（人批）：`~/vdn-data/real-meeting/alimeeting/Eval_Ali.tar.gz` 3.4 GB（realmtg 核过 66 文件与解压目录一致）。人批 `uv cache prune`（只清没在用的），首次被 realmtg 运行中的 uv 锁住 300 s 超时，未用 --force，待 realmtg 归还名额后再跑。
> 2026-11-13 约 14:0x 意外：人另开的全机深度清理会话 noise-canceling-19 删了全盘 target/ 与 .venv（含本项目主目录 + realmtg + natural 三处 target），realmtg 的 ICSI 打分在 50/72 段崩（50 段结果已落盘）。已请 19 不再碰 noise_canceling* 与 ~/vdn-data。名额给 realmtg 重编 + 正式 199 段（约 2 h）；natural 排队。uv prune 暂不做（19 在做 uv cache clean）。
> 2026-11-13 14:3x 续：全机清理会话 14:13 还删了主目录 `_tmp/` 的 exp016 · exp013 · 20261031-exp006 · exp008 · 20261031-exp005 · exp009-venv（清点里多数标「留」）；全是合成数据，可按仓内脚本 + 种子 + hashes 重建。另：我删 `_tmp/030/gtcrn-h` 与 mixretest 时漏查 natural 拿它们作对照组。exp013 已派子代理按原种子重建并逐文件核哈希；对照组由 natural 重生成；exp005（QA 层）· exp006 · exp008 · exp016 等用到时再重建（记 backlog）。
> 2026-11-13 uv cache prune 搁置：锁被常驻 uvx mcp-server-linkedin 占着，不用 --force；人退出 LinkedIn 工具后再清。清理会话 noise-canceling-19 确认删除清单并承诺不再碰 noise_canceling* 与 ~/vdn-data。
> 2026-11-13 exp013 重建完成：原 build id 20261103230756-17f5，子代理 53 s 生成，大总管复核 shasum 4540/4540 一致，测试 68 过；名额并行特许给 natural（-j ≤ 4）。
- 2026-11-13 删 _tmp/exp023/20261113-full1（4.2 GB，被 full2 替代，人同意）
- 2026-11-13 D95：后处理人耳分不出，exp023 盲听作废；已通知 natural 改用 exp024 成绩单选
- 2026-11-13 natural 申请名额：批冒烟 3 段并行（限 15 min，不拿 heavy.lock）；正式跑先用 80 段子集，等 realmtg 交回名额；结果相当就选不混回，不补全量；去舒适噪声两组不做。natural 自报未申请就跑了一次 cargo test（约 1 min），已记
- 2026-11-13 派子代理核实网络会议 / 通话真实录音数据集（DNS 盲测真实录音、AEC 近端单讲），只读网页，结果在 scratchpad
- 2026-11-13 21:40 natural 冒烟完、名额已还：每条约 24 s（realmtg 约 62 s/条，差异待查）；80 段正式跑报约 1.5 h，排在 realmtg 之后；评分指纹一致 c91c80bdb0ae4696
- 2026-11-16 名额 → trainer：cargo build --release parity_rs（限 15 min）；trainer 报模型变体 A/B 12 测试过，参数量 23,669 可训练 + 24,576 ERB 固定 = 48,245
- 2026-11-16 trainer 归还名额（25 s，Cargo.lock 已提交）；名额 → evalcmp：scorecard 单测 + vdn-schema 导出 + 3 个集成测试（冷编译，限 25 min）
- 2026-11-16 evalcmp 归还名额：scorecard 单测 65/65 · schema +7 −0 与正本一致 · 集成测试 12+11+5+2 全过（自报，验收时大总管复跑）
- 2026-11-16 trainer 自报未申请名额跑单批过拟合探测（CPU 136 s，墙钟 56 min：电池 + 降频），已结束无残留；已记、以后先申请 + caffeinate + 记电源。读数：起点单批损失 10.19→0.95（150 步）、随机初始化 38.07→4.84；原检查点复现官方 enh.wav 最大差 1 个量化步；45 条测试过（自报）
- 2026-11-24 大总管（重启后接 e1）名额 → trainer：CPU 小样冒烟 smoke.py --config configs/smoke-cpu.yaml（限 10 min，电池、负载约 21，只冒烟不计时）
- 2026-11-24 trainer 归还名额：CPU 小样冒烟三项过（初始损失 4.388 · 单批过拟合 7.64→−0.08 · 原检查点最大差 3.05e-5 = 1 量化步），墙钟 209 s，无残留；报告 trainer/smoke_reports/（自报，验收时复跑）
- 2026-11-24 名额 → trainer：新判据 CPU 小样冒烟重跑（限 10 min）；trainer codex 10 轮停（第 9 轮起故障注入类看门狗记 P2，人未参与，大总管定），待开 issue T-1 T-2
- 2026-11-24 trainer 还名额：新判据冒烟第一次没过（过拟合下限 −10.04 被官方分母下限顶住、到不了），改下限为「目标 + 40 dB 白噪声」（−0.41）后三件过；事后改判据，大总管认可，要求补报过拟合后 SI-SNR
- 2026-11-24 大总管验收 trainer：本机重跑 pytest 119 passed / 4 skipped（73 s，电池 24%）；文件最大 579 行；issue #159 #160 已开；PR 排在 evalcmp → cloudrun → traindata 之后
- 2026-11-25 00:30Z cloudrun：第一批 21 包 18.15 GB + E3 3 文件下完、哈希核对过；CPU 机已删，0 台在跑；累计估 1.15 美元；网络盘 150 GB 保留（约 10.5 美元/月，现用 33 GB）。E3 第 8 次重试才成，traindata 待加长间隔。下一步 cloudrun 自审 + codex → PR #158。
- 2026-11-25 00:45Z 大总管放行：cloudrun 开一台 CPU 机（上限 3 h / 1 美元），先跑 traindata split→shard→register，再在 evalcmp 合并后跑 exp013 新 build（480 段带早期回声参考，音频留网络盘）；builds 小文件由 evalcmp 提交。上云出 build 是大总管定的技术题。
- 2026-11-25 00:50Z evalcmp：功能与测试已完成（scorecard 68/68、exp013 Python 77 条、clippy、tidy 全过，自报），codex 第 1 轮在跑；发 1 个重活名额给 codex 修复后的 e2e 重跑；此前自行跑的 e2e 补记现状页、已认可。
- 2026-11-25 00:25Z cloudrun 开 CPU 机 8mnlr0uvh5pu4a（cpu3c 4 核，US-MO-1，挂 bzpbedqdsi，0.12 美元/h），最晚 03:30Z 自删；用 traindata 7b6ac21e 跑 inventory→split→shard→register→pack。
- 2026-11-25 大总管定（人未参与）：exp013 新 build 本机出一份（约 30 s CPU，音频进 _tmp，小文件进 builds/<id>/）+ 云上从同一批素材再出一份交叉核对；cloudrun 从本机上传 exp013 素材约 3.3 GB（含 exp013 版 DEMAND，云上 16 kHz 版不同）到网络盘新目录；验收 material_index.sha256 一致、files=1994。改掉此前「只在云上出」。
- 2026-11-25 00:42Z 人在 history 会话批准腾硬盘：主仓 _tmp/ 下 11-24 前的目录全删（含 exp002-venv、exp013 旧 build 音频、scorecard/）。处理：evalcmp 重建 venv 并冻结依赖、按仓内清单重出旧 build 核哈希；旧成绩单以仓内为准，clips.jsonl 等云上基线重生成。
- 2026-11-25 01:15Z 本机 tmux 会话 vdn 消失，四个手下全部退出（原因未查明）。云上：traindata split 失败 rc=1（OpenSLR28 RWCP_type4_rir_000l.wav 不在任何 rir_list，查不到房间号，切分拒绝按文件切），素材上传中断在 650 MB；机器空转，大总管取回 split.log/prod.log 到 _tmp/20261125-cloudrun-shard/ 后删机 8mnlr0uvh5pu4a，账上 0 台，累计估 1.26 美元。大总管亲手重跑 evalcmp：exp013 Python 81/81、tidy、vdn-eval 单元 171 与集成测试全过（spectrum_golden 之后被中断未跑完）。
- 2026-11-25 01:29Z cloudrun 开 CPU 机 e49nwj60n7hfpg（最晚 04:34Z 删），跑 traindata 8b4194d3 六步 + 续传 exp013 素材。cloudrun codex 第 5 轮 3 条新类 P1 已修（跨进程账本锁、put/get 先核后替换、job-start 同步准备），83 条测试过；issue #163–#167；大总管要求再跑到连续两轮无 P0/P1。PR #162（evalcmp）已开，CI 等待中。
- 2026-11-25 02:00Z 合并 PR #168（url 2.5.9，RUSTSEC-2026-0592，大总管自改锁文件）与 PR #162（evalcmp，Closes #155，合并提交 83280aa0）；远端分支已删。evalcmp 留窗待核云上 build。
- 2026-11-25 02:40Z traindata 六步全过（split 1346 s · shard 1212 s 15 GB · register build 49349c158a4defdc），产物已核、进仓。云上 exp013 build aa9f 与本机 6323 非逐位一致（1086 处，最大差约 4e-13，跨平台浮点）。大总管定（人未参与）：云上评测也用 6323 音频（上传约 3.7 GB 到 /workspace/exp013-builds/），aa9f 只作跨平台可复现证据；取 5 段 wav 比，逐样本最大差 ≤1e-9 判等价。
- 2026-11-25 PR #170 合并（exp013 云上 build aa9f 跨平台交叉核对，容差第 3 版：4 × 峰值最小单位 + 差信号 ≥120 dB；10 段 97 轨过，大总管亲手重跑）。evalcmp 线可关。
- 2026-11-25 03:40Z evalcmp 基线 README 写完（分支 exp/025-baseline-scorecard，codex 第 1 轮中）。大总管定（人未参与）：基线成绩单全在本机跑（A；识别服务 42model 只有 macOS 版，云上省不了本机时间），首个约 2.6 h、之后每个约 1.6 h，6 个合计约 10.6 h，费用 0。发现：按「GTCRN 自己多弱」排的前 4 场景与临时选的四个只重合 1 个（车站）；gap.py 出弱项表 + 提升空间表两种，等不回混基线出数后交人定加训场景。
- 2026-11-25 03:55Z PR #172 合并（cloudrun，Closes #158）。put-secret 等新提交另开 PR。
- 2026-11-25 04:10Z PR #177 合并（traindata，Closes #156）。残余 P2 #174–#176。
- 2026-11-25 04:17Z cloudrun 开 CPU 机 ciuc12isly6w84（自删 1 h，最晚 05:22Z），用 main 86698924 跑 setup → register → pack。
- 2026-11-25 04:30Z cloudrun register+pack 完成：新 build f032a75eedad80d6，交集检查过；机器 ciuc12isly6w84 已删，0 台；累计 1.55 美元。
- 2026-11-25 04:45Z PR #178 合并（put-secret）。PR #179（trainer）、#181（基线+识别上云）、#182（register2）CI 中。
- 2026-11-25 PR #179 合并（trainer，Closes #157）。开训前四条线全部合进 main。
- 2026-11-25 04:45Z PR #181（基线 + 识别上云）与 #182（register2，现行 build f032a75e）合并。
- 2026-11-25 04:42Z cloudrun 开 CPU 机 5f62454se0t6hs（自删 6 h，最晚 10:47Z），main 73631939 跑基线成绩单：put-secret 假值冒烟 → 真密钥 → 5 段冒烟 → 等放行跑 480 段。识别账本复制上云接着记，本机冻结直至取回合并。
- 2026-11-25 trainer H100 冒烟方案 codex 3 轮过（第 2、3 轮无 P0/P1）；大总管重跑 148 过 2 跳过；推送 exp/025-h100-smoke 901a9f46。乙段 H100 上限 1.5 h / 7 美元。
- 2026-11-25 05:10Z cloudrun 新 CPU 镜像 rust:1.99.1-trixie 冒烟：python3 3.13.5 / glibc 2.41 在、机器内自删过（试验机 f77s3d58riy6p1，0.005 美元）。主机器 e5sjgks999cqbf 开机（最晚 11:15Z 删），接 put-secret 假值 → 编译 vdn-eval → 甲段 d2477f63。
- 2026-11-25 PR #183 合并（识别账本加闸：缺失拒发 · 显式新建 · 封存 · VDN_ASR_LEDGER）。
- 2026-11-25 05:40Z 新镜像四样冒烟过；甲段（d2477f63）122 过 1 跳过；CPU 参照 hybrid 3.9733（build f032a75e，2000 段）。放行：基线 5 段冒烟（同机）+ H100 乙段（H≥1 h、最坏 ≤7 美元即开）。累计约 1.64 美元。
- 2026-11-25 05:24Z H100 乙段开机 l4ch9o7sv13psu（4.39 美元/h，H=1.5 h，最坏 6.95 美元，最晚 06:59Z 删）；CPU 机基线 5 段冒烟同时跑。累计约 1.65 美元。
- 2026-11-25 05:35Z 基线 5 段冒烟过（每段约 30 s，识别 30 次 0.0027 美元，评分模型有值；识别不一致率 4/15=27%，交 evalcmp 查）。放行 480 段整套，推算约 4 h，约 09:35Z 完。PR #184（setup_uv）已开。
- 2026-11-25 05:30Z H100 乙段第 1 步冒烟不过：overfit 只降到离下限 14.4%（3.341→2.381，SI-SNR 8.66→12.18 dB），init/reproduce/known_dev 过。已删机 l4ch9o7sv13psu（约 0.41 美元），累计 2.07 美元。交 trainer 先本机复现、查判据，改判据须大总管定。
- 2026-11-25 人定「改 hook」：auto-commit.sh 只在本项目仓库（含 worktree）里提交，按公共 git 目录判；自测 4 条归属用例过，gtcrn 克隆实测不提交。
- 2026-11-25 18:45Z 本机睡眠约 10 h。基线 480 段 08:13Z 跑完（云上约 2.7 h），机器到时自删；识别中途停发：账本 calls 1170、review「费用未知，curl 超时」。OpenRouter 实测本密钥今日用量 1.104 美元 vs 账本约 0.105 美元（约 10 倍），交 evalcmp 只读查。cloudrun 开 1 h 机取回结果。RunPod 累计约 3.07–3.22 美元。
- 2026-11-25 19:30Z 过拟合排查（CPU 真数据）：走完下限距离 14.4%，与 H100 一致 → H100 无问题；40 dB 下限 −3.31 低于 oracle −1.31，不可达；走完 oracle 距离 20.6%。机器 zq05j06wg96pxa 已删，约 0.08 美元，累计约 3.31 美元。判据改法待 trainer 报。
- 2026-11-25 20:00Z 判据第 3 版 CPU 核对不过：4 段走完 oracle 19.6%（门槛 50%），SI-SNR +2.52 dB（门槛 6）；其余三项过。机器已删，约 0.03 美元，累计约 3.34 美元。交 trainer 查学习曲线（到 2000 步）、梯度、学习率，不降门槛。
- 2026-11-25 PR #188（same_text）· #189（逐次记账 · clear_review · 跨平台对拍）合并，main 048ad638。trainer --overfit-probe 21e2e5b7 交 cloudrun（1.5 h / 0.25 美元）；8 个 wav 留网络盘待人定。
- 2026-11-25 21:20Z overfit-probe 完成（4429 s，机器已删，约 0.15 美元，累计约 3.51 美元）：2000 步走完 oracle 30.7%（+3.87 dB），曲线变平；lr 3e-4/1e-3/3e-3 在 300 步为 20.2/22.2/23.2%；关旋钮帮助小（全关 23.0%）；数据侧正常（时延 0、无静音、无削波）；BN 22 层全评估模式（配置 bn: frozen，待 trainer 确认）。
- 2026-11-25 21:36Z PR #192 合并（成绩单分片 + asr-probe），main 4fb3d8cc。
- 2026-11-25 人定 D105：先出场景表、人定场景再正式训练。evalcmp 出第一版表（不含吃字）。
- 2026-11-25 人定 D106：先补训练噪声（缺池场景），再按差距表加训。派 traindata 调研 + 下载清单；loader 支持多个目标场景。
- 2026-11-25 21:51Z H100 乙段开机 ijfkm5fvi6xfp7（4.39 美元/h，H 1.5 h，最坏 6.95 美元，最晚 23:19Z 删）；第 0 步在 CPU 机 t7wneq6dc0l3lv 做完已删（0.006 美元）；第 1–3 步在跑。
- 2026-11-25 人定 D107：V-PUMPV 两个开关（traindata 干净输入旋钮 · trainer w_pump），默认关，消融。
- 2026-11-25 22:25Z H100 乙段第 1 步过（第 4 版判据，每步 0.126 s），第 2 步因镜像无 git 失败，机器已删（约 1.33 美元，累计约 4.86 美元）；放行重开从第 2 步起。人定 D108：只下 CochlScene 3 类，放不下扩到 200 GB。
- 2026-11-25 22:05Z H100 重开 htpp90buaagezi（4.39 美元/h，H 1.5 h，最晚 23:33Z 删）；新 rp.py preflight（装 git + 核提交号，失败删机，带测试）过；从第 2 步跑。
- 2026-11-25 PR #193 合并（#191 未知选项拒绝）。
- 2026-11-25 人批：云盘删可重建项（6 份旧仓库+venv 约 47 GB、两个上传分块 7 GB、.tgz），再扩到 200 GB，下 CochlScene。待办：共享 venv。
- 2026-11-25 22:40Z 云盘清理 128→80 GB（13/13 小文件核过才删）；rp.py volume-resize 扩到 200 GB（每月约 14 美元）；CochlScene 22:36Z 开下（gwgj2a97e1a92q）。H100 第 2、3 步过：speed-B 460 s、speed-A 282 s，dev-gate A/B 都过，续训逐值相同；第 4 步在跑。
- 2026-11-25 22:45Z H100 乙段全过：dev-gate B 3.9733→3.9050、A →3.9037；续训逐值相同；3 并发各 200 步约 234 s。机器 htpp90buaagezi 已删（约 2.62 美元），累计约 7.56 美元。正式训练按 D105/D106 待数据与场景。
- 2026-11-25 23:00Z trainer 自动保护核对：NaN 停（部分）、卡住超时（部分）有；猛涨停、最好检查点、太慢停没有 → 大总管批 feat/trainer-guards（阈值见 trainer 方案），正式训练前合入。
- 2026-11-25 PR #194 合并（trainer H100 冒烟 · 判据第 4 版 · 开训前检查）。
- 2026-11-25 钉温度探针：温度 0 钉不住（1/15 = 6.7% > 2%，45 次 0.0043 美元）→ 走 A（有分歧调第 3 次取多数）。CochlScene z01–z03 md5 对，盘 110 GB。
- 2026-11-26 00:10Z 新大总管接班（本窗口）：tmux 会话 vdn 已不在，四个手下全部退出；无未合并 PR。各 worktree 留有少量未提交改动：cloudrun（costs.tsv +2、交接页 +1）· evalcmp（fix/asr-probe-dedup，asr_vote.rs）· trainer（feat/trainer-guards，train.py）。云上仍有 1 台：CochlScene 下载机 gwgj2a97e1a92q（cpu3c，0.12 美元/h，机器内自删 04:11Z；本机看门狗进程已不在）。人定：之后写代码一律派 pi 手下，其他活照常。
- 2026-11-26 人更正：pi 由 Claude Code 手下派遣，大总管不直接派 pi；三层是 大总管 → Claude Code 手下 → pi（只写代码）。
- 2026-11-26 00:20Z 大总管 noise-canceling-c4 核对 CochlScene 下载机：3 类解压完 17629/17629（与 want.txt 一致，7z Everything is Ok），用 rp.py down 删机（约 0.25 美元）；云上 0 台，累计约 7.77 美元。
- 2026-11-26 00:25Z 重开 tmux vdn，四个手下用 claude --continue 接回：trainer-02 · evalcmp-77 · traindata-56 · cloudrun-39；交代 `_tmp/20261116-b19/msg-resume-*-20261126.txt` + 新规则 `common-pi-rule-20261126.md`（代码由手下派 pi 写，pi 单任务 ≤2 美元）。后台子代理在改 coordinator-dispatch 技能（pi 由手下派、只写代码）。
- 2026-11-26 00:40Z 回三个手下：evalcmp 场景表第一版收下不重出、第二版含吃字；trainer 开 guards issue；traindata 压缩包不删待人定（10-2）、这次不筛人声、目标场景待人定（10-1）。
- 2026-11-26 00:50Z cloudrun-39 报到：0 台、7.77 美元核对一致，未提交改动已提交 4a3ed933。大总管删 gwgj2a97e1a92q 前没取回容器盘日志 → z04 · z05 · .zip 的 md5 只剩间接证据；下次登记开机时顺手对 6 卷补跑 md5sum。规矩：删机前一律先取回日志。
- 2026-11-26 01:00Z CochlScene 6 个分卷已被下载脚本解压核对后自动删除（删机前目录实测无分卷）→ 待拍板 10-2 作废；不重下，接受间接证据（7z 逐文件 CRC + 17629/17629）。cloudrun 改脚本：删分卷前写 md5 小文件、删机前取回（派 pi）。
- 2026-11-26 01:10Z trainer 还名额：全套测试 221 过 · 2 跳过 · 0 失败（86 s，自报）；名额 → evalcmp（clippy · 全量测试 · fmt，约 4 min）。
- 2026-11-26 01:15Z traindata 派第一个 pi：traindata-cochlscene（预算 2 美元，任务 _tmp/20261116-b19/pi-traindata-cochlscene.md）：sources · split_rules（按录音人 9:1）· split.py · recipe 加 4 个噪声池 + 测试。采样率由 shard.py 按 wav 头重采样、loader 断言 16 kHz（读源码）。
- 2026-11-26 01:20Z cloudrun 派 pi：cloudrun-venvcache（预算 2 美元，分支 w/cloudrun-venvcache 从 exp/025-cloud-baseline 开，只本地提交；任务 _tmp/20261116-b19/pi-cloudrun-venvcache.md）：共享 venv（按 Python+uv+requirements sha256 定名，tar 放网络盘、解到容器盘，分步计时）+ 下载记账（每包 md5 追加 checksums.txt，脚本不删东西）；测试用假命令、不连网。
- 2026-11-26 01:30Z trainer（issue #195，头 1ba6c800）codex 第 3 轮 1 条 P1 属实：开发份 NaN 碰上花费/时长上限时被「中断」吞掉 → 退出码 0、不存现场、允许续训（EMA 同）。派 pi trainer-guards-devnan（预算 2 美元），只改 train.py + test_guards.py，先红后绿。
- 2026-11-26 大总管定：单个测试文件 ≤1 分钟不算重活、不用名额；全套测试（分钟级）、构建、计时才要名额。
- 2026-11-26 01:45Z cloudrun 验收 pi cloudrun-venvcache 并合入自己分支 exp/025-cloud-baseline（0f91ec80；pi 花 0.0162 美元）：venv_cache.sh · fetch_archives.sh；打回 P1×1（GNU mktemp 严格模板，加假 mktemp 先红后绿）P2×3；cloudrun 重跑 132 条全过（自报），≤600 行。未上云实跑，等登记那次一起。
- 2026-11-26 技能 coordinator-dispatch 改完（技能仓 771ce0c，未推送）：三层分工正本在 references/pi-worker.md 第 1 节；pi 只写代码、不提交、不跑长任务；e2e-mock · git-policy · hook.test 全过（子代理自报）。大总管定（技术题）：pi 不提交暂靠文字约束，机器强制（git-policy 拦 pi 提交）记 backlog；pi-worker review/clean 保留不删；pi 只跑交代里点名的短测试。
- 2026-11-26 02:00Z trainer codex 第 4 轮 P1：标定阶段不查 NaN（同类第二次：NaN 被按上限停吞掉）→ 大总管要求改结构：读数统一过一个查有限值函数 · 停止原因优先级正本（nonfinite > 猛涨 > 卡住 > 上限）+ 表驱动测试 · 查绕过处。evalcmp 名额中：fmt · clippy · tidy 已过，测试仍在跑（约 6 min）。
- 2026-11-26 02:10Z 批 trainer 结构改动方案（require_finite 抛异常 · STOP_PRIORITY + pick_reason 表驱动测试 · 扫描防绕过）。发现 auto-commit hook 会提交 pi 未验收代码且署名错 → 待拍板 10-3；临时：手下记 pi 提交号范围，验收提交加 Code: pi。
- 2026-11-26 02:20Z evalcmp 还名额：fix/asr-probe-dedup fmt · clippy -D warnings · tidy · cargo test --workspace（99 组）全过（自报）；下一步 codex。名额空闲，trainer 两个 pi 交完后申请。
- 2026-11-26 02:30Z cloudrun 实测：pi 在自己分支 w/cloudrun-venvcache 提交（ec06f94e..0f91ec80，署名 Agent: pi），快进合入，hook 没碰；交接页 42078e34。→ 10-3 建议改为「pi 一律用自己的 worktree + 分支，不改 hook」；本机盘剩 48 GB，worktree 约 150 MB。
- 2026-11-26 人定 D109：pi 可以提交、提交要细（回滚点），在自己的 worktree + 分支；PR · issue 只归 Claude Code 手下；10-3 关闭，hook 不改。
- 2026-11-26 02:45Z evalcmp codex 第 1 轮 P0×0 P1×0 P2×2（第 3 次失败不记账 · 并发预取缺多路与失败测试），派 pi evalcmp-votecount（--repo + --base fix/asr-probe-dedup，自己分支 w/evalcmp-votecount，预算 2 美元）。
- 2026-11-26 00:25Z 名额 → evalcmp（替 pi evalcmp-votecount：qa::asr_vote 测试 + clippy，连用最长 20 min）。
- 2026-11-26 traindata 验收 pi traindata-cochlscene 前 7 项（195 过 · 1 跳过网络，0.05 美元，自报）；发现老漏洞：噪声池引用的来源不在分片里时 loader 静默跳过 → 打回 pi 第 8 项：改成报错停 + build.json 记实际场景。
- 2026-11-26 trainer 验收 pi calibnan（test_guards 31 绿，0.0064 美元）；pi 提交范围 devnan 1ba6c800..a1f00093 · calibnan b37a8560..7c793840；结构改动 pi trainer-guards-finite 已起（自己分支 w/trainer-guards-finite，2 美元）；防绕过扫描只收 train · guards · watchdog（大总管同意）。
- 2026-11-26 名额规则细化：针对性测试合计约 1 分钟以内且不计时，不用名额（不限文件数）；全套测试 · 构建 · 计时才要。
- 2026-11-26 00:26Z evalcmp 还名额（pi evalcmp-votecount 5 次小测试 + clippy 全过，自报）；名额空闲，trainer 结构改动交完后申请。
- 2026-11-26 00:27Z 名额 → evalcmp：验收 pi evalcmp-votecount（98bdfa6b..acc34d33 已快进合入 fix/asr-probe-dedup，0.0153 美元）：旧提交上看新测试红 + 全工作区 clippy · 全量测试，约 6 min。
- 2026-11-26 00:28Z traindata 登记代码验收（200 过 · 1 跳过，pi 0.072 美元；pi 代码 c5394187..8420eef2 被 hook 署名 Claude，验收提交 e3fdac7d 带 Code: pi）；命令 data/cloud-batch2.md 交 cloudrun，新分片 /workspace/shards/batch2 约 21 GB（推算）。大总管定：traindata 自己推送（D109）；cowork/open-office 共用拥挤室内录音致权重翻倍 → 按来源去重抽样（派 pi）；pi-worker 报语法错 = 子代理改技能中途，宣布改完前停新起 pi。
- 2026-11-26 00:29Z 批 cloudrun 第二批登记开机：cpu3c 4 核 · 自删 3 h · ≤0.36 美元；等 traindata 推送 feat/data-batch2 后开；新 clone /workspace/repo-<前 8 位> + venv_cache.sh 共享 venv（首次实跑，取分步计时）；跑完盘约 139/200 GB（推算）；删机前取回 /root/jobs 日志。
- 2026-11-26 00:30Z traindata 推送 feat/data-batch2（c0c9bda3，外发检查无命中）；拥挤室内权重偏差这批记进 recipe.json noise_pools._说明（进 build 身份）与交接页，按来源去重抽样下一批派 pi 修。
- 2026-11-26 00:31Z（cloudrun 报）开 CPU 机 g1wyqz5tsvqvia（cpu3c 4 核，0.12 美元/h，自删 3 h），代码 c0c9bda3 → /workspace/repo-c0c9bda3；共享 venv 只按 data/requirements.txt；开机前累计 7.78 美元。
- 2026-11-26 技能 coordinator-dispatch 第二次改完（技能仓 c3546a9，未推送）：pi 档 git 规则机器强制（提交须带 Agent: pi + Model:，push · gh pr/issue create 拦下）；大总管亲手复跑 bash -n · e2e-mock PASS · git-policy PASS。通知四个手下可以新起 pi，验收提交加 Code: pi 取消。合并方式仍为 merge commit（铁律 15），pi 标注能留在 main。
- 2026-11-26 00:36Z traindata 派 pi traindata-dedup（w/traindata-dedup，基于 feat/data-batch2，2 美元）：按成员完全相同的噪声池去重（只有 cowork = open-office），build.json 记 scene_groups。大总管定：云上 c0c9bda3 那次不打断；新提交若只影响 register/pack，只重跑这两步，分片不重打。
- 2026-11-26 00:36Z evalcmp 还名额：pi 提交 98bdfa6b 上新测试 5 条红（在 pi 的 worktree 里看），acc34d33 上 fmt · clippy · tidy · 全量 99 组全过（自报）；下一步 codex 第 2 轮。名额空闲。
- 2026-11-26 00:38Z trainer 验收 pi trainer-guards-finite（6be34442..370af014，4 个提交带 Agent: pi，0.043 美元，已快进合入）；train.py 515→494 行。名额 → trainer 全套测试约 2 min。
- 2026-11-26 00:39Z traindata 去重抽样验收（209 过 · 1 跳过，pi 0137540a..2eaf21b9 带 Agent: pi，0.0125 美元），推送 5d12fc2e；c0c9bda3 build 作废。cloudrun 在同目录 ff 到 5d12fc2e 只重跑 test → register → pack；预期红 1 条用 --deselect 排除并记日志；取回切分表回仓。
- 2026-11-26 人定 D110：场景按第二版差距表定；缺数据先补；开训前全部就绪再开正式训练。派 traindata 调研 3 个缺口场景的补法（不写码、不下载）。
- 2026-11-26 00:40Z trainer 还名额：全套 369 过 · 2 跳过 · 0 失败（78 s，自报；新增表驱动 121 条）；下一步 codex 第 5 轮。
- 2026-11-26 00:42Z trainer codex 第 5 轮：P1×1（写盘满 run.json 写不进）按 33 口径（故障注入类）改记 P2，大总管同意；补防线：开训练机前网络盘余量 ≥30 GB（交 cloudrun 进 preflight）。P2 #3 看门狗静默退出派 pi trainer-guards-watchdog。第 5 轮算停止线连续第 1 轮。
- 2026-11-26 人定 D111（缺口场景补数据四题，见决策记录）。
- 2026-11-26 cloudrun（c0c9bda3 那轮）：只读 · 共享 venv · test · split 过，shard 00:41Z 起在跑。实测：17629 wav 44.1 kHz 单声道 10 s；385 录音人，训练 347/16193 · 开发 38/1436；共享 venv 装包 52.8 s + 发布 109 s，对比上次写网络盘 889 s（单次实测）；派 pi cloudrun-diskcheck（≥30 GB 门槛进 preflight）。
- 2026-11-26 人选：BUT 2019 版 9.3 GB 下（Apache 2.0 署名）；飞机舱先不补（不给 Freesound 密钥）。
- 2026-11-26 01:08Z 大总管验收并合并：PR #197（识别取多数，独立副本 fmt · clippy · tidy · 全量测试退出 0，合并 a4ec1bf4）· PR #199（训练自动保护，独立副本 371 过 · 2 跳过，合并见下）。
- 2026-11-26 PR #199 合并 ab0f4f0a（#195 关）。开训前卡点①完成。放行 cloudrun 补跑识别（约 2003 次 · 约 0.18 美元）。
- 2026-11-26 大总管删已合并分支 feat/trainer-guards · fix/asr-probe-dedup（本地 + 远端）。trainer 开 #200 feat/trainer-formal-config（pi trainer-formal-config 写 formal.yaml · formal-runs.yaml · formal.py check/commands）。识别补跑交 cloudrun（_tmp/20261126-asr-rerun/brief-cloudrun.md，闸 0.25 美元 / 2800 次）。
- 2026-11-26 trainer 更正：pi worktree clean 第一次被 git 钩子拦（命令里夹删分支），补跑后 trainer-guards-finite · -watchdog 的 worktree 与 w/ 分支已删。
- 2026-11-26 traindata 清掉 pi traindata-dedup · traindata-screen 的 worktree 与 w/ 分支（先核已在 feat/data-batch2、无未提交改动）。
- 2026-11-26 trainer git 钩子仍登记 feat/trainer-guards（分支在启动时由 CD_WORKER_BRANCH 定）→ 大总管关窗、用 --continue 重开 trainer，钩子改登记 feat/trainer-formal-config（#200）。pi trainer-formal-config 交 2 个提交 4c687043 · 2228fc9b（0.011 美元）。
- 2026-11-26 trainer 重开后会话名 noise-canceling-trainer-f0（旧 trainer-02）。教训：我关窗时它正在跑测试，被杀（退出码 137）——关手下窗口前先问它有没有进程在跑。
- 2026-11-26 01:16Z 验收 PR #201（独立副本全套 389 过 · 2 跳过；formal.py check 3 条退出 1 符合预期），等 CI。w_pump 第一批正式训练不开（D107 默认关）。traindata：第一轮 build 889a389708c8a1e9（分片 1819 s，valid）作废；第二轮多红 1 条（test_products 手写 SHARDED 漏 cochlscene，读到 builds/ 里未进仓的旧 build）→ 挪出旧 build 重跑，在 fac82500 上 register + pack；回来后派 pi 把 SHARDED 改成从 recipe 导出（唯一真相源）。
- 2026-11-26 01:19Z 第二批登记完成（实测，cloudrun 报）：build 6173bf9ca6a6e143（fac82500，valid，11 场景，scene_groups cowork↔open-office，missing []），盘 121/200 GB。开训前卡点②完成。BUT 在 g1wyqz5tsvqvia 下载中（md5 未知模式，按字节数判 + 记 md5/sha256）。批识别补跑另开 cpu3c 4 核 · 自删 6 h · 机器 ≤0.72 美元 · 识别 ≤0.25 美元。
- 2026-11-26 01:21Z cloudrun 开识别补跑机 glx9kkda13gckv（cpu3c 4 核，自删 6 h），preflight 过（剩 79 GB），main ab0f4f0a；手敲提交号出错被 checkout 挡下（退出 11，无调用），改为从 git 取完整号。云上 2 台在跑。
- 2026-11-26 01:29Z PR #201 合并 d9ab0807（#200 关）。删 traindata 本地 rebased-backup-20261126（与 feat/data-batch2 数据目录无差异，未推送）。验收 PR #203（第二批数据）：独立副本 unittest 236 条 OK · 1 跳过，等 CI。
- 2026-11-26 traindata 核「unit 写 file」：数据正确（逐行核单位 = userNNNN，385 人无跨份），只是摘要标签易误读 → issue #204（P2，下一批派 pi 加字段，unit 不动）。
- 2026-11-26 01:51Z cloudrun 删 g1wyqz5tsvqvia（约 0.16 美元，累计 8.02 美元），日志已取回。BUT 实测：字节数 · gzip · tar 过，librispeech 0；解出 wav 12307（RIR 2325 + silence 9982）占 23 GB；盘 153/200 GB。大总管定：BUT 压缩包 9.3 GB 删（依据：人批过删可重建项 + 下完删包规则；md5/sha256 已记），在识别补跑机上顺手删。识别补跑 01:33Z 起，01:50Z +101 次 +0.0097 美元。
- 2026-11-26 01:52Z PR #203 合并 37c75609（#202 关，第二批数据进 main）；删远端 feat/data-batch2（本地分支在 traindata worktree 里，换分支后再删）。traindata 开第三批里不依赖定场景的部分（BUT 钉校验 · 按房间切 · 底噪筛查 · 会议室/酒店池 · #204）。
- 2026-11-26 01:53Z 替 traindata 建 feat/data-batch3（37c75609 + cherry-pick 4862e227 · d1d2e920），删本地 feat/data-batch2；确认无后台进程后关窗并 --continue 重开，钩子改登记 feat/data-batch3。同意按「房间 + 扬声器布置」切 BUT 底噪，开发份对会议室 / 酒店只测同房不同场次（要写明）。
- 2026-11-26 traindata 重开后会话名 noise-canceling-traindata-f0（旧 traindata-56），在 feat/data-batch3 HEAD d1d2e920，开 issue 派 pi。
- 2026-11-26 名额规则：pi 的轻活误报（改文本 · 读文件 · 单个短测试）手下可直接放、事后告诉大总管；起 pi 时用 --heavy-re 收窄重活规则。pi-worker 默认重活规则把含 python3 的命令都判成重活 → 记 backlog。
- 2026-11-26 cloudrun 删 BUT 压缩包（删前核 checksums.txt 与文件 md5），盘 145/200 GB。识别补跑 02:00Z +431 次 +0.041 美元，4 片在跑；按此速度约 2003 次需约 2 h（推算，约 03:35Z 完）。
- 2026-11-26 02:09Z traindata 第三批（#205，feat/data-batch3 354f39fe）代码验收：276 过 · 1 跳过，pi 22 个提交 0.086 美元。批上云：优先在识别补跑机 glx9 上顺手跑；预计盘约 168/200 GB，超 170 先停报。旧分片删不删待 traindata 查清在用引用。
- 2026-11-26 大总管定旧分片：第三批 valid 并取回核对后删 first-batch（现行代码读不了，可用旧提交约 30 min 重建，先取回 build 小文件）；batch2 留到第一个正式运行过开发份检查。cloud_steps.sh 默认 VDN_SHARDS 改成必须显式给（traindata 派 pi）；增量分片模式开 issue 下一件。
- 2026-11-26 更正：给 cloudrun 的「删 first-batch」指令被自动模式权限拦下（判为破坏性），未发出 → 删不删 first-batch 改为待人定（10-4）。
- 2026-11-26 traindata：增量分片 #206（下一件）；README 加「旧分片只能用当时提交复现 · 删不删由人定」（cb817ab1）；派 pi traindata-shards-env（1 美元，--heavy-re 收窄）：shard/register/pack 必须显式 VDN_SHARDS 否则退出 2；cloud_steps.sh 不进 build id，云上第三批不受影响（读源码）。
- 2026-11-26 人定 D112：第三批 valid 后删 first-batch。
- 2026-11-26 02:13Z 批第三批另开 cpu3c 4 核 · 自删 3 h · ≤0.36 美元（实测识别补跑机 load 19–36 / 4 核，识别不是在等网络，大总管原判断错）。识别补跑 02:12Z +857 次 +0.083 美元。
- 2026-11-26 traindata：cloud_steps.sh 改完推 8c6e05c3（282 过，pi 0.0068 美元）；告知 D112，README 改引用。
- 2026-11-26 02:28Z 第三批机 jm4m7pg5zmif3n（02:14Z 开）：准备 · 测试 276 过 · 候选 868 条后，筛查停在 screen.py:285（假模型接口与真 PANNs 不符），疑收音机排除未生效；无分片写出，盘 145 GB。cloudrun 等 30 min 否则删机。识别补跑 02:27Z +1380 次 +0.132 美元。
- 2026-11-26 02:39Z traindata 实测收音机：54 份 spk_meta 只有 L207 两份带 EnvSpk2，C236 · R112 没有，868 条正确，非 bug。真 spk_meta 两份进测试夹具（9291ec39，Apache 2.0），pi traindata-spkmeta（1 美元）改夹具。cloudrun：两房间 keep 各 ≥ 一半就继续 split → shard → register → pack。
- 2026-11-26 02:47Z 识别补跑完成（cloudrun 实测）：+1953 次 · +0.1875 美元（上限 0.25），吃字有值 82→452/480，结果 _tmp/20261126-asr-rerun/rerun-20261126-013313/；机器 glx9 已删（约 0.17 美元），累计 8.22 美元。交 evalcmp 出第二版差距表。第三批 traindata 修 7badd9a1（契约 2 条 · 全套 288 过），C236 筛查 02:46Z 起。
- 2026-11-26 02:48Z evalcmp 确认无后台进程后，大总管建 exp/025-gap-v2 并 --continue 重开，钩子改登记。第二版弱项表前 4：rail-air-cabin · canteen · meeting-room · transit-hub（与第一版同组，3、4 名对调）；28 段无值分在 9 场景。
- 2026-11-26 人定 D113：加训场景 = 最弱前 4（rail-air-cabin · canteen · meeting-room · transit-hub）。第三批筛查：R112 keep 209/248 正常；C236 keep 32/620（不平稳 545 · 说话帧略超 355；标签多为 Music / Tuning fork / Sine wave），停在 split 前，机器已删，累计 8.31 美元，云上 0 台。
- 2026-11-26 人定（D113 续）：C236 先查清（诊断 + 取 3 段约 1 MB 给人听），R112 先登记，阈值不放宽。
- 2026-11-26 03:31Z PR #208 合并（第二版差距表，#207 关），删远端 exp/025-gap-v2（本地分支在 evalcmp worktree，换线时再删）。
- 2026-11-26 大总管定（技术题）：第三批 target_scene 先写 3 个（meeting-room 待池），这批 build 只验证管线、不正式训练；正式训练用会议室池登记后那批 build（D110）。限制：rail-air-cabin 只有地铁车厢录音，canteen 只有 DEMAND PCAFETER 一个来源。
- 2026-11-26 traindata 派 pi traindata-b3b（2 美元）：BUT 只留 R112 · target_scene 3 个 · 配方说明写限制 + diagnose.py（复用 screen.py 平稳度算法）+ 测试；筛查结果 jsonl 868 行进仓（89ab84e8）；3 段 C236 试听已选：1 条 keep · 1 条典型 drop（Tuning fork）· 1 条说话帧最高。
- 2026-11-26 trainer 开 #209 feat/trainer-target-scenes（pi 填 4 个场景 + check 按 MeetingPlace 正本查名）；删远端 feat/trainer-formal-config。钩子登记旧分支问题第 4 次（trainer×2 · traindata · evalcmp）→ 按「同类错误第三次沉淀规则」：手下换线 = 大总管建分支 + 确认无进程 + --continue 重开；根治记 backlog（钩子从登记文件读分支）。
- 2026-11-26 03:38Z traindata 第三批续跑备好（b81a9645，pi traindata-b3b 4 提交 0.0276 美元，316 过 · 3 跳过）；批 cloudrun 开 cpu3c 4 核 · 自删 3 h · ≤0.36 美元跑 data/cloud-batch3b.md（诊断 C236 · 取 3 段试听 · 只切 R112 · shard · register · pack；期望 12 个噪声场景含 hotel-room 不含 meeting-room）。
- 2026-11-26 03:51Z cloudrun 取回 3 段 C236 到 _tmp/20261126-c236-listen/（各 10 s 16 kHz，共 0.96 MB，sha 核过，git 忽略）。诊断 10 条：逐秒电平起伏中位 7.46 dB；频谱峰 250 Hz 占 6/10。第三批续跑机 byvkixm3sfzju6（03:40Z 开），测试 316 过，R112 切 209 条，shard 03:47Z 起（盘 148 GB）。
- 2026-11-26 07:30Z **大总管换为 noise-canceling-87（会话 439efe9c；首次误记为 43），tmux vdn:coord**。由 history 项目大总管 history-a0 应人要求代开。不是正常交接：约 04:44Z（本地 11-25 20:44）tmux 整个消失，旧大总管 c4 与四个手下窗口都已停。接班体检（实测，只查不动）：① RunPod 接口查得 0 台机器；续跑机 byvkixm3sfzju6 已于 04:26Z 由 cloudrun 删（约 0.09 美元，R112 登记 build 10aa3a9fb8cef48f）；网络盘 bzpbedqdsi 200 GB 仍在、按月计费。② 本项目 pi 0 个在跑（pi-worker 状态目录 20 个全部退出码 143）；在跑的 pi 都属 history 项目（kb-*），未动。③ worktree：主仓 chore/coord-20261116-b19 领先远端 23 个未推送；cloudrun 交接页有未提交改动（first-batch 删前依赖已核完，等下一台机开机先删）；traindata feat/data-batch3 干净已推送（0425e820）；trainer 的 pi trainer-target-scenes 在 w/trainer-target-scenes 留了 3 个提交（3afe9e9c，20:41 本地）未合入 feat/trainer-target-scenes、手下未验收；evalcmp 已收口待命。C236 诊断结果（traindata 交接页末）没送到旧大总管：每段第 1 秒高 20–30 dB、250 Hz 强单音，待人听 _tmp/20261126-c236-listen/ 3 段。重开手下等人点头。
- 2026-11-26 约 07:35Z 人定：开训前清单逐项弄清、人点头才开正式训练（014 第七节）。D114（C236 机器判）· D115（上限 100 美元）。重开 trainer（--continue，#209 验收）· traindata（新会话，旧 516k）· cloudrun（--continue：改上限 · 开 CPU 机删 first-batch · 推分支开 PR）。
- 2026-11-26 约 07:37Z 四个手下已重开：trainer-9d（#209 验收 + 清单第 5、6 项）· traindata-d6（D114 C236 判定 + 清单第 2、3 项，已回执）· cloudrun-01（上限 100 · CPU 机删 first-batch · 推分支开 PR + 清单第 8 项，已回执）· evalcmp（--continue，清单第 7 项评测计划，开 exp/025-eval-plan）。正式训练 H100 等清单 9 项齐、人点头。
- 2026-11-26 约 07:40Z trainer 报（_tmp/20261116-b19/trainer-kickoff-items-5-6.md）：#209 验收 → PR #211；第 5 项消融没做；第 6 项配置 A/B × 3 种子 5,000 步，check 只差 shard_root · recipe；缺口：训练代码不读 target_scenes，真正生效的是配方 knobs.target_scene.scene（现为 null）。大总管定：消融 7 组（基线 ×2 种子 · eq/clip/n_noises/reverb 各关 · high_snr 开；w_pump 排第一批后），只训 A 1,000 步，约 1.8 美元，新 build 后跑；配方 target_scene 为正本，formal.py check 加比对。
- 2026-11-26 大总管独立副本重跑 PR #211：trainer tests 366 过 · 2 跳过 · 31 错（全在 test_losses_parity，独立副本没编 Rust 对拍驱动，PR 未动该处）；改动最大文件 285 行。等 CI。
- 2026-11-26 evalcmp 报评测计划（exp/025-eval-plan 00ad6100，eval-plan.md）：6323 集 7 份成绩单 + 配对比较，识别约 1.0–1.1 美元、约 9.5 h；B 无流式版 → 走外部离线输出入口；大总管批派 pi 写离线推理脚本 + 判读脚本（线登记进 thresholds 正本），pi ≤1 美元，codex 1–2 轮；三题记待拍板第〇·十一组（随清单问）。
- 2026-11-26 cloudrun 报：按 D112 删 first-batch（机器 3h08g5wq4xr6fp 约 7 min · 0.014 美元，云上 0 台）；删前取回 index.json.gz（sha 一致）+ 66 个 tar 名/字节数/sha + 日志到 _tmp/20261126-first-batch-small/；盘 153/200 GB，剩 47 GB。累计 8.51 美元。pi cloudrun-cap100 在跑。
- 2026-11-26 traindata 报 D114 判定：会议室不用 C236；备选 BUT 办公室 3 间。批 cloudrun 跑第四批 A 段（只读，cpu3c，≤0.2 美元）。清单第 2 项初表（build 10aa3a9f）：rail-air-cabin 15.29 h · canteen 0.67 h（⚠️ 少）· transit-hub 14.87 h。
- 2026-11-26 cloudrun 交 PR #215（39 提交，Closes #214；上限 100 已改）。大总管独立副本：cloud 147 条 unittest OK；最大 .py 573 行。等 CI。
- 2026-11-26 traindata 报食堂缺口（data/scene-gaps.md，e0851010）：0.67 h 实为同一次录音 16 声道，约 150 s 不同内容（推断）。大总管批 C（加 DEMAND PRESTO，改 recipe.json；条件：按段核 exclude.json 交集为空，附页写「同录音不同段，分数偏乐观」）；D（CochlScene Restaurant 类，超 D106）等 cloudrun 查盘再问人。
- 2026-11-26 traindata：PRESTO 按段核 exclude.json 交集 0（训练 0–150 s、开发 150–180 s，exp013 用 180.8–294.1 s），食堂训练噪声 1.33 h / 2 间餐厅；B 段步骤 67eec972。等 A 段。
- 2026-11-26 方案 D：CochlScene Restaurant 盘上没有（只解了 3 类，分卷已删），重下约 54 GB → 记待拍板 11-4，随清单问。
- 2026-11-26 evalcmp 被 git 钩子拦（会话里自己切到 exp/025-eval-plan，钩子仍登记 exp/025-gap-v2）。大总管交代错（让它自己开分支，违反 memory「手下换线要重开」）→ 等 pi evalcmp-accept 交活后 --continue 重开。offline pi 交活（17 条先红后绿，0.062 美元）。发现 exp016 _ext.py 写死旧 build 17f5 → 开 issue。
- 2026-11-26 PR #211 CI 过（16m37s），大总管合并 f1efacbc（#209 关）；删 pi worktree trainer-target-scenes 与 w/ 分支、本地 feat/trainer-target-scenes（远端已自动删）；建 feat/trainer-ablation-scenes（f1efacbc），--continue 重开 trainer（#212 消融 · #213 场景比对）。
- 2026-11-26 trainer（新会话名 trainer-0e）：pi trainer-ablation 写 #212。大总管定：5 个消融变体配方由 traindata 写、B 段同批分片一起登记并过交集检查；加 data.dev_recipe（开发份与标定批固定用基线配方）。
- 2026-11-26 PR #215 CI 过（14m41s），大总管合并（#214 关）；cloudrun 分支后续提交另开 PR。
- 2026-11-26 cloudrun A 段（sm5qjwcfp8slir 07:48Z）：C236 620 条全测，331 只在第 1 秒 · 289 第 2 秒后也有 → 不用（D114）。办公室 4154 条（已排 L207 收音机 806），样本 40 条留 36。大总管定全量筛（不抽样）：另开 cpu3c 16 核 · 自删 3 h · ≤1.5 美元。
- 2026-11-26 更正：办公室全量筛的决定作废（大总管理由错：31 个麦克风录同一段底噪，不同内容约 2.2 h 非 10 h）；改回 traindata 方案：3 个麦克风位置约 400 条，用现机 sm5qjwcfp8slir，不开 16 核（核过未开）。场景表时长分「不同内容」与「条数」两列。
- 2026-11-26 traindata：办公室挑每次布置都有的 3 个位置（优先 01·11·21，核每布置 3 个，没有就停报）；pi traindata-unique 加「不同内容（小时）」列（规则 scene_notes.json same_content）；pi traindata-tonemerge 把单音结论并进筛查表（有单音的办公室片段丢掉）。trainer：5 份变体配方在 feat/data-batch3 bcbcb1da。
- 2026-11-26 cloudrun：办公室每布置取 01·11·21 共 402 条、15 次布置齐，筛查 08:07Z 起约 08:50Z 完（机器时限 09:18Z）；单音全量 4154：无 3840 · 只第 1 秒 1 · 第 2 秒后也有 313（实测）。16 核未开。
- 2026-11-26 evalcmp 两个 pi 交活（offline 0.062 · accept 0.076 美元，先红后绿）；大总管 --continue 重开 evalcmp，钩子改登记 exp/025-eval-plan。
- 2026-11-26 history-a0 报本机负载 52（4 个 run_gtcrn_offline.py 各约 170%）；大总管查时已结束，负载 39。新规：本项目本机离线推理/评测并发 ≤2，跑前看 uptime >20 就等；正式 7 份成绩单放云上。
- 2026-11-26 history-a0 将在负载 <15 时跑约 25 min 延迟基准，建 _tmp/heavy.lock；已告四个手下：锁在不跑本机重活、uptime >20 先等。evalcmp 真实对拍过（实测：官方权重流式 vs 离线 5 段冒烟集 22 项 76 对最大差 3.8e-5，容差 1e-3；延迟 · 最坏一帧离线不可测，跳过）；离线全量 1451 文件约 3.2 min。
- 2026-11-26 evalcmp：未推送提交 47e8c89a 含本机绝对路径（eval/builds/gtcrn-offline-parity1/ params.json · run.json）。大总管定选 1：等它修 rel() 并回「可以关」后，大总管在主仓 filter-branch 只改 origin/main..exp/025-eval-plan，核对后 --continue 重开。
- 2026-11-26 cloudrun A 段完：办公室 402 条筛留 390；结果 _tmp/20261126-cloudrun-batch4/（sha 7df39381…）交 traindata；机器 sm5qjwcfp8slir 删，约 0.12 美元，累计 8.65 美元；盘 154/200。B 段重打分片约 +23 GB → 约 177 GB，低于 30 GB 开训门槛 → 要删 batch2 或 batch3，问人。
- 2026-11-26 人定 D116：第四批基线 build 合格后删 batch3。批 cloudrun 开 B 段机（cpu3c 4 核 · 自删 2 h · ≤0.24 美元，代码 a632a660）。
- 2026-11-26 大总管改写 evalcmp 未推送历史（origin/main..exp/025-eval-plan 46 提交，本机路径 → <主目录>/）：只 2 提交 2 文件变，末端树与 dbcf9c9f 一致，提交说明不变，残留 0；--continue 重开 evalcmp 推送开 PR。evalcmp codex 13 轮达停止线，vdn-eval 362 过，pi 0.70 美元。
- 2026-11-26 大总管验收 PR #218（#212 消融）：独立副本 trainer 444 过 · 2 跳过（对拍 31 条因未编 Rust 驱动排除），最大文件 540 行，CI 过 → 合并；删 pi worktree trainer-ablation 与 w/ 分支。
- 2026-11-26 evalcmp 交 PR #220（Closes #219）；大总管独立副本合 main 后跑 vdn-eval 测试 + tidy（后台）。history 大总管换为 history-05。
- 2026-11-26 trainer 定 losses.window() 不改（与官方一致，7.1e-7 为 float32 舍入）；大总管定比对容差 1e-6 绝对值，交 evalcmp 后续。
- 2026-11-26 大总管独立副本（PR #220 cfb7b1f1 合 origin/main）：cargo test -p vdn-eval 输出末尾 15 组 0 失败（只留了末尾，未计总数）· xtask tidy 过。等 CI。待拍板加 11-5（车站 vs 车内并列）。
- 2026-11-26 人定 D117：保留车站，车内不进第一批（11-5 关）。
- 2026-11-26 cloudrun B 段（p8wburmyl2jz6o 14:43Z，16:47Z 自删，约 0.05 美元）：测试 408 过；切分拒绝覆盖仓里 but-reverbdb-silence 表（新旧不同）→ 等 traindata；15:50Z 前无新提交就删机。大总管建议新表新文件名、旧表不动。
- 2026-11-26 traindata：切分表不同是有意的（batch3 只 R112 248 条 → 第四批加 3 间办公室 728 条；旧规则哈希 8d8b3750… 与旧表摘要一致）。新来源 but-reverbdb-silence-b4，旧表不动；pi traindata-b4name 14:57Z 起，目标 15:40Z 前交 cloudrun 新提交号。
- 2026-11-26 PR #220 CI 过（14m18s）→ 合并（#219 关）；删 evalcmp 改写备份 refs/original。清单第 7 项评测计划与判读工具进 main。
- 2026-11-26 evalcmp：pi-worker clean 因改写历史判「not merged」，--force 被它会话权限拦 → 记待拍板 11-6，大总管不代删（不绕权限）。
- 2026-11-26 traindata 交 254ebece（新来源 but-reverbdb-silence-b4，728 条；旧规则逐字节还原；冻结文件与 splits/builds/screen 对 e8728ffe diff 空；414 过 · 3 跳过；pi 0.028 美元）→ cloudrun 原机重跑 B 段。
- 2026-11-26 history 项目大总管换为 history-ba（同机协调找它）。
- 2026-11-26 人定（经 allenchen-52 转达）：大总管固定名 noise-canceling-meta，轮换不变；本会话（原 87）已 /rename。
- 2026-11-26 history 项目大总管固定名 history-meta（同机协调找它）。
- 2026-11-26 cloudrun 第四批 B 段完：新基线 build bc0e9e7b，6 个 build valid、交集 0，4 间房开发份各 1 布置；D116 删 batch3（取回 93 文件清单 21.6 GB 于 _tmp/20261126-batch3-small/），盘剩 44 GB；机器 0.18 美元，累计 8.97 美元，云上 0 台。
- 2026-11-26 trainer 换线：建 feat/trainer-b4-run（e099e37c），--continue 重开（填新 build · 两个 check 退 0 · H100 执行单：冒烟 → 7 组消融 · #213 待 traindata PR）。
- 2026-11-26 traindata 亲手核完 6 个 build（基线 bc0e9e7b566421f0；变体 no-eq 574ef5c7 · no-clip 748aee58 · no-n_noises 36ea9561 · no-reverb 966a229d · high_snr-on 10ebb73b），进仓 59f7b776。4 场景不同内容：rail-air-cabin 15.29 h · canteen 0.08 h（约 300 s）· meeting-room 1.87 h · transit-hub 14.87 h。11-4 题面改为不同内容口径。
- 2026-11-26 trainer 交 H100 执行单 trainer/plan-h100-b4.md（甲段 CPU 约 0.05 美元；乙段 H100 约 47–57 min · 3.4–4.2 美元，高 20% 价 4.1–5.0；消融约 1.6–1.8）。大总管原则批：甲 ≤0.1 · 乙时限 1.2 h ≤7 美元，按其闸门，开机前提齐后再给 cloudrun「开」。卡点：traindata 分支进 main。
- 2026-11-26 traindata：codex 查出 Room112（hotel-room，248 条，209 keep 进训练）从未做 250 Hz 单音检查。大总管定：A 照现状开 PR + 限制栏写明；补测并进 trainer 执行单甲段（只读约 10 min）；判法：keep 中单音 ≤5% 第一批照用 bc0e9e7b，>5% 正式训练前出新 build。
- 2026-11-26 traindata 交 PR #223（Closes #205）：清单第 2 项 data/scenes-bc0e9e7b566421f0.md、第 3 项 data/evidence-bc0e9e7b566421f0.md；codex 3 轮；新 issue #221（Room112 补测）#222。大总管独立副本（合 origin/main）：用 traindata .venv 跑 unittest 464 过 · 3 跳过（先误用 trainer .venv 缺 scipy 报 13 错），build_evidence --check 退出 0，最大 py 569 行。等 CI。
- 2026-11-26 PR #223 CI 过（16m24s）→ 合并（#205 关）：bc0e9e7b 与 5 变体、场景表、证据页进 main。
- 2026-11-26 trainer：rebase 到 a6bb1ced；formal.py check · ablation.py check 都退出 0（实测「可以开训」）；buildpin.py 核 build 记录；279 过 · 2 跳过；#213 派 pi trainer-scene-src。大总管核 w/trainer-b4-pin 所改 11 文件与 feat/trainer-b4-run 无差异后删其 worktree 与分支。
- 2026-11-26 trainer 交 PR #224（Closes #213，HEAD 21405d8b）。大总管独立副本：formal.py check · ablation.py check 退出 0；pytest 499 过 · 2 跳过（对拍 31 排除）。删 w/trainer-scene-src · w/trainer-b4-fix1 及 worktree（核内容已在分支、无未提交）。等 CI。
- 2026-11-26 PR #224 CI 过（14m29s）→ 合并（#213 关）。开机前提齐：两分支进 main、两个 check 退 0。
- 2026-11-26 cloudrun 开机前核对：前提 1、3、5 已核；2、4 在甲段开机第一步核。重估：甲最坏 0.10 · 乙 H=1.2 h 最坏 5.63 美元（4.39/h，US-MO-1 货 LOW），合计最坏 5.73，累计最坏 14.70/100。大总管回「开」。
- 2026-11-26 Room112 补测按 #221 判（traindata 实测）：keep 209 中 21 条有单音（10.0% >5%，全是 01 号麦克风）→ 正式训练前出新 build（暂名来源 but-reverbdb-silence-b5）；冒烟与消融照旧有效。大总管回「做」，待 traindata「可以关」后建 feat/data-batch5。新分片后盘约剩 22 GB <30 → 删 batch4 需随清单问人。
- 2026-11-26 traindata 换线：建 feat/data-batch5（98f1cf32 + cherry-pick ed34ff23 · b4cdddda → d27d6c79 · 6c9dd432，交接页与 data 目录核与 batch3 一致），删本地 feat/data-batch3，--continue 重开 traindata。
- 2026-11-26 traindata 交第五批云上命令（feat/data-batch5 0466bd88，data/cloud-batch5.md）：新来源 but-reverbdb-silence-b5（Room112 keep 188 · drop 60），recipe 7de5c4b5…，483 过 · 4 跳过，pi 0.110 美元。大总管批 cloudrun：cpu3c 4 核 · 自删 2 h · ≤0.3 美元，等 H100 删机后再开；第 6 步只取回不删 batch4（11-7 待人）。
- 2026-11-26 18:56Z 大总管读 H100 o1hkngnpduv1jb 日志（只读）：冒烟过（197 s）；speed-B 299 s · speed-A 216 s；dev_gate A 3.9488→3.9174（降 0.031）· B →3.9145（降 0.034），都过（线：降 >0.001）；续训核对 rc 0 · cmp_ckpt 0。消融 18:50Z 起跑第 1 批。
- 2026-11-26 19:16Z 大总管读日志：7 组消融全部 rc 0（批 1 535 s · 批 2 536 s · 批 3 352 s，19:15Z 完）；cloudrun 收尾取回中。
- 2026-11-26 trainer 判 H100 一单（bc0e9e7b）：闸门全过（冒烟 pass · dev_gate A 降 0.031 · B 降 0.034 · 续训 max_abs_diff 0）。消融（RULE）：基线种子 3.8375 / 3.8453，噪声底 0.0078；混响关 +0.091（约 12 倍）有用 · 均衡关 +0.022（约 2.8 倍）有用 · 削波 −0.005 · 多噪声 +0.005 · 高信噪比开 +0.001 分不出 → 配方不改。H100 花 4.32 美元（≤7）。清单第 4、5 项有证据（待进仓）。
- 2026-11-26 更正清单第 4 项：第五批 build 出后正式训练前仍要在它上面重跑冒烟（原写「不再重跑」错）。
- 2026-11-26 trainer 换线 feat/trainer-b4-results（origin/main），删已合并本地 feat/trainer-b4-run，--continue 重开（写读数 · 正式执行单加第五批冒烟）。
- 2026-11-26 cloudrun：plan-h100-b4 完，H100 删，乙段 4.32 · 甲段 0.05 美元，累计 13.40 美元。实测：冒烟 197 s · speed-B 300 步 299 s · speed-A 216 s · 消融每批 3 个 A 1000 步约 535 s · 单跑 352 s。结果 _tmp/20261126-trainer-b4/。第五批 CPU 机 r5i6id8wqrx7tv 19:22Z 开（自删 2 h），盘剩 41 GB，运行 b5-20261126192348-2d5d05。
- 2026-11-26 trainer 交 PR #225（读数 + README 消融节 + 正式执行单草稿 plan-h100-formal.md：第五批冒烟闸门 → 6 运行，H100 约 1.5–1.65 h · 6.6–7.4 美元，建议时限 1.9 h 最坏约 8.7 美元）。大总管独立副本：无代码改动，pytest 499 过 · 2 跳过，无本机路径。等 CI。
- 2026-11-26 PR #225 CI 过 → 合并。
- 2026-11-26 人定 D118：第五批合格后删 batch4；evalcmp 两个 pi 分支删（11-6）；已合并本机残留核后删；batch2 按 D112 第一个正式运行过开发份检查后删。
- 2026-11-26 D118 本机清理：删大总管验收副本 7 个（scratchpad acc*）、w/trainer-formal-config 及 worktree（已在 main、无未提交）、已进 main 的本地分支 chore/coord-20261113-b18 · exp/025-trainer · feat/trainer-formal-config。natural · realmtg（b18 暂停线，有未合并内容）不动。
- 2026-11-26 D118 清理完：本机另删 w/trainer-formal-config（worktree 第一轮已删）· chore/coord-20261113-b18 · feat/trainer-formal-config（均为 origin/main 祖先）；evalcmp 删两个 pi 分支与 worktree。剩 worktree：主仓 · cloudrun · evalcmp · natural · realmtg · traindata · trainer。
- 2026-11-26 cloudrun：第五批合格，新基线 build df759bb8d606a209（6 个 valid、交集 0）；D118 删 batch4（index sha 3111347…与 bc0e9e7b 一致，94 分片校验值已取回），盘 160/200 GB；机器 0.13 美元，累计 13.55 美元，云上 0 台。
- 2026-11-26 traindata 第五批核完（6 build 可重算 · valid · 交集 0，包 92e922be… 一致），场景页 scenes-df759bb8d606a209.md · 证据页 evidence-df759bb8d606a209.md（--check 0），486 过 · 3 跳过；会议室训练份 5.37→4.22 h（不同内容 1.87→1.48 h，开发份抽中布置变大）。batch4 index.json（37.6 MB）只留主仓 _tmp，不另存（大总管定，可按旧提交重建、仓里有 sha256）。codex 中，之后开 PR。
- 2026-11-26 traindata 交 PR #227（Closes #221，718e79f8）：新基线 df759bb8d606a209 + 5 变体（no-eq 4bff0eef · no-clip 94b873a1 · no-n_noises cd7a4d17 · no-reverb d09858dd · high_snr-on 84b1b7ed）。大总管独立副本（合 origin/main）：unittest OK（3 跳过）· 证据页 --check 0 · 无本机路径 · 最大 py 544 行。等 CI。
- 2026-11-26 PR #227 CI 过 → 合并 2a1c5e16（#221 关）。trainer 换线 feat/trainer-formal-b5（origin/main），--continue 重开：正式配置改指 df759bb8 · 两个 check · 执行单填 id 重估花费 · codex · PR。
- 2026-11-26 trainer 交 PR #228（feat/trainer-formal-b5，69ebfec8）：4 份配置钉 df759bb8 · /workspace/shards/batch5；执行单填 id。大总管独立副本：formal/ablation check 都 0「可以开训」；pytest 500 过 · 2 跳过（对拍 31 排除）；无本机路径；最大 py 525 行。等 CI。
- 2026-11-26 人定 D119 开正式训练、练完接着评（清单第 9 项）· D120 评判三条按默认 · D121 食堂不补。等 PR #228 合并后批 cloudrun 跑 plan-h100-formal.md。
- 2026-11-26 evalcmp 换线 exp/025-eval-cloud（origin/main），删已合并本地 exp/025-eval-plan，--continue 重开（写评测上云执行单）。
- 2026-11-26 21:38Z cloudrun 开机前核对完：前提无挡路；今日价 H100 4.39/h，时限 1.9 h 最坏 8.71 · CPU 0.5 h 最坏 0.07；累计最坏 22.35/100；US-MO-1 H100 货 LOW。大总管补：最终/最好检查点留盘不删，列路径与 sha256。等 #228 CI（21:28Z 起）。
- 2026-11-26 evalcmp 交评测上云执行单（eval/cloud-run.md，PR #230 Closes #229）：7 份成绩单 · best.pt 在评测机导出 · cpu3c 两台先后（4.6 h + 3.6 h）· 机费约 1.0 最坏 1.34 · 识别约 0.69 美元。大总管定：报告种子 s1（字面）· 识别上限 1.2 · 两台先后 · 延迟行「判不了」总判定最多到「判不了」，A 流式导出交 trainer 开 issue · codex 1–2 轮。
- 2026-11-26 PR #228 CI 过（14m19s）→ 合并 7b52d395（正式配置钉第五批）。删 w/trainer-b5-pin（main 祖先）。#231 A 组流式导出已开。
- 2026-11-26 21:43Z 大总管给 cloudrun「开」：正式训练（plan-h100-formal.md，main 7b52d395，D119）。
- 2026-11-26 关 #232（与 #231 重复）。
- 2026-11-26 evalcmp 交 PR #230（eval/cloud-run.md，codex 6 轮达停止线）：机 1 回归 + 原版 + a-s0 + a-s1 约 4.8 h · 机 2 a-s2 + B 约 5.0 h，机费约 1.18 最坏 1.40 美元；导出对拍不过整批停。大总管独立副本：仅文档 + 1 行注释，test_offline 28 过，无本机路径。等 CI。
- 2026-11-26 22:1xZ 正式训练甲段未完：CPU 机 w3hx88oodste3e 到 0.5 h 时限自删（单元测试 1015 s，估 301 s，慢 3 倍多），CPU 参照没写出；已过：输出目录不存在 · 分片 96 文件在 · 盘剩 40 GB · 501 过 · formal check 0。花 0.061，累计 13.64 美元。大总管批补跑 CPU（时限 0.4 h，最坏约 0.06，甲段合计 ≤0.15），只做 check + 参照 + 量盘；教训：时限按实测最慢加 50%。
- 2026-11-26 正式训练甲段完成（补跑 0.019 美元；known-dev-cpu.json sha f1e3b394… build df759bb8；check 第二次「可以开训」；盘剩 37 GB；累计 13.66 美元）。大总管定 H100 时限保持 1.9 h（人看到的最坏 8.7 美元），中途到时限先报、续训另批。开 H100。
- 2026-11-26 PR #230 CI 过 → 合并（评测上云执行单进 main）。
- 2026-11-26 22:44Z 大总管读 H100 frjhmmbgot6ry1（22:25Z 开，1.9 h → 约 00:24Z 自删）日志：第五批冒烟 pass，412 s（上次第四批 197 s，慢约 2 倍，留意时限）；dev_gate 在跑。
- 2026-11-26 正式训练第 1 批（3 个 A）22:58Z 开始（闸门过：冒烟 · A/B dev_gate pass）。这台 H100 慢 1.4–2 倍。人定 D122：第 2 批跑不完就另开一台（时限 1.5 h，最坏约 7 美元）。
- 2026-11-26 23:39Z 大总管读盘：A-s0 · A-s1 · A-s2 都已写出 step-0005000.pt（第 1 批练满 5,000 步）。
- 2026-11-26 第 1 批完：3 个 A 5000 步 rc 0，实测 36.1 min（22:59:34–23:35:38）；剩余约 48 min < 51.5 → 按 D122 不发第 2 批，删机（5.66 美元，累计 19.35）。检查点清单 _tmp/20261126-trainer-formal/batch1/trainer-formal-ckpt-manifest-20261126T233552Z.txt（A-s0 best b434c89b… · A-s1 best 822ca8fd… · A-s2 best 3b083b07…）。盘 163/200。第 2 台 H100 跑 3 个 B（时限 1.5 h，最坏 6.95 美元）。
- 2026-11-27 trainer 读第 1 批（3 个 A）：开发份 hybrid 3.8132 → 5000 步均值 3.6532（降 0.160；前 1000 步降 0.114，2500→5000 只降 0.017，接近走平）；best.pt 第 4000/5000/4500 步（3.6422/3.6486/3.6495）；种子极差约 0.01；自动保护未触发，每步中位 0.346 s。两批回齐后写 README。
- 2026-11-27 00:3xZ **正式训练完成**（D119）：6 个运行（A/B × s0–s2）都练满 5000 步，stop=max_steps，rc 0。第 2 批 3 个 B 23:49–00:28Z（38.7 min）。花费本单 9.45 美元（CPU 0.08 · H100 5.66 + 3.71），累计 23.08 美元。大总管本机核：取回包解出 6 个 best.pt 的 sha256 与清单 _tmp/20261126-trainer-formal/batch2/trainer-formal-ckpt-manifest-20261127T002828Z.txt 全一致；best：A-s0 4000 步 3.6422 · A-s1 5000 3.6486 · A-s2 4500 3.6495 · B-s0 4000 3.6418 · B-s1 5000 3.6439 · B-s2 4000 3.6527（开发份 hybrid，起点 3.8132）。检查点留盘 /workspace/runs/exp025-formal/。下一步：按 eval/cloud-run.md 评测。
- 2026-11-27 trainer 判 6 个运行都训好（规则：5000 步开发份读数 + best.pt 在）；开发份 B−A 各点 ±0.002 内，种子极差 0.008–0.025 → 分不出 A、B。换线 feat/trainer-formal-results，--continue 重开：写读数 · 改执行单第 6 条 · 开「训练慢」issue · 本机量 B 新增部件离初值多远。
- 2026-11-27 人定 D123：评测 3 台 CPU 机先后开，最坏约 1.92 美元。
- 2026-11-27 大总管验收 PR #234（只改文档与读数 json，脚本以 .txt 存）：pytest 500 过 · 2 跳过，无本机路径。发现：B 的条件调制层练完仍恒等（喂全零梯度为 0），B 实为「A + 时间注意力」，拿掉注意力输出变 2.4–3.0%（9.8 s 示例录音）。evalcmp PR #235（执行单改 3 台 · B 读法 · $OLD）。evalrun 副本已建并编译。
- 2026-11-27 01:42Z 评测机 1 begw6apbx1rtl4 开机（时限 5.5 h，D123）。
- 2026-11-27 评测关口 2 过：6 个 best.pt sha256 对、6 个导出对拍过、原版 sha 对；账本起点 calls 3171 · spent 0.297；EVAL_COMMIT 2a07e8ed；准备 8 min（估 40）；回归检查开始。
- 2026-11-27 PR #234 · #235 CI 过后合并。
- 2026-11-27 02:21Z 大总管轮换（人点头）：旧会话 439efe9c 上下文约 488k，写交接页 state/handoff/coordinator.md，--retire 改名 noise-canceling-meta-old，开 vdn:coord2 新大总管（固定名 noise-canceling-meta）。
- 2026-11-27 02:23Z 新大总管（vdn:coord2，noise-canceling-meta）接班：核对 4 条线与交接页一致；关旧窗口 vdn:coord。评测机 1 在跑回归检查。
- 2026-11-27 02:38Z cloudrun：评测回归检查过（8259 对数值都在容差内，判定 · 阈值 · 否决 0 处变化；识别 0 次 0 美元；47 min，估 45）。原版成绩单 02:38Z 开跑。
- 2026-11-27 大总管收训练对照评审（docs/reviews/train-vs-skills-20261126/，人已回「好」）：评测照跑不改；派 trainer 换线 feat/trainer-train-logs 加裁剪占比 · 裁剪前梯度范数 · 开发评估存 wav（交代 _tmp/20261116-b19/trainer-train-logs.md，等它回「可以关」）；学习率 1e-3 · 放宽裁剪 · 衰减短跑（约 6 运行 × 1000 步，花 H100）等 7 份成绩单后再议，先过开训前清单、人点头。
- 2026-11-27 trainer 回「可以关」→ 换线 feat/trainer-train-logs（origin/main），删已合并 feat/trainer-formal-results，--continue 重开（加裁剪记录 · 开发评估存 wav）。
- 2026-11-27 trainer（会话名改为 noise-canceling-trainer-cf）报到：issue #236；新小模块放裁剪统计（clip_frac · clip_n · gn_pre_median · gn_pre_max，按记录点区间）与开发份前 4 段 wav（16 位 16 kHz，dev_audio/step-XXXXXXX/，首次另存带噪 · 干净参照）；train.py 只接几行，不改配置结构、不碰 loader.CODE 与评测；交 pi，先红后绿，codex 1–2 轮。
- 2026-11-27 人要求今晚全部收工（allenchen-1b 转达）：大总管发收工单 _tmp/20261116-b19/wrapup-20261127.md 给 4 个手下（停 pi · 提交推送 · cloudrun 原版成绩单 30 min 内跑完就取回、跑不完就取回已出部分后停 job 删 pod，确认云上 0 台 · 交接页 · 回「可以关了」）。窗口由人关。
- 2026-11-27 evalcmp 可以关了：exp/025-eval-cloud de988bf7 已推（#235 已合并，这个提交只改交接页，比 main 多 1 个、未进 main）；无 pi、无后台；evalrun 停在 2a07e8ed。
- 2026-11-27 traindata 可以关了：feat/data-batch5 a78a3cdc 已推（交接页改成现状；比 main 多 2 个只改交接页的提交，未进 main，下次一起合）；pi 全退。
- 2026-11-27 trainer 可以关了：feat/trainer-train-logs fd14a9e8 已推，未开 PR；#236 修 codex 第 1 轮（2 严重 2 次要）做到一半，WIP a3b22d05；test_trainlog 18 过，全套未跑；pi 全退（含 trainer-b5-pin），pi 花 0.0324 美元。
- 2026-11-27 cloudrun 可以关了：exp/025-cloud-baseline 855ccda9 已推；评测机 1 已停已删，大总管亲跑 rp.py spend：open_pods 空，合计 23.35/100 美元（评测机 1 花 0.21）；识别 calls 3171 · 0.297 不变。原版离线推理 43 min 未完（估 10，慢 4–5 倍），部分结果取回 eval-formal-m1-partial.tar.gz（14cdf91b…）。机 2、3 没开。登记待定 12-1（重算机数，可能 4 台）· 12-2（#233）。
- 2026-11-27 收工：4 个手下都「可以关了」，全部已推、pi 全退、云上 0 台；大总管交接页已写。窗口由人关。
- 2026-11-30 新大总管会话（noise-canceling-meta）接班：读交接页；实测 rp.py spend 云上 0 台、累计 25.18 美元 / 100（网络盘存储费每天约 0.6 在涨）。人回「开始」。
- 2026-11-30 --continue 重开 vdn:cloudrun（只重算评测机数 · 时限 · 花费，先报不开机，交代 _tmp/20261116-b19/msg-resume-cloudrun-20261130.txt）与 vdn:trainer（续 #236 ①–⑤，pi 上限 0.5 美元，交代 msg-resume-trainer-20261130.txt）。evalcmp · traindata 未重开（等成绩单 / 待命）。
- 2026-11-30 trainer 报到（noise-canceling-trainer-53）：无残留 pi；分支与远端一致 fd14a9e8；负载 2.2、无 heavy.lock；照交接页 ①–⑤ 续做 #236。
- 2026-11-30 cloudrun 报重估（提交 53b69bb9，交接页末节）：更正每模型离线推理 89–103 min（1451 文件 · 17412 s 音频）；成绩单约 65 min（推断）。甲 4 台先后约 20 h、最坏 2.65 美元、机 2/3 不满足余量；乙 7 台（先 4 台同时离线推理，再 3 台成绩单）约 12 h、最坏 3.91 美元；识别约 7200 次 0.69 美元（推断）。建议乙，待人定（12-1）。
- 2026-11-30 人定 D124：评测用方案乙（7 台，先同时 4 台），转 cloudrun 开机。
- 2026-11-30 大总管验收 PR #238（#236 训练记录）：独立副本 93de20fe，pytest 520 过 2 跳过，31 错全在 test_losses_parity（副本未编 Rust 对拍驱动，PR 未改损失）；验收命令 rc 0：dev_audio ref 8 · step-10/20 各 4，16 个 wav 全 16000 Hz PCM_16，5 条训练行带 4 项、clip_n 和 20，与 trainer 自报一致；改动文件 ≤515 行。等 CI（macos）后合并。
- 2026-11-30 PR #238 CI 过（macos，17 min）→ 合并 cd124f19，#236 关；vdn:trainer 已关。下一步等 cloudrun 评测（D124）。
- 2026-11-30 02:01Z cloudrun 开 D124 第一段 4 台（pp7jmrv8y82opq 原版续跑+a-s0 4.5 h · bfn1q3l9u0of0b a-s1+a-s2 5.75 h · vwh7dlr58nfg6a b-s0+b-s1 5.75 h · 9b4d83alp3zh8k b-s2 3 h），只做离线推理；第一段最坏约 2.32 美元；盘剩 32 GB（7 份离线输出约 8 GB）；开第一台时接口报错一次，重试开出。
- 2026-11-30 实测 rp.py spend：4 台开着，累计 25.51 美元。cloudrun 报意外：原版续跑被离线脚本环境指纹拒（宿主内核 6.8.0-138 → -147），第七节同 run-id 续跑走不通；机 2–4 开头脚本一行错白跑 <1 min 已修。大总管定（不加机、不超 3.91）：原版换 run-id formal2，机 1 跑完 a-s0 后整份重跑（约 1.7 h），剩余时限 < 2.2 h 则停下报；formal1 留盘不用；补执行单第七节；给 evalcmp 开 2 个 issue（指纹含内核版本 · onnxruntime 线程按宿主核数，疑为 11-27 负载 330 的原因，推断）。
- 2026-11-30 cloudrun 补执行单第七节（1ae53aa1，先合了一次 main）；开 #239（指纹含内核版本）· #240（onnxruntime 线程数）给 evalcmp；机 1 保护就绪，a-s0 预计 03:45Z 完，离自删 06:12Z 剩约 2.4 h（推算）。
- 2026-12-01 03:32Z 机 1 a-s0 离线推理完（1451 文件，5380 s，rc 0）；剩约 2.65 h > 2.2 h，按定开原版 formal2（off1c-20261201033253-c1d647），推算约 05:03Z 完、余约 1.1 h。其余 3 台在跑。
- 2026-12-01 第一段进度（cloudrun 实测）：机 4 b-s2 04:12Z 完（7761 s，比 a-s0 慢约 43%，原因未查），0.30 美元，已删；机 1 原版 formal2 05:01Z 完（5316 s），0.40 美元，已删；机 2 a-s1 · a-s2 05:05Z 完（约 92 · 91 min），0.41 美元，已删。5/7 完成，只剩机 3（b-s0 · b-s1）。累计 26.77 / 100 美元。日志在 _tmp/20261201-cloudrun-eval-formal/jobs-m*/。第二段按 D124 已批，大总管告知 cloudrun 照开、每台开机报一句。
- 2026-12-01 06:18Z 第一段全完：机 3 b-s0 · b-s1（约 129 · 126 min）完，已删；7 份离线输出各 1451 文件、0 半成品（实测）。第一段机器费 1.66 美元；累计 26.93 / 100，0 台开着。发现：B 组三个都约 126–129 min，A 组与原版约 89–92 min，B 模型本身慢约 40%（实测，原因未查；疑与时间注意力有关，推断）——关系到实时性，成绩单回来后一并议。机 5 开机被拒（US-MO-1 4 核 CPU 机缺货，未花钱），cloudrun 每 5 min 重试、最多 1 h，开不出来再报。
- 2026-12-01 机 5 06:19–10:09Z 重试 12 次全被拒（US-MO-1 cpu3c 缺货），本机休眠拖长间隔；0 台，累计 27.01（存储费）。大总管定：12:15Z 再试一轮（caffeinate 防休眠）；并行只读查同机房有货 CPU 机型与价格，若合计最坏仍 ≤ 3.91 美元，交 pi 把机型做成可配（带测试）后开，超线报人；不换机房。
- 2026-12-01 10:20Z cloudrun 只读查：US-MO-1 任何 CPU 机型都没货（开机目录为准；datacenters 接口写 HIGH 不可信），H100 有货但成绩单 7 份 6 h+ 远超线。cpu3g 0.16/h 时合计最坏 3.78 ≤ 3.91（推算）。大总管定：改为先查开机目录、有货再开，最多等 12 h（caffeinate）；cpu3g 先有货则交 pi 做机型可配再用；12 h 无货报人，附只读评估：不开 pod 取下离线输出（网络盘 S3 接口）改在别处打分的可行性与花费。
- 2026-12-01 10:16Z cloudrun 按开机目录查货开始（每 5 min，至约 22:16Z，caffeinate），旧重试已停；首查无货。S3 备选只读评估：US-MO-1 支持、不用开机、要人在控制台建 S3 密钥、7 份约 7.8 GB / 约 1 万文件按份取；本机打分另要查输入齐否与识别账本搬法。已让它把评估当场提交进仓库。→ 已提交 17bc9603（cloudrun 交接页末节「12-01 10:20Z 等货规则 · 备选评估」），已推。
- 2026-12-01 12:04Z 机 5 开出（cpu3c），开机检查用了训练线「盘剩 ≥30 GB」（实剩 24），带自动删机，12:07Z 被删（0.007 美元）——cloudrun 失误。成绩单线约 10 GB，够。12:08Z 重新等货（--min-free-gb 10、不自动删）。目录 10:41–10:51Z、11:44–11:59Z 显示有货但开机被拒，窗口很短。大总管定：查询间隔改 1 min、有货连试；教训写进交接页与执行单第七节（门槛按任务分，检查不过先报不自动删）。累计 27.06，本次评测机器费 1.67。
- 2026-12-01 约 12:15Z 等货改每 1 min 查、有货连试 3 次（隔 10 s，开前查 0 台），最多 12 h；教训进执行单第七节与交接页（1ffa99ed，已推）。
- 2026-12-01 12:16Z 机 5 开出（o2y7aznhco2k57，cpu3c，5.5 h，约 17:46Z 自删），检查 10 GB 线过（剩 24 GB）；12:20:55Z 原版成绩单开跑（formal2 输出，card1-20261201122053-9313bd），起点识别 0 次；推算约 13:15Z 出，核识别次数（约 1030 正常，>1600 停）后接 a-s0 · a-s1。
- 2026-12-01 13:14Z 原版成绩单完（RUN=20261201-122056-exp025-orig，1059 次识别 · 0.1017 美元 · 54 min · 480 行 · rc 0）；推算 7 份识别约 0.71 ≤ 1.2。13:14:55Z 机 5 开跑 a-s0 · a-s1（card2-20261201131453-78c9d9），约 15:03Z 完。大总管定：机 5 再加跑 a-s2（剩余 < 86 min 则不开）；机 6 跑 b-s0 · b-s1 · b-s2（5.5 h），不开机 7。
- 2026-12-01 14:3xZ 人嫌慢。大总管问 cloudrun 能否并行：账本跨机文件锁（MooseFS）未验证，改用机 6 独立账本 + 事后合并（只改云端脚本、不改仓库代码），每份闸门 0.16 美元兜底，7 份最坏 1.12 ≤ 1.2；机器费合计最坏约 3.01 ≤ 3.91（推算）。大总管批：机 6 现在等货，开出即与机 5 并行跑 B 组 3 份；补快照 sha256 · 合并前后核对 · 429 超 20 次降 2 片。
- 2026-12-01 机 6 等货开始；独立账本脚本 ecard-alt.sh 上盘（69a2dca7…）；今日识别 2492 次全 200、0 次 429。③ 改：429 超 20 次则机 6 跑完当前份不开下一份，剩余待机 5 完后续跑（4 片写死、改 2 片会废缓存）。大总管同意。
- 2026-12-01 14:30Z 机 6 开出（q6xpwzjlf1cl8n，cpu3c，约 20:00Z 自删，盘剩 21 GB）；14:41:20Z b-s0 成绩单开跑（m6b0-20261201144119-1b1cab），独立账本 /workspace/asr-ledger-m6/；快照主账本 688fb5ef…（5929 次 · 0.562164）· 机 6 起点 ce77686e…（892edd10）。每份一个任务。机 5 a-s0 · a-s1 约 15:03Z 完。累计 27.37，2 台开着。
- 2026-12-01 15:01Z 机 5 a-s0（1058 次 · 0.1013 · 51 min）· a-s1（1031 次 · 0.0990 · 55 min）成绩单完，rc 0；主账本本批 0.3022 / 1.2。15:01:25Z 机 5 开跑 a-s2（card3-20261201150123-5055e2），约 15:55Z 完。并行以来 531 次请求全 200、0 次 429。机 6 b-s0 约 15:35Z 完。3/7 份已出。
- 2026-12-01 15:48Z 机 6 b-s0 完（1049 次 · 0.1007 机 6 账本 · 67 min，比机 5 慢约 25%，原因未查）；15:48:16Z 开 b-s1（m6b1-20261201154815-298a90）。并行以来 2320 次请求、0 次 429；识别合计约 0.40 / 1.2。4/7 份已出。大总管定：机 5 完 a-s2 后剩 ≥ 86 min 就接跑 b-s2（主账本），机 6 完 b-s1 即删；否则照原计划。
- 2026-12-01 15:56:48Z 机 5 a-s2 完（1051 次 · 0.1010 · 55 min）；15:57Z 机 5 开 b-s2（card4-20261201155658-77a123，按 106 min 严线过），约 16:52–17:04Z 完；机 6 完 b-s1 即删。识别合计约 0.50 / 1.2。5/7 份已出。大总管重开 evalcmp 预备判读。
- 2026-12-01 cloudrun 写好账本合并脚本 merge-alt.py（5f1e89fe…，假账本 4 项测过）：先删机 6，机 5 完 b-s2 后在机 5 上合并核对再删。大总管同意，要求两个云端脚本存档 + sha256 进交接页 + 执行单第七节记一句。
- 2026-12-01 5 个云端脚本进 git：docs/experiments/exp025-gtcrn-train/eval/cloud-scripts-20261201/（535524cc · 68845bc1，已推），大总管核 SHA256SUMS。
- 2026-12-01 ⚠️ 16:23Z 两本识别账本 json 同时变 0 字节（推断网络盘写满，配额 200 GB、已用 176–179），闸门停了机 5 b-s2 与机 6 b-s1；明细 .calls.jsonl 完好；5 份成绩单（原版 · a-s0..2 · b-s0）完好；本批识别 0.439 + 0.10。大总管定：拷证据回本机 → 只读查盘、只删已核的中间 .shards（不够 10 GB 停，删 formal1 问人）→ 快照 + 明细重建账本并合并 → 删空转机 5、b-s1 · b-s2 在机 6 重跑（装不下另等货）→ 给 evalcmp 开账本原子写 issue。
- 2026-12-01 第 0 步完：证据拷回 _tmp/20261201-cloudrun-eval-formal/ledger-incident/（sha 已记）；账本可精确重建（与 3 个已知读数对上）：合并后 9398 次 · 0.895188，本批识别 0.5978 / 1.2。⚠️ 网络盘现在写任何文件都是 0 字节（报已用 184/200，推断平台配额已满）——重建 · 合并 · 重跑都要等写入恢复。大总管定：删空转机 5；du 同时只读查扩盘到 250 GB 的价钱；两条路（删中间 .shards / 扩盘）一起报，未回前不删不扩。
- 2026-12-01 cloudrun 报：只删 .shards 仅几十 KB；du 前 10 大 train-raw 61.6 · shards 41.4 · repo-2a07e8ed 21.1 · uv-cache 10.3 …；旧 repo-* 约 20 GB。机 5 已删（0.51 美元），#241 已开。人定 D125：扩盘到 250 GB。
- 2026-12-01 D125 落地：pi（cloudrun-cap250，0.0052 美元）改 VOLUME_MAX_GB=250 + 1 条测试（8fc84532 · 0472f179），cloudrun 重跑 148 过；扩盘 200→250 成功，机 6 写 20 字节读回一致（写入恢复）。本机演练重建合并：主 7755 次 · 0.737460，机 6 新增 1643 · 0.157728，合并 9398 · 0.895188。下一步在盘上重建合并、重跑 b-s1 · b-s2。
- 2026-12-01 17:46Z 账本恢复：重建后读回（主 7755 · 0.737460；机 6 7572 · 0.719892），merge-alt 合并主账本 9398 次 · 0.895188，明细 8225 行，sha a883078f…，备份 before-merge-20261201T174603Z；本次识别 0.598 / 1.2。b-s1 17:46Z 在机 6 重跑（主账本），约 18:54Z 完。b-s2 等货开机 7（独立账本 asr-ledger-m7，起点 a883078f…），机器费合计约 3.2 ≤ 3.91（推断）。
- 2026-12-01 17:55Z 机 7 开出（dsfi24oki0alb7，最晚 20:29Z 自删，盘 184/250）；18:04Z 首启闸门 5 s 内未写起点即退（未调识别，推断冷启动慢），18:05Z 重启，b-s2 在跑。b-s1（机 6）· b-s2（机 7）预计约 19:00Z 完。
- 2026-12-01 b-s1 重跑完（RUN 20261201-174643-exp025-b-s1，480 段 · 64 min · 650 次 · 0.0627，缓存省了约 400 次），机 6 删（0.52）；主账本 10048 次 · 0.957588。只剩机 7 b-s2。累计 28.34 / 100。6/7 份已出。
- 2026-12-01 b-s2 完（RUN 20261201-180546-exp025-b-s2，65 min · 1056 次 · 0.1014），机 7 账本自洽。主账本（b-s1）少记 2 笔（明细 652 行 vs json 650 次，挂 3 笔预留 0.000288），推断同机 4 片并发丢更新。大总管定 A：以明细为准补 +2 · +0.000192 · 清预留，记 adjustment，再合并机 7（应 11106 · 1.058156 · 9933 行）；取回 7 份成绩单并把小文件提交进 docs/…/eval/results-20261201/；删机 7 确认 0 台；补进 #241。7/7 份已出。
- 2026-12-01 账本补齐 + 合并机 7：11106 次 · 1.059156（更正 1.058156 为加错）· 9933 行；本次识别 0.762。7 份取回 _tmp/20261201-cloudrun-eval-formal/cards/（126 文件 59 MB）。⚠️ b-s1（20261201-174643）作废：第 0、1 片 halted「写不了账本：No such file」，只核约 270/360 段，退出码 0 未拦住（cloudrun 前报「完」有误）；其余 6 份核过。大总管定：删机 7、等货开机 8 重跑 b-s1（新 RUN），加 halted / 段数检查并回补 6 份；6 份小文件先提交 results-20261201/（作废那份放 void/），转 evalcmp 先比 A 组与原版。
- 2026-12-01 19:16Z 机 8 开（xy17lra1ofmb5c，最晚约 21:52Z 自删），重跑 b-s1；机 7 删（0.16）。完整性检查回补 7 份：6 过、旧 b-s1 不过（实测）。
- 2026-12-01 6 份好成绩单进 git（exp/025-cloud-baseline docs/…/eval/results-20261201/，3248f2aa · 5dd4cbf1；作废 b-s1 在 void/；card-check 6 过 1 不过）；新脚本存档 + #241 补评论。大总管转 evalcmp（noise-canceling-evalcmp-15）先出原版 vs A 组，再补 B 组。
- 2026-12-01 evalcmp 判读原版 vs A 组（exp/025-eval-cloud docs/…/eval/judge-20261201/README.md，25f4201e）：vdn-eval accept 总判「不过」。ESTOI 4 目标场景 +0.006~+0.015（线 +0.010，只会议室过且 s0/s2 不确定）；音质 SCOREQ −0.042~−0.060、DISTILL −0.009~−0.068（线 +0.050），会议室 · 换乘大厅 3 行 3 种子都退；BGSTAB 上界 +2.85~+3.83 dB 超线 +2.0；吃字否决 68→60 但新增 8 段 → 不过；音色 · 电平 · 覆盖 · 非目标过；延迟 · 起音判不了。480 段 × 3 种子，合成集，人耳未测。B 组等 b-s1。
- 2026-12-01 evalcmp 列出吃字新增 8 段（3abd06c7）：4 段 3 种子都新增（car-passenger-s02-mba · car-passenger-s05-mba · meeting-room-s04-ext · street-outdoor-s05-mba，推断非识别抖动）；cafe-s01-mba 最像抖动；翻转率未实测。抽听建议原版 vs a-s1 前 4 段。codex 等 B 组后一起审。
- 2026-12-01 机 8 开机检查 du 超 600 s 未完。大总管定：不重跑 du，写读 1 MB 文件核 sha256 + 主账本可解析、预留 0 后开 b-s1；du 换 df / 加时限记进交接页。
- 2026-12-01 19:28Z b-s1 第三次在机 8 开跑（RUN 20261201-192756-exp025-b-s1），约 20:35Z 完；开跑前 1 MB 写读 sha 1263a2cc… 一致、主账本 11106 · 1.059156 · 预留 0。

## 当前大事（2026-12-01 起，b20）：exp025 训练为什么没赢原版——找原因

人问「是数据的问题还是哪里的问题」，同意查，并要查文献与工程博客。批次 `_tmp/20261201-b20/`。b19 评测收尾（b-s1 第三次重跑、B 组判读、codex）继续由 cloudrun · evalcmp 做完。

| 手下 | 线 | 管的实体 | 状态 |
|---|---|---|---|
| trainer | 步长 / 裁剪 + 损失压噪 · #243 · `exp/026-train-diag` · `../noise_canceling-trainer` | 训练器 · 训练损失 · 检查点 | 已报到（noise-canceling-trainer-92）；指出 Adam 会抵消裁剪的整体缩放，「步长太小」可能不成立，要实测 |
| traindata | 训练数据 vs 评测集分布 · #244 · `exp/026-data-vs-eval` · `../noise_canceling-traindata` | 训练数据集 · 混音配方 · 评测集（只读） | 已报到（noise-canceling-traindata-8c），先盘本机分片 |
| 子代理 | 调研 036 文献与工程博客 · #242 · `research/036-finetune-failure` · `../noise_canceling-lit036` | 调研 036 | 后台在跑 |
| evalcmp | B 组判读后顺带：非目标场景变化 · 识别翻转率 | 成绩单 · 评测器 | 待 B 组 |
- 2026-12-01 调研 036 回（子代理，e3bbbed0，32 来源 / 14 读原页）→ PR #245（Closes #242）。头号嫌疑：随语音起伏的增益 / 背景泵吸（推断）；其次损失依赖电平 + 数据分布、学习率不衰减、未回放 DNS3 遗忘（作者建议原:新约 2:1）、评测偏差。V1 泵吸检查转 trainer；V2 电平对齐重打分 · V3 配对区间 · 识别翻转率转 evalcmp。
- 2026-12-01 evalcmp 排 V3（不花钱）· V2（本机重生成原版 + a-s1 输出、电平对齐 -23 LUFS 后打 SCOREQ/DISTILL，不识别）· 翻转率（约 120 次 ≈ 0.012 美元）。大总管定：本机识别用独立账本 _tmp/20261201-b20/asr-ledger-local/（起点 11106 · 1.059156，上限 0.1），cloudrun 下次开机合并；V2 注明本机环境与云上不同。
- 2026-12-01 ⚠️ 更正（evalcmp 实测，ce34bc48 V3）：BGSTAB「+2.9~3.8 dB」是区间上界不是差值，差值均值 -0.22~+0.97，全 480 段含 0 → 背景稳定未测到变差（规则上仍不过）。确认：SCOREQ -0.078~-0.085 · DISTILL -0.037~-0.043 真降；ESTOI +0.006~0.007 真涨低于线；吃字新增 8 段与种子间波动 6–8 段分不开。已让 036 子代理改文、告 trainer 改前提。大总管此前对人说「背景声更不稳定 2.9–3.8 dB」有误，已向人更正。
- 2026-12-01 036 按更正改完（0c5191da，已推）：原因重排为 电平依赖损失 > 遗忘 > 响度改变打分 > 压噪激进/泵吸 > 学习率不衰减。PR #245 待 CI。
- 2026-12-01 traindata 交 PR #246（Closes #244，34916575）：数据缺口主要在成分——训练每段只 1 个保留说话人、评测会议室 32 段全 2–3 人；RIR 训练 99.5% 模拟 vs 评测 100% 实测；home-quiet · phone-booth 无训练噪声池；中文 0% vs 12.5%；SNR/电平中位差 0.4–1.5 dB，但评测 17.1% 超出训练范围（高端，训练最高 15 dB）；评测单独加突发声 / 旁人说话，训练没有。全为推断因果。大总管验收：独立副本 unittest 28 过；文件 ≤531 行；关键数与 data.md 一致；等 CI。待人：F-5 会议室「近处几人都留」（评测已按此出、训练没按此练）。
- 2026-12-01 7 份成绩单齐、全过完整性检查（b-s1 第三次 RUN 20261201-192756-exp025-b-s1，1049 次，4 片各 360 段）；机 8 删，0 台；累计 28.62 / 100。本次评测机器费 3.05 / 3.91、识别 8984 次 0.862 / 1.2（实测）。仓内 results-20261201/（e0dfcf37）。转 evalcmp 补 B 组；让 cloudrun 开 PR、清 pi。
- 2026-12-01 PR #245（036）合并；cloudrun 交 PR #247（exp/025-cloud-baseline，27 提交 · 35 文件，148 测试过，无 >1 MB 文件、无密钥），pi 已清，窗口已关；#246 · #247 等 CI。
- 2026-12-01 evalcmp B 组判读（eac94d75）：B vs A 机判不过——各指标差 -0.007~+0.003，V3 全在 B 种子间差以内；吃字新增 6 段落在波动里；B = A + 时间注意力，没带来改善（实测）；B 离线推理慢约 40%。V2（实测）：A 比原版响 3.9 dB；SCOREQ 对齐电平后降幅 -0.050 → -0.019（区间含 0），约六成是电平造成；DISTILL -0.036 与电平无关。下一步翻转率 → codex。
- 2026-12-01 trainer 交 PR #249（Closes #243）：A-s1 不是压得更狠而是更轻——停顿帧压噪 原版 21.6 → A-s1 13.1 dB、目标人声 原版 −7.6 → A-s1 −3.2 dB（8/8 段，实测）；音质降最可能因残余噪声变多（推断）；泵吸 V1 不支持；真数据 1506 训练行全被裁，但 CPU 实验里裁剪未把 Adam 步子缩到 1/5（实测一次）。听测 4 对在 _tmp/20261201-b20/listen/（只 wav），答案表在仓库 builds/listen-20261201a/。大总管验收：独立副本 48 过，文件 ≤412 行；trainer 窗口关。等 CI。
- 2026-12-01 ⚠️ 更正（evalcmp，codex 第 1 轮后补对照，实测）：V2「SCOREQ 降六成是电平造成」错——只调 A 到原版同段电平，差值 -0.050 → -0.061，区间 [-0.088, -0.036] 不缩小；音质降不能用变响解释。codex 另 3 条已改（0730bc13）：B 组 canteen DISTILL 三种子都小退；吃字翻转只作描述，4 段列为优先核验（共用一次原版识别，可能共同对照偏差）。已让 036 子代理在新分支 research/036-correction-v2 更正。
- 2026-12-01 PR #246（数据对比）CI 过 → 合并 7194be5d。#247 CI 被取消（macos:cancelled，非失败）已重跑；main 上 319049ce 那次也是 cancelled。#249 · #250 排队。
- 2026-12-01 PR #247（评测收尾）合并 ccbb8098；#250（036 第二次更正）合并 178313f1；main 7194be5d CI 过。#249 CI 又被取消（15 min 处 cancelled），已重跑。清 lit036b 与验收副本。
- 2026-12-01 PR #249（训练诊断）合并 9010e831，#243 关。evalcmp 交 PR #251（判读全套，codex 4 轮停止线）：退回补 v2/v3 测试。本机识别账本合并、#239–#241、du、CI 取消记入 backlog；521 补评论进 #241。
- 2026-12-01 人定 D126（会议室只留主说话人）· D127（暂停 B）· D128（先做不花钱的准备）。PR #251 大总管复跑 7 过、CI 过 → 合并。exp026 汇总 docs/experiments/exp026-train-diagnosis/summary.md。b20 诊断这件大事收口。
- 2026-12-01 人定 D129（四个方向同时试，含认人 GTCRN），计划 docs/plan/015_four-directions.md。大总管轮换：写交接页，开新会话做 b21。

## 下一件大事（b21，2026-12-01 起，新大总管接）：四个方向同时试（D129）
计划 `docs/plan/015_four-directions.md`；交接 `state/handoff/coordinator.md`。b20 诊断收口：手下全关、云上 0 台、累计 28.67 / 100 美元。
