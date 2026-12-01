# 现状页 · cloudrun（批次 20261116-b19 · issue #158）

> 分支 `feat/cloud-runpod` · worktree `../noise_canceling-cloudrun` · 大总管 `noise-canceling-e1`
> 管的实体：RunPod 账号与密钥 · 网络存储盘 · 云训练机

## 做到哪
防忘删机两层已做完并实测（机器内自删 1 次成功；本机看门狗起停正常）；纯 CPU 机器支持已写好未开机，等大总管放行报价。累计花费约 0.83 美元（上限 60）。

## 下一步
1. 等大总管放行 CPU 下载机；补账单金额（billed_usd）
2. 自审 + codex 评审；开 PR（Closes #158）前报大总管

## 待人拍板
- （无）

## 流水
- 2026-11-16 报到；读交代、common.md、compute.md、D96–D99、两个浏览器 skill
- 2026-11-16 Chrome 新标签开 RunPod，停在注册页，请人注册（经大总管）
- 2026-11-16 读 RunPod API v2 规范（openapi.json，sha256 前 16 位 41f48a46a68fd023）：有 exec 接口可直接在机器里跑命令，不需要 SSH
- 2026-11-16 写 cloud/：config.py（正本）· rp_client.py · ledger.py · rp_ops.py · rp.py · probe_remote.py · probe_urls.txt · costs.tsv · README.md · tests/（假 API，28 条全过）
- 2026-11-16 人注册好；已登录，余额 0 美元。跳过了页面上的「把这行粘进你的 AI 代理」引导（页面内容，不照做）
- 2026-11-16 低余额提醒：控制台默认已开（余额低于 5 美元每天提醒一次）→ 交代第 3 条满足，未改设置
- 2026-11-16 API key 表单：名字 vdn-train；只勾 Pods 读写 · Volumes 读写 · Billing 读 · Catalog 读 · Account 读；停在 Create 前
- 2026-11-24 大总管：key 已存（限权）、已充值 100 美元；D101 改 L4 · US-MO-2、上限 60 美元
- 2026-11-24 config.py 改 L4 · US-MO-2 · 0.69 美元/时 · 上限 60；加「目录价高于预期 1.2 倍不开机」；测试 30 条全过
- 2026-11-24 在 US-MO-2 建网络盘 mq9446qc8j（150 GB）
- 2026-11-24 试开 L4：开机成功，但 exec 被拒（403，限权密钥不能在机器里执行命令）；finally 已删机，花费约 0.0002 美元
- 2026-11-24 人换全权限密钥；L4 再开报「no longer any instances available」，按交代停下（未换卡）
- 2026-11-24 D102 改 H100 · US-MO-1 · 4.39 美元/时 · vCPU 下限 8；加 volume-delete 命令与测试（31 条全过）
- 2026-11-24 删空盘 mq9446qc8j，在 US-MO-1 建 bzpbedqdsi（150 GB）
- 2026-11-24 试开 H100 j44z387wj7wqvl 9 分 5 秒，约 0.66 美元：exec 可用；vCPU 26（cgroup 22.1）；内存 251 GB；OpenSLR 0.43–1.39 MB/s，Zenodo 25.6 MB/s；容器到时限被平台重启、照常计费；已删机，云上无残留机器
- 2026-11-24 大总管 noise-canceling-33（重启后）要求：两层防忘删机 · OpenSLR 下载方案报价
- 2026-11-24 写 watchdog.py：本机看门狗（登记表 .watch/，caffeinate -i，空表即退出）+ 机器内自删（平台注入的 RUNPOD_POD_ID / RUNPOD_API_KEY，只删自己）；delete_pod 统一注销登记；cloud/.gitignore 忽略 .watch/
- 2026-11-24 实测自删：H100 7mfuc62ykdmrm3 设时限 108 秒，约 108 秒后自己消失（接口 404）；机器内确有 RUNPOD_API_KEY、RUNPOD_POD_ID（只看了变量名）；补记删机，约 0.15 美元；看门狗随后自行退出
- 2026-11-24 查 CPU 目录：US-MO-1 cpu3c 库存 HIGH，0.03 美元/核/时；OpenSLR 28 页面无 MD5、无美国镜像（主链接即 trmal，另有 elda、CN magicdatatech）
- 2026-11-24 加 --cpu（cpu3c × 4 核，挂同一块盘）与测试；测试共 44 条全过
- 2026-11-24 大总管放行 CPU 下载机（cpu3c，US-MO-1，最长 6 小时）；读了 traindata 的 cloud_steps.sh、fetch.py、sources.json（A1–A5 + E2 共约 18.1 GB）
- 2026-11-24 开 CPU 机 vggy9ggvbi3h1p（4 核，0.12 美元/时）；发现 RUNNING 后容器还要约 1 分钟才能 exec（409），加 wait_exec_ready 与测试
- 2026-11-24 传 traindata 仓库包（git archive fc37e9ba，22 MB，sha256 核对一致）；装 aria2/unzip/curl；setup 通过
- 2026-11-24 test：2 个模块导入失败（rooms.py 缺 EARLY_REVERB_MS / early_rir，只在 evalcmp 分支有）→ 停下报大总管，等选 A（跳过继续下载）或 B（等合并重跑）
- 2026-11-24 发现：网络盘 df 显示集群总量 158 TB，看不到 150 GB 配额，fetch.py 查盘无效（已报，请转 traindata）
- 2026-11-24 大总管选 A：test 时跳过 test_gpu_mix、test_mix_loader，原因是 early_rir 未合入（evalcmp 未合进 main），下载不依赖它们；盘量用 du -sh /workspace 盯，超 120 GB 停
- 2026-11-25 00:21Z：第一批 A1–A5 + E2 共 21 包 18.15 GB 下完（aria2c，大包 4.4–5.2 MB/s），全过 unzip/tar 检查与 fetch.py 核对、已解压；/workspace 33 GB。E3 三个文件第 8 次才过 Wikimedia 429，sha256 与 sources.json 一致。两份 fetched.json 取回到主仓 `_tmp/20261124-cloudrun-fetched/`，读数已发 traindata（它已合并第一批，提交 7bffd12e）。CPU 机 vggy9ggvbi3h1p 已删（估 $0.29），账上 0 台机器；累计约 $1.15 / 上限 $60（账单数据晚约 1 小时，待补实扣）。
- 2026-11-25 上午（tmux 退出后 --resume）：大总管 noise-canceling-df 已删机 8mnlr0uvh5pu4a（split 失败 rc=1：OpenSLR28 的 RWCP_type4_rir_000l.wav 不在任何 rir_list；素材上传停在约 650 MB）。账本核对无误，累计 1.26 美元，平台 0 台。codex 第 2–4 轮的 P1 已修到能落代码的程度，78 条测试过；反复提的三件残余风险交大总管裁决（记录 cloud/reviews/codex-review.md）。等 traindata 修 split 后再开机：重跑 split→shard→register→pack，素材续传 4 路、分批前台跑、先核云上已有块。
- 2026-11-25 03:20Z 前后：第二台 CPU 机 e49nwj60n7hfpg 上做完 traindata 六步（build 49349c158a4defdc）、exp013 云上 build aa9f（与本机 6323 只差浮点舍入，改用 6323 音频）、评测素材 3485 个与 6323 音频 5020 个上传并逐个核对、inputs-verify「原料全对」。已删机，账上 0 台，累计 1.52 美元。
- codex 评审跑到第 14 轮：第 13、14 轮连续无 P0/P1，满足停止线；P2 留 #163–#167、#169、#171。95 条测试全过；与 main（971c7eec）合并无冲突。等大总管放行开 PR（Closes #158）。
- 2026-11-25 下午到晚上（分支 exp/025-cloud-baseline）：
  - CPU 机换镜像 `rust:1.99.1-trixie`（`config.CPU_IMAGE`，钉 digest）。原因：旧镜像 Ubuntu 22.04 的 glibc 2.35 链接不了 vdn-eval 的 ort。新镜像冒烟四样都过：python3、机器内自删、put-secret 假值、编译。
  - H100 冒烟：甲段在 CPU 上全过（122 过、1 跳过）；乙段第 1 步 overfit 一项不过，按收尾取回后删机，交 trainer。
  - 基线 480 段：main 27d2808a 跑完（08:11Z）。识别因一次超时被账本标「待核」后停发，只覆盖 189 段，不一致率 23.6%。结果在 `baseline/runs/20261125-053026-e5sjgks999cqbf/`（2a22515e）与主仓 `_tmp/20261125-cloudrun-baseline/run480/`。
  - 本机睡眠约 10 小时，期间机器到 6 小时时限自删；看门狗晚记账，估价偏高约 0.27 美元。
  - 账上 0 台，累计估 3.22 美元。待命：等 evalcmp 核结果、清 review、补跑识别，然后一起收尾；分支先不开 PR。
