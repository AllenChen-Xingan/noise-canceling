# 评审记录 001：exp026 训练诊断（#243）· codex

- 对象：`origin/main...HEAD` 的 diff（诊断脚本与测试、读数 JSON、答案表、`trainer.md`）
- 输出与日志：主仓 `_tmp/20261201-b20/codex-exp026/`

## 第 1 轮（gpt-6-astra，medium，只读沙箱）：P0×0 P1×3 P2×1

| 编号 | 内容 | 处理 |
|---|---|---|
| 第 1 轮 #1 P1 | `listen_pack` 会覆盖已有听测目录和答案表（违反 CLAUDE.md 五.1） | 属实。pi fix1：目录或答案表已存在就拒绝，先查全部源文件（5cefee70 红 → 91435fef 绿）。已写的那一份听测包没有重写 |
| 第 1 轮 #2 P1 | 把「固定比例缩放」的性质推广成「裁剪不缩小步子、步长由 lr 定」 | 属实。trainer 改 `trainer.md`：限定为「本次 CPU 实验」，写明裁剪系数逐步变化、Adam 的 m、v 是滑动平均，不严格同比 |
| 第 1 轮 #3 P1 | 「人声少压 4.3 dB」用的是人声帧总功率，含残余噪声 | 属实。pi fix1 加投影电平和残余（03748f5a 红 → 4062933f 绿）；trainer 重跑 8 段，改用投影：目标人声原版 −7.6、A-s1 −3.2 dB（8/8），人声帧非目标残余 −10.3 → −6.7 dB（7/8）。结论方向不变 |
| 第 1 轮 #4 P2 | `step_probe` 预热步数 ≥ 总步数时退回统计全部步 | 属实。pi fix1：总是切 `rows[warmup:]`，空就写 null（16874c94 红 → 213fa9f8 绿）。正式读数用的是 200 步、跳 20 步，不受影响 |

trainer 在带 .git 的复制件上复现三处红：4 败 · 4 败 · 1 败；HEAD 上 43 过。

## 第 2 轮（gpt-6-astra，medium，只读沙箱）：P0×0 P1×1 P2×2

| 编号 | 内容 | 处理 |
|---|---|---|
| 第 2 轮 #1 P1 | 第 1 轮 #2 没改完：`formal_gn.py` 说明里仍说 Adam 步长按裁剪比例缩小；`trainer.md` 仍有「步长由 lr 定」「证明机制」 | 属实。trainer 改 `trainer.md` 三处，限定为本次实验；pi fix2 改 `formal_gn.py` 说明 |
| 第 2 轮 #2 P2 | 没被裁的步也按 `clip / 范数` 算，会报出大于 lr 的数 | 属实。pi fix2：系数封顶为 1，输出键改名 `median_lr_times_clip_coef_after_warmup`，并注明不是 Adam 实际步长。正式运行全部被裁，读数不变（1.69e-5 到 1.89e-5） |
| 第 2 轮 #3 P2 | 答案表「先查再写」有竞争窗口 | 属实。pi fix2：答案表用排他创建，失败时删掉本次刚写的听测目录 |

trainer 在复制件上复现 ddab3cff 红（7 败 41 过），HEAD 48 过；重跑 `formal_gn.py` 更新 `runs/20261201-formal-gn.json`。
