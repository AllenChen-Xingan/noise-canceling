# 评审记录 011：训练记录两样（#236，feat/trainer-train-logs）· codex

- 对象：`origin/main...HEAD` 的 diff（`trainlog.py`、`train.py` 接入、`tests/test_trainlog.py`、README）
- 输出与日志：主仓 `_tmp/20261116-b19/codex-trainlogs/`

## 第 1 轮（gpt-6-astra，medium，只读沙箱）：P0×0 P1×2 P2×2

| 编号 | 内容 | 处理 |
|---|---|---|
| 第 1 轮 #1 P1 | soundfile 写盘失败抛 `LibsndfileError`（RuntimeError 子类），`except OSError` 接不住，会停训练 | 属实（本机查 soundfile 0.14.0 的继承链）。交 pi fix2：只在写文件处接 `(OSError, sf.SoundFileError)` |
| 第 1 轮 #2 P1 | 存音频不认停下请求，且排在存 best.pt 之前 | 属实。fix2：传 `tick_stop`，每批、每个文件前查；挪到 `dev_eval()` 最后 |
| 第 1 轮 #3 P2 | 停下时最后一段裁剪窗口没记 | 属实。fix2：循环结束时补记一行 `clip_tail` |
| 第 1 轮 #4 P2 | 「被裁」判据与 torch 不一致：torch 乘 `min(1, max_norm/(norm+1e-6))` | 属实（本机读 torch 源码）。fix2：按同一系数判 |

**收工时的状态（2026-11-27，已过时，见下）**：fix2 先红测试已提交（2e620755）；修复改动 pi 做到一半被停，trainer 代提交为 WIP（a3b22d05）。WIP 上 `tests/test_trainlog.py` 18 过；`test_train.py` 与全套没在 WIP 上跑，先红是否每条都由修复转绿未逐条核；README 措辞未改；第 2 轮未跑。

**11-30 续做**：WIP a3b22d05 四条都已改全（读 diff 核过）。先红测试 2e620755 在带 .git 的复制件上 10 败 8 过，覆盖四条；HEAD 上 test_trainlog + test_train 40 过；README 改为按 torch 系数判被裁，并写上 `clip_tail` 行和存音频排在 best.pt 之后、认停下请求。本机 CPU 小训练重跑：dev_audio 两个评估目录各 4 个、ref 8 个，16 kHz PCM_16；5 条训练行 `clip_n` 之和 20，没有 `dev_audio_error`。

## 第 2 轮（gpt-6-astra，medium，只读沙箱）：P0×0 P1×0 P2×2

| 编号 | 内容 | 处理 |
|---|---|---|
| 第 2 轮 #1 | 停下请求只在写增强文件前查，参照的 noisy / clean 照写 | 属实。pi fix3：每写一份之前都查（2d68d383）；先红测试 038bb0ef 数总写入次数 |
| 第 2 轮 #2 | 训崩（非有限数）停下时，窗口里已跑完的几步没记 | 属实。fix3：`except G.NonFinite` 里先记 `clip_tail` 行，再存现场（b861f7d5）；出坏读数的那一步本来就不进窗口 |

trainer 在带 .git 的复制件上复现：038bb0ef 上这两条红（2 败 18 过），HEAD 上 test_trainlog + test_train 42 过。

## 第 3 轮（gpt-6-astra，medium，只读沙箱）：P0×0 P1×0 P2×2

| 编号 | 内容 | 处理 |
|---|---|---|
| 第 3 轮 #1 | 参照文件的 `Path.exists()` 在写盘异常处理之外，目录无权限时可能抛错停训练 | 属实（读代码），未实测。按停止线留作待办，开 #237 |
| 第 3 轮 #2 | 交接页还写着 11-27 的「做到一半」 | 属实，当场改了交接页的状态和下一步 |

第 2、3 轮连续无 P0/P1，达停止线。