- 待办（大总管 2026-11-25 记）：每份仓库各带约 8 GB 的 .venv 是浪费；正式训练前改成一份共享 venv（整包或按 requirements 的 sha256 命名），所有副本共用。与「venv 整包解到容器盘」（装环境分步计时之后）一起做。
- 2026-11-26：派 pi（cloudrun-venvcache，花 0.0162 美元）写了 `cloud/remote/venv_cache.sh`（共享 venv）与 `cloud/remote/fetch_archives.sh`（边下边记 md5），各带测试；验收时打回 1 条 P1（GNU mktemp 不认 `-t` 无 X 模板）和 3 条 P2，修后 132 条测试全过，已合入本分支。还没上云实跑。
  - pi 写的代码 = 提交 ec06f94e..0f91ec80（3 个：ec06f94e、881e5dda、0f91ec80），署名 `Agent: pi`、`Model: deepseek-v4.1-flash-1017-fast`；在 pi 自己的分支 w/cloudrun-venvcache 上提交，快进合入，没被 hook 改署名。以后派 pi 照此记提交号范围；我验收后的提交加一行 `Code: pi (<模型名>)`（大总管 c4 2026-11-26 定）。
- 2026-11-26：派 pi（cloudrun-diskcheck，花 0.0083 美元）给 preflight 加网络盘余量检查：少于 30 GB 不开训练（`config.MIN_FREE_GB`，配额读平台接口）。pi 提交 56086350..1fac34b9（2 个，带 Agent: pi），快进合入；140 条测试全过。
- 2026-11-26：派 pi（cloudrun-fetchnomd5，花 0.0057 美元）给 fetch_archives.sh 加「md5 未知」写法：md5 栏写 `-` 时必须给字节数，只按字节数判，md5 与 sha256 都记进 checksums.txt（mode=bytes-only）。供 BUT ReverbDB（上游没发校验值）用。pi 提交 c8b8a839..46b504ff（2 个），快进合入；145 条测试全过。

## 2026-11-26 01:20–03:30Z（cloudrun）
- 第二批登记：build 6173bf9ca6a6e143，traindata 核过、已进仓。机器 g1wyqz5tsvqvia 已删，约 0.16 美元。
- BUT ReverbDB：字节数 9308593693 · md5 3ad91777… · sha256 d0d14cdd…（网络盘 archives/checksums.txt）。解出 wav 12307 个、txt 1748 个，占 23 GB。压缩包按 c4 的决定删了。
- 识别补跑：480 段已合并，calls +1953，spent +0.1875 美元，吃字有值的段数 82 → 452。取回到主仓 _tmp/20261126-asr-rerun/rerun-20261126-013313/。机器 glx9kkda13gckv 已删，约 0.17 美元。
- 第三批（代码 7badd9a1）：筛查结果 C236 keep 32/620，不到一半，按规则停了，等 traindata 定。机器 jm4m7pg5zmif3n 还开着。first-batch 没删（D112 的条件是第三批成功）。
- 小错：第一次开识别补跑时，提交号是手敲的，敲错了；脚本在 checkout 那一步就停了，没花识别费。以后提交号一律用 git rev-parse 取。
- 03:40–04:27Z 第三批续跑（代码 b81a9645，机器 byvkixm3sfzju6，约 0.09 美元，已删）：只登记 R112，得 build 10aa3a9fb8cef48f（valid，12 个场景）；包 sha256 e8c5c3d0…。C236 诊断 10 条：电平起伏中位数 7.46 dB，频谱峰多在 250 Hz。3 段 C236 按 D113 取回主仓 _tmp/20261126-c236-listen/，不进仓。盘 168 / 200 GB；first-batch 等 traindata 通知后按 D112 删。
- 待办（D112 条件已满足，traindata 核过 build 10aa3a9f）：下一台批下来的机器开机后先做：取回 /workspace/shards/first-batch 的 build 小文件（不含音频）到主仓 _tmp → 删 first-batch → 报盘余量。batch2 不动。删前已问 trainer 有没有在用。下一台训练机开机前必须先删（盘 168/200，剩 32 GB，门槛 30）。c4 会话已不在，开机要新大总管批。
  - trainer 回（2026-11-26）：没有任何运行、脚本、配置在读 first-batch。提到它的只有历史冒烟命令和 smoke_reports/。正式训练的分片路径还是占位，不会指向它。删除前的依赖检查已完成，只差开机。
- 2026-11-26 07:5xZ：派 pi（cloudrun-cap100，花 0.0076 美元）按 D115 把 `config.SPEND_CAP_USD` 从 60 改 100，带测试。pi 提交 4eb3dd62..8121f8c0（3 个，带 Agent: pi），快进合入；README 和 plan-eval-baseline 里的 60 美元由我改；147 条测试全过。
- 2026-11-26 07:38–07:45Z：按 D112 删 first-batch（机器 3h08g5wq4xr6fp，约 0.014 美元）。删前取回 index.json（sha256 dbfa14f1…）和 66 个 tar 的清单与 sha256，放在主仓 _tmp/20261126-first-batch-small/。盘 168 → 153 / 200 GB。
- 2026-11-26 07:48–08:48Z 第四批 A 段（代码 249875ca，机器 sm5qjwcfp8slir，约 0.12 美元，已删）：C236 单音全量 first_only 331 · later_too 289，按 D114 不用；办公室 4154 条 none 3840 · later_too 313；按 traindata 定，每次布置取 01、11、21 三个麦克风位置，共 402 条，筛查 keep 390。结果放在主仓 _tmp/20261126-cloudrun-batch4/（sha256 7df39381…）。另回 traindata：CochlScene 的 Restaurant、Cafe 没解压，压缩包已删，重下约 54 GB。
- 待办：B 段（traindata 给提交号后）重打全部分片约 +23 GB，跑完约 177 GB，会低于 30 GB 开训门槛。开训前先由大总管或人定删 batch2 还是 batch3（D112：batch2 留到第一个正式运行过开发份检查）。
- 开训清单第 8 项（花费重估，按 PR #194 实测，对上限 100 美元）：新 build 出来后做。
- 2026-11-26 14:44–16:08Z 第四批 B 段（机器 p8wburmyl2jz6o，约 0.18 美元，批 ≤0.24，已删）。第一次用代码 a632a660，停在切分：仓里已有的 but-reverbdb-silence 切分表不许覆盖。输出留在网络盘 /workspace/out/batch4b-try1-a632a660。traindata 改用新来源名 but-reverbdb-silence-b4（254ebece），我在同一台机器上重跑：
  - 测试全过；切分 584 / 78 / 66，dev 4 个单元 104 个文件，4 间房各 1 个；分片 2458 秒。
  - 6 个 build 都是 valid，交集都是 0：基线 bc0e9e7b566421f0，另外 5 个是 10ebb73b、36ea9561、574ef5c7、748aee58、966a229d。
  - 打包 sha256 a2b67102…，取回到主仓 _tmp/20261126-cloudrun-batch4b/，校验一致。
- 同一台机器上按 D116 删 batch3（build 10aa3a9f 的分片）。trainer-0e 确认没有依赖。删前取回 93 个文件的名字、字节数和 sha256，共 21.6 GB；index.json 的 sha256 是 b56737da…，放在主仓 _tmp/20261126-batch3-small/（tar sha256 c5e07426…）。盘 176 → 156 / 200 GB，剩 44 GB，过开训门槛。batch2 不动。
- 大总管固定名改为 noise-canceling-meta（人定），以后只报这个名字。trainer 现名 noise-canceling-trainer-0e。
- 累计花费 8.97 / 100 美元，云上 0 台机器。
- 待办：等 trainer 的正式训练命令。开 H100 前做开训清单第 8 项（花费重估），报 meta 批，并要人点头。
- 2026-11-26 18:00–19:21Z 跑 plan-h100-b4（main 98f1cf32，meta 批：甲段 ≤0.1 美元，乙段 1.2 小时、≤7 美元）：
  - 甲段：CPU 机 60b5a4pkpzjzlq，0.05 美元。前提 2、3、4 都核过。测试 500 条通过、跳过 1 条；known-dev-cpu.json 的 sha256 是 d480a196…。
  - Room112 单音补测：248 条，none 210 · later_too 38；jsonl 的 sha256 是 8efa7d68…，已发 traindata。traindata 据此出了第五批。
  - 乙段：H100 o1hkngnpduv1jb，4.32 美元。冒烟 pass（197 秒）；speed-B 299 秒，speed-A 216 秒，两个 dev_gate 都是 0；续训核对 max_abs_diff 是 0。
  - 消融 7 组都是退出 0：每批耗时 535 / 536 / 352 秒。每批 3 个运行在同一个 job 里用后台进程同时跑。
  - 结果在主仓 _tmp/20261126-trainer-b4/（O 包 e6925628…，ablation 包 8aa73703…）。trainer-da 跑了 judge，退出 0。
- 19:22Z 开第五批的 CPU 机 r5i6id8wqrx7tv（批 ≤0.3 美元，2 小时后自删），代码 0466bd88。第 6 步只取回 batch4 的校验值，删不删要等人定。
- 累计花费 13.40 / 100 美元。trainer 现名 noise-canceling-trainer-da。
- 2026-11-26 19:22–20:23Z 第五批（代码 0466bd88，机器 r5i6id8wqrx7tv，0.13 美元，批 ≤0.3，已删）：
  - 测试 483 条通过、跳过 6 条；单音合并核对逐字节一致，keep 188。切分 563 / 78 / 87，4 间房在 dev 里各 1 个。
  - 6 个 build 都是 valid、交集都是 0：基线 df759bb8d606a209，另外 5 个是 4bff0eef、84b1b7ed、94b873a1、cd7a4d17、d09858dd。
  - 打包 sha256 92e922be…。结果在主仓 _tmp/20261126-cloudrun-batch5/。
- 按 D118 删 batch4（trainer-c6 确认没有依赖）：删前取回 index.json（311134757bf6…，和 bc0e9e7b 的记录一致）、94 个分片的 sha256、du 22289901880 字节，打包 sha256 aa74b90d…。盘 181 → 160 / 200 GB，剩 40 GB。网络盘上只剩 batch2、batch5。
- ⚠️ trainer 的 formal.yaml、ablation.yaml 还指着 batch4，formal-runs.yaml 还钉着 bc0e9e7b。trainer 改指第五批之前，不用这几份配置开机。
- 累计花费 13.55 / 100 美元，云上 0 台机器。现名：traindata-75、trainer-c6、大总管 meta。
- 待办：等 plan-h100-formal.md。开 H100 前做开训清单第 8 项的花费重估，报 meta 批，并要人点头。

## 2026-11-26 正式训练甲段（CPU 机）超时 · 教训

- 第一台 CPU 机 w3hx88oodste3e（时限 0.5 小时，0.061 美元）：formal check 过、输出目录不存在、盘剩 40 GB；单元测试实测 1015 s（执行单估 301 s，慢 3 倍多），CPU 参照没算完，机器到时限自删。
- 补跑 2drq1wolg6m8or（大总管批 0.4 小时，最坏约 0.06 美元）：只跑 formal check · CPU 参照 · 量盘，用网络盘上已装好的代码和环境（脚本 scratchpad/formal/fa2.sh）。
- **教训（大总管定）：机器时限按实测最慢的那次加 50% 余量来定，不按执行单的估时。** CPU 机的速度每台不一样；单元测试那一步已见过 301 s 和 1015 s 两个数。

## 2026-11-27 正式训练 6 个运行练完（D119 · D122）

- 代码 main 7b52d395，build df759bb8（/workspace/shards/batch5），CPU 参照 known-dev-cpu.json sha256 f1e3b394…
- H100 机 1 frjhmmbgot6ry1（1.9 小时时限，5.66 美元）：冒烟 pass（412 s），A、B 的 dev_gate 都 pass；第 1 批 3 个 A 全 0，36.1 分钟。剩余约 48 分钟 < 51.5 分钟，照 D122 不发第 2 批。
- H100 机 2 rj7o1e6mblb9hj（1.5 小时时限，3.71 美元）：第 2 批 3 个 B 全 0，38.7 分钟。
- 这一单合计 9.45 美元（CPU 0.08 + H100 9.37）；累计 23.08 美元 / 100。云上 0 台，盘用 163 GB、剩 37 GB。
- 检查点全留在 /workspace/runs/exp025-formal/<运行>/ckpt/（step-0005000.pt、best.pt），sha256 清单：主仓 _tmp/20261126-trainer-formal/batch2/trainer-formal-ckpt-manifest-20261127T002828Z.txt；包在 batch1/、batch2/，校验和一致。没有 ONNX。
- 这台 H100 比 2026-11-26 那台慢 1.4–2 倍（冒烟 412 vs 197 s）；fbrun.sh 会自动发第 2 批，这次先杀了它的总控进程、改用 fbwait.sh 逐批发。下回脚本自带「剩余时间不够就不发」的判断。
- batch2 仍保留，等第一个正式运行的开发份检查过（D112）再删。

## 2026-11-27 03:30Z 收工：评测（D123，三台）做到哪 · 新会话从这里接

**现状**：云上 0 台（`rp.py spend` open_pods 为空，`reap` 显示云上没有）。累计 23.35 美元 / 100（机器 22.42 + 网络盘 0.93）。识别账本 calls 3171、spent_usd 0.297396、reserved 0、无待核（和本批起点相同，本批还没花识别费）。

**评测机 1 begw6apbx1rtl4（已删，0.21 美元）做完的**：
- 准备 8 分钟：$OLD-merged/clips.jsonl = c00ed213… 对上；6 个 best.pt sha256 全对；6 个导出对拍全过；原版 384e2c68… 对上；official-recheck 8bf8f721…（与原版不同，只记）。批次起点 batch-start.json = calls 3171 / spent 0.297396。
- 回归检查过：parity 8259 对在容差内；判定 · 阈值 · 否决 0 处变；识别 0 次；47 分钟。RUN=20261127-015114-regress-gtcrn。
- 原版 exp025-orig：探针声明延迟 256；离线推理跑到每片约 160 段时按收工停（4 片约 1.3 倍实时，远慢于执行单估的 10 分钟；机器 load average 约 330）。成绩单没开始，没花识别费。
- 部分结果已取回：主仓 `_tmp/20261127-cloudrun-eval-formal/eval-formal-m1-partial.tar.gz`（sha256 14cdf91b…），含回归成绩单、6 份对拍报告、SHA256SUMS、账本快照、pod 日志。

**网络盘上留着（别删）**：`/workspace/repo-2a07e8ed`（代码 · .venv · `_tmp/eval-formal/onnx/` 7 个 ONNX + batch-start.json · 回归 runs）、`/workspace/runs/exp025-formal`（trainer 要求评测完前不删）、`_tmp/exp016/exp025-orig/formal1/` 原版离线输出的一部分、batch2（D112）。盘约剩 36 GB。

**下一步（要大总管重新批开机；D123 的机 2、机 3 先不开）**：
1. 读：`docs/experiments/exp025-gtcrn-train/eval/cloud-run.md`（main 2a07e8ed）· 主仓 `_tmp/20261126-evalcmp-to-cloudrun/brief.md` · 本节。
2. 脚本存档在主仓 `_tmp/20261127-cloudrun-eval-formal/scripts/eval/`（vars.sh · lib-card.sh 由执行单第四节原样抽出 · e1prep.sh · e1regress.sh · emodel.sh · epack1.sh）；scratchpad 那份可能被清。
3. 续跑机 1 剩的：开 CPU 机后先 `put` 上述脚本到 `/workspace/out/eval/`、`put-secret` 送 OPENROUTER_API_KEY，然后 `bash emodel.sh exp025-orig exp025-orig.onnx`（离线同一 run-id formal1，已写的段会跳过），再 `bash emodel.sh exp025-a-s0 exp025-formal-A-s0.onnx`。不用重跑 e1prep 和回归（都在盘上）；但新机器要先 `apt-get install libssl-dev`，vdn-eval 已在 /workspace/cargo-target。
4. **重估时限**：离线推理实测约 1.3 倍实时、每片 120 段约 40–50 分钟（不是 10 分钟），每个模型再加成绩单约 55 分钟（推断）。三台分法要按这个重算，可能要 4 台，先报大总管。
5. 原版成绩单跑完先核识别次数（约 1030，超 1600 停）。

## 2026-11-30 评测重估（不开机，等大总管 / 人批）

**更正 11-27 收工那节第 4 条**：「每片 120 段约 40–50 分钟」是错的。离线推理每个模型要处理 1451 个文件（480 段 × mix 和 clean 各 1，476 段有 bg，15 段 trunc），共 17412 秒音频，每片约 363 个、4353 秒音频【读 `_ext.py` 和 clips.jsonl 算出】。

**用到的数**
- 离线推理每片 1.22–1.42 倍实时【实测，11-27 机 1，4 片同时跑，机器 load 约 330】→ 每个模型 89–103 分钟【由实测推算】；原版已写约 641 个，还剩约 56%，约 50–58 分钟【推算】
- 成绩单（带识别）每个模型约 65 分钟【推断】：执行单推断 46–49 分钟；同类的回归那份执行单估 34–35 分钟、实测 47 分钟（1.36 倍），按同比例放大
- 每台开机、装 libssl、送密钥、传脚本约 10 分钟，打包取回约 10 分钟【实测 + 推断】；代码、vdn-eval、Python 环境、7 个 ONNX、回归结果都在网络盘上，不重做
- 加余量：按实测最慢那次加 50%：离线 103 × 1.5 ≈ 155 分钟，成绩单 65 × 1.5 ≈ 98 分钟，一个模型约 4.2 小时
- CPU 机每小时 0.12 美元【上一单的账】；最坏 = 价 × (时限 + 5 分钟)
- 识别：每份约 1030 次【推断，执行单】× 每次 0.000096 美元【实测】，7 份约 7200 次、约 0.69 美元，上限 1.2 美元不变

**方案甲：少开机但慢（4 台，一台接一台）**
| 机 | 跑哪几个 | 预计 | 时限 | 最坏 |
|---|---|---|---|---|
| 1 | 原版（续）+ a-s0 | 4.9 h | 5.75 | 0.70 |
| 2 | a-s1 + a-s2 | 5.5 h | 5.75 | 0.70 |
| 3 | b-s0 + b-s1 | 5.5 h | 5.75 | 0.70 |
| 4 | b-s2 + 前面没跑完的 | 2.9 h | 4.5 | 0.55 |
- 机器费预计约 2.20 美元，最坏 2.65 美元；从开机到全部出结果约 20 小时，还要加上换机的间隔
- ⚠️ 机 2、机 3 只比预计多 5%，**不满足「实测最慢加 50%」**。跑不完的那份照执行单第七节带缓存挪到下一台（离线已写的文件也会跳过），很可能还要第 5 台

**方案乙：多开机但快（7 台，两段）**
- 第一段：4 台同时开，只做离线推理。离线不碰识别账本，同时开不会抢账本；每个模型写自己的目录
  - 机 1：原版（续）+ a-s0，预计 2.4 h，时限 4.5；机 2：a-s1 + a-s2，预计 3.0 h，时限 5.75；机 3：b-s0 + b-s1，同机 2；机 4：b-s2，预计 1.7 h，时限 3.0
- 第二段：成绩单一台接一台（要用识别账本，不同时开），每台 3 份：机 5：原版 + a-s0 + a-s1，时限 5.5；机 6：a-s2 + b-s0 + b-s1，时限 5.5；机 7：b-s2，时限 2.0
- 每台都满足「实测最慢加 50%」
- 机器费预计约 2.40 美元，最坏约 3.91 美元；从开机到全部出结果约 12 小时
- 要人点头的地方：第一段 4 台同时开，改了 D123 的「先后开」（理由：离线不碰账本）

**两个方案都一样的**：原版那份成绩单先跑，跑完先核识别次数（约 1030，超 1600 就停）；跑完一份就报 evalcmp、抄送大总管。网络盘存储每天约 0.6 美元另算，乙方案少开约 8 小时，存储费差别很小。累计 25.18 美元，乙方案最坏加到约 29.1 美元，上限 100 美元。
**建议（待定）**：乙。它是唯一满足余量规则的方案，还快约 8 小时；比甲最坏多 1.26 美元。

## 12-01 10:15Z 评测第一阶段完成 · 第二阶段开不出机器

- 第一阶段离线推理完成（实测）：7 份输出各 1451 个文件，0 个半成品，在网络盘 `/workspace/repo-2a07e8ed/_tmp/exp016/exp025-<模型>/`。原版在 `formal2`，其余 6 个在 `formal1`。原版的 `formal1` 是 11-27 中断的那份，留着不用。
- 用时（实测）：原版 89 分钟，A 组 90–92 分钟，B 组 126–129 分钟。B 组每个模型都慢约 40%，是模型本身的问题，不是机器问题。原因未查。
- 机器费（rp.py 估算）：4 台共 1.66 美元（机 4 0.30、机 1 0.40、机 2 0.41、机 3 0.55）。日志在主仓 `_tmp/20261201-cloudrun-eval-formal/jobs-m{1,2,3,4}-*/`。
- 第二阶段（成绩单）脚本已传到网络盘 `/workspace/out/eval/ecard.sh`（sha256 2ff0f108…），用法 `bash ecard.sh exp025-orig:formal2`。识别账本没动过：3171 次，0.297 美元。
- 机 5 开不出来：06:19–10:09Z 试 12 次，平台都回 US-MO-1 机房没有 4 核 CPU 机（cpu3c）。没建机器，没花钱。已报大总管：A 再等 · B 同机房换机型（要改 config.py）· C 换机房（不建议）。默认 A，约 12:15Z 再试一轮。
- 累计花费 27.01 / 100 美元，0 台开着。

## 12-01 10:20Z 等货规则 · 备选评估

- 10:16Z 起每 5 分钟查一次开机目录（`/v2/catalog/cpus?product=POD`），最多 12 小时（到约 22:16Z），用 caffeinate 包住。cpu3c 有货就开机 5；只有 cpu3g 有货就停，交 pi 做「机型可配」（大总管定）。脚本在草稿区 `stockwait.py`。
- 机房目录（`/v2/catalog/datacenters`）写着 US-MO-1 有货，但开机被拒，不可信；有没有货以开机目录为准。


来源：RunPod 官方文档 https://docs.runpod.io/serverless/storage/s3-api（读文档）。没动手、没建密钥、没花钱。

### 能不能取
- 能（读文档）：网络盘的 S3 接口不用开机，只要一把 S3 密钥。US-MO-1 在支持名单里，地址 `https://s3api-us-mo-1.runpod.io/`。
- 密钥要人去控制台建：Credentials 页 → 「S3 API keys」→ 新建。这把密钥和现在的 RunPod 密钥是两把。建密钥属于「建凭据」，要人点头、由人自己建。值不进聊天，只报位数。
- 量（推算）：7 份 × 1451 个文件 = 10157 个；每份约 17412 秒音频。按 16 kHz 单声道 32 位浮点算，每份约 1.1 GB，7 份约 7.8 GB。
- 坑（读文档）：一个目录超过约 1 万个文件或 10 GB 时，列目录会慢或失败；`sync` 在 1 万个文件以上不可靠。我们每份是一个目录，1451 个文件、约 1.1 GB，应该在线内（推断）。按份逐个取，不用一次 sync 全部。第一次列目录会慢，因为要现算校验值。

### 花费
- S3 接口本身：文档写「不影响计价」。下载流量费文档没写，未确认。
- 网络盘存储照旧，约每天 0.6 美元（实测）。

### 取下来以后在哪打分
1. **本机**：不花机器钱。但成绩单除了这 7 份输出，还要评测集音频、旧缓存（`OLD` 下 4 片识别缓存）、两个评分模型、编译好的 `vdn-eval`。本机有没有齐，未查。
   - 7 份成绩单按每份约 55 分钟算（推断），本机要约 6.5 小时，算重活：要占 heavy.lock，受本机负载上限管。
   - 识别调用照常走识别账本。账本在网络盘上，要先取下来、跑完再放回去，否则账本会分叉。这点要大总管定。
2. **别的机房开 CPU 机**（如 US-CA-2，现在 cpu3c 有货）：要新建网络盘、上传输出和全部输入、重新编译。新盘存储另算，准备约 1–2 小时（推断）。比本机复杂，不建议。

### 建议（待大总管定）
如果 12 小时内 US-MO-1 还没货，先请人建 S3 密钥，按份把 7 份输出和识别账本取到本机主仓 `_tmp/`，核文件数和 sha256。本机打分前先查评测输入是否齐。机器费 0 美元。

## 12-01 12:15Z 教训：开机检查删掉了缺货期开出的机器

- 12:04Z 开出机 5（53rshxix1mlg7s），12:07Z 被我的开机检查删掉：盘剩 24 GB < 训练线 30 GB，且我带了 `--down-on-fail`。花 0.007 美元，丢了开机机会。
- 以后：成绩单机用 `--min-free-gb 10`，不自动删机，检查不过先报。已写进执行单第七节。
- 等货查询改成每 1 分钟一次，有货时连试 3 次（大总管定）。12:15Z 起重新等，最多 12 小时。

## 12-01 14:41Z 第二段改并行：机 6 用独立识别账本（大总管批）

- 机 5（o2y7aznhco2k57，12:16Z 开，约 17:46Z 自删）：原版成绩单完（识别 1059 次，0.1017 美元，54 分钟）；在跑 a-s0、a-s1，之后加跑 a-s2（要在 16:19:51Z 前开跑，否则留给机 6）。
- 机 6（q6xpwzjlf1cl8n，14:30Z 开，约 20:00Z 自删）：跑 b-s0、b-s1、b-s2，每份一个任务。用独立账本 `/workspace/asr-ledger-m6/asr-openrouter-ledger.json`、工作目录 `_tmp/eval-formal-m6/`，脚本 `/workspace/out/eval/ecard-alt.sh`（sha256 69a2dca7…）。
- 开跑前快照（14:41Z）：主账本当时的副本 `/workspace/asr-ledger-m6/main-at-copy.json` sha256 688fb5ef309561069327a56dee8e4072ad94842f34cc2c49ca6ad186a37940c7（calls 5929，spent 0.562164，在途预留 0.000144 属机 5）；机 6 账本起点 sha256 ce77686e0e9b086bc94f82bea2675098c5c1cf7934ad1e03b5c35a0de84d2ceb（同上，在途预留清零）。
- 合并（两台都完、0 台在开时做）：主账本 += 机 6 终值 − 起点（calls 5929，spent 0.562164），记一条 adjustment；机 6 逐笔明细追加进主明细。合并前后核次数与金额，差一笔就停下报大总管。
- 限流退路：两本明细里状态码 429 合计超 20 次，机 6 跑完当前这份就不开下一份，剩下的等机 5 完后续跑。
- 花费上限靠每份 0.16 美元的闸门兜底：7 份最坏 1.12 < 1.2。机器费本次评测最坏约 3.01 美元（3.91 线内）。

## 12-01 16:10Z 本次云端脚本存档

存在仓库 `docs/experiments/exp025-gtcrn-train/eval/cloud-scripts-20261201/`（以 `.txt` 存，带 `SHA256SUMS` 和 README；主仓 `_tmp/20261201-cloudrun-eval-formal/scripts/` 另留一份，`_tmp` 不进 git）；网络盘上的同名脚本在 `/workspace/out/eval/`。

| 文件 | 用途 | sha256 |
|---|---|---|
| `eoff.sh.txt` | 第一段离线推理（`RID` 选 run-id） | f7894172cf2f08c428c42fcb791628f9d43a02d63c92b169b7a81177ed28e7d8 |
| `ecard.sh.txt` | 第二段成绩单，记主账本 | 2ff0f108bbc06e5bb29b962201a4ed7fe68e546b03eb763d31c475e8227fcc0f |
| `ecard-alt.sh.txt` | 第二段成绩单，独立账本（`ALT=m6`） | 69a2dca7fe3ee1e1e2348ede4999f5cbb89a9508cd87791658039568c3aae1d8 |
| `merge-alt.py.txt` | 独立账本合并回主账本，合并前后复核 | 5f1e89fecb176d87a14c941284ba1427628374f24e0bb71aefa435feb300f82b |
| `stockwait.py.txt` | 等 US-MO-1 CPU 机有货再开机 | a72bf9caccab0d091bafd2d0012d6a40918e17f56b75e7c627de923e5e870163 |

`merge-alt.py` 本机测过 4 项（假账本）：预演 · 正式合并（13 次 / 1.3 美元 / 13 行 + adjustment）· 有在途预留拒绝 · 次数与明细不符拒绝。

## 12-01 16:23Z–18:06Z 网络盘到配额，账本变 0 字节；扩盘 250 GB 后重建、合并、重跑（大总管定，人批 D125）

- 现象（实测）：16:23Z 主账本和机 6 账本 json 同时变 0 字节，b-s2（机 5）和 b-s1（机 6）的闸门读账本报错后停下。之后在网络盘上写任何文件都得到 0 字节，写操作本身不报错。原因（推断）：平台配额满了，du 只看到约 184 GB。评测代码要改的地方开了 issue #241（写账本前读回校验）。
- 证据：主仓 `_tmp/20261201-cloudrun-eval-formal/ledger-incident/`。网络盘上的 0 字节文件已改名为 `….json.zero-20261201`，没有删。
- 扩盘：pi（cloudrun-cap250，花 0.0052 美元）把 `config.VOLUME_MAX_GB` 改成 250，提交 8fc84532、0472f179，148 条测试全过。17:4xZ `rp.py volume-resize --size 250`，盘费每月多约 3.5 美元，扩了就不能缩。之后在机 6 上写小文件、读回，一致（实测）。
- 重建（`rebuild-ledger.py`，存档在 `cloud-scripts-20261201/`）：快照 + 快照之后逐笔明细的 booked_usd。先只核对，再写，写后读回。主账本 7755 次 0.737460 美元，两个独立快照（批次起点 3171 次、14:41Z 副本 5929 次）算出来一致。机 6 账本 7572 次 0.719892 美元。
- 合并（merge-alt，17:46Z）：主账本 9398 次 0.895188 美元，明细 8225 行，sha256 a883078f…；备份 `….before-merge-20261201T174603Z`。本次评测识别费累计 0.598 美元。
- 重跑：b-s1 在机 6 用主账本，17:46Z 起跑。b-s2 在机 7（dsfi24oki0alb7，17:55Z 开，最晚 20:29Z 自删），用独立账本 `/workspace/asr-ledger-m7/`，起点 = 合并后的主账本（9398 次，sha256 a883078f…）。两份都完后用 merge-alt 合并，起点 json 是 `/workspace/asr-ledger-m7/main-at-copy.json`。
- 坑：机 7 第一次启动（18:04Z）时，闸门 5 秒内没写下起点，脚本就不开跑；没有发识别调用。推断是新机冷启动慢。手动跑一次闸门正常，18:05Z 重启后正常。
- B 模型比 A 慢：离线推理 126–129 分钟，A 模型 89–92 分钟；成绩单 b-s0 67 分钟，原版 54 分钟（实测）。

## 12-01 19:10Z–19:28Z b-s1 作废、账本补齐、6 份提交、机 8 重跑 b-s1（大总管定）

- b-s1 第二次跑（`20261201-174643-exp025-b-s1`）作废：第 0、1 片识别中途停了（`meta.asr.halted`=「写不了识别费账本：No such file or directory」），各核 271/270 段，应为 360 段；退出码却是 0。主账本同时少记 2 笔、挂 3 笔预留。推断同机 4 片并发写网络盘上的账本，锁不可靠；已补进 #241。
- 账本：`reconcile-ledger.py` 以明细为准补齐（+2 次 +0.000192 美元，预留清零，kind=reconcile-to-details，有备份），再 merge-alt 合并机 7：11106 次 1.059156 美元，明细 9933 行。本次评测识别费 0.761760 美元。
- 新增完整性检查 `card-check.py`：各片 halted 为空、没有 error、120 段、识别核 360 段，合并后 480 行、单一系统。回补跑 7 份：6 份过，b-s1 不过。以后每份成绩单跑完都要过这条检查才算完。
- 6 份好的已提交 `docs/experiments/exp025-gtcrn-train/eval/results-20261201/`，作废的在 `void/`；完整取回件在主仓 `_tmp/20261201-cloudrun-eval-formal/cards/`。
- 机 7 19:1xZ 删（0.16 美元），机 8（xy17lra1ofmb5c，19:16Z 开，最晚约 21:52Z 自删）19:28Z 开跑 b-s1 第三次。
- 坑：机 8 开机检查里 du 扫整个网络盘，超过 600 秒没完（机 7 用了约 9 分钟）。大总管定这次不重跑：先写 1 MB 文件、在机上和本机分别核 sha256 一致，主账本能解析、预留为 0，就开跑。**以后**：开机检查的查盘改用平台配额接口或 df，或给 du 加时限；先记在这里，不改代码（大总管定）。

## 12-01 19:28Z–20:50Z：b-s1 第三次跑完，7 份齐，机 8 已删

- 实测：b-s1 第三次跑（RUN `20261201-192756-exp025-b-s1`，机 8）用时 4587 秒，识别 1049 次；完整性检查过（480 行，4 片都没停发，每片 360 段）。
- 实测：主账本 12155 次 1.159860 美元，预留 0，次数 − 明细行数 = 1173 不变。本次评测识别费合计 8984 次 0.862464 美元（上限 1.2）。
- 成绩单进 `docs/experiments/exp025-gtcrn-train/eval/results-20261201/`（7 份 + void 1 份，SHA256SUMS 16 行全核过）。完整取回件在主仓 `_tmp/20261201-cloudrun-eval-formal/cards-b-s1-r3/`（tgz sha256 6df1a640…，含机 8 的 /root/jobs）。
- 实测：机 8 已删（0.178 美元）；`rp.py spend` 显示 0 台在开，总花费 28.6151 / 100 美元。第二段（12-01 12:04Z 起）机器费 1.38 美元，加第一段离线 1.66 美元共 3.05 美元（上限 3.91）。
- 待办（不改码）：开机检查的 du 在 250 GB 网络盘上超 600 秒，应改成 df 或加时限。
- 待办：`pi-worker clean cloudrun-cap250`（旧 worktree 与分支 `w/cloudrun-cap250` 还在）。
