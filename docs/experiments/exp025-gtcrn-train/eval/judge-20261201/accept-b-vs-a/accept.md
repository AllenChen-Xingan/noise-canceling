# 验收判定（计划 014 第三节）

人耳未测：本结论没做人耳盲听（D99 第 3 条）。

只在合成集上判：评测集是合成场景集，真实会议集未定（014 第三节第 6 条）。

评分模型之一只抓得到 0.20 的坏段（014 第三节第 5 条 · 调研 031）：听感没露头的坏段仍可能漏判。

**结论：不过**

目标场景：rail-air-cabin · canteen · meeting-room · transit-hub

报告种子（第一份 `--vs`）：`_tmp/formal/cmp/b-s1-vs-a-s1/compare.json`

其他种子：`_tmp/formal/cmp/b-s0-vs-a-s1/compare.json` · `_tmp/formal/cmp/b-s2-vs-a-s1/compare.json`

种子噪声底：`_tmp/formal/cmp/noise-b-s0-s1/compare.json` · `_tmp/formal/cmp/noise-b-s0-s2/compare.json` · `_tmp/formal/cmp/noise-b-s1-s2/compare.json`

| 判什么 | 结论 | 用到的数 / 依据 |
|---|---|---|
| 要涨 V-ESTOI（场景 rail-air-cabin；线 SC-ACCEPT.estoi_gain = +0.010） | 不过 | 不确定 · 退 · 退 · 报告种子差值均值 -0.001 · 种子噪声底 0.005；不过：_tmp/formal/cmp/b-s1-vs-a-s1/compare.json 判「不确定」；_tmp/formal/cmp/b-s0-vs-a-s1/compare.json 判「退」；_tmp/formal/cmp/b-s2-vs-a-s1/compare.json 判「退」；均值 -0.001 < 线 +0.010；涨幅 -0.001 没过种子噪声底 0.005 |
| 要涨 V-NRMOS-SCOREQ（场景 rail-air-cabin；线 SC-ACCEPT.nrmos_gain = +0.050） | 不过 | 不确定 · 涨 · 涨 · 报告种子差值均值 +0.001 · 种子噪声底 0.017；不过：_tmp/formal/cmp/b-s1-vs-a-s1/compare.json 判「不确定」；均值 +0.001 < 线 +0.050；涨幅 0.001 没过种子噪声底 0.017 |
| 要涨 V-NRMOS-DISTILL（场景 rail-air-cabin；线 SC-ACCEPT.nrmos_gain = +0.050） | 不过 | 不确定 · 不确定 · 不确定 · 报告种子差值均值 -0.003 · 种子噪声底 0.006；不过：_tmp/formal/cmp/b-s1-vs-a-s1/compare.json 判「不确定」；_tmp/formal/cmp/b-s0-vs-a-s1/compare.json 判「不确定」；_tmp/formal/cmp/b-s2-vs-a-s1/compare.json 判「不确定」；均值 -0.003 < 线 +0.050；涨幅 -0.003 没过种子噪声底 0.006 |
| 要涨 V-ESTOI（场景 canteen；线 SC-ACCEPT.estoi_gain = +0.010） | 不过 | 不确定 · 不确定 · 退 · 报告种子差值均值 -0.000 · 种子噪声底 0.002；不过：_tmp/formal/cmp/b-s1-vs-a-s1/compare.json 判「不确定」；_tmp/formal/cmp/b-s0-vs-a-s1/compare.json 判「不确定」；_tmp/formal/cmp/b-s2-vs-a-s1/compare.json 判「退」；均值 -0.000 < 线 +0.010；涨幅 -0.000 没过种子噪声底 0.002 |
| 要涨 V-NRMOS-SCOREQ（场景 canteen；线 SC-ACCEPT.nrmos_gain = +0.050） | 不过 | 不确定 · 不确定 · 不确定 · 报告种子差值均值 +0.002 · 种子噪声底 0.005；不过：_tmp/formal/cmp/b-s1-vs-a-s1/compare.json 判「不确定」；_tmp/formal/cmp/b-s0-vs-a-s1/compare.json 判「不确定」；_tmp/formal/cmp/b-s2-vs-a-s1/compare.json 判「不确定」；均值 +0.002 < 线 +0.050；涨幅 0.002 没过种子噪声底 0.005 |
| 要涨 V-NRMOS-DISTILL（场景 canteen；线 SC-ACCEPT.nrmos_gain = +0.050） | 不过 | 退 · 退 · 退 · 报告种子差值均值 -0.007 · 种子噪声底 0.016；不过：_tmp/formal/cmp/b-s1-vs-a-s1/compare.json 判「退」；_tmp/formal/cmp/b-s0-vs-a-s1/compare.json 判「退」；_tmp/formal/cmp/b-s2-vs-a-s1/compare.json 判「退」；均值 -0.007 < 线 +0.050；涨幅 -0.007 没过种子噪声底 0.016 |
| 要涨 V-ESTOI（场景 meeting-room；线 SC-ACCEPT.estoi_gain = +0.010） | 不过 | 退 · 不确定 · 退 · 报告种子差值均值 -0.003 · 种子噪声底 0.004；不过：_tmp/formal/cmp/b-s1-vs-a-s1/compare.json 判「退」；_tmp/formal/cmp/b-s0-vs-a-s1/compare.json 判「不确定」；_tmp/formal/cmp/b-s2-vs-a-s1/compare.json 判「退」；均值 -0.003 < 线 +0.010；涨幅 -0.003 没过种子噪声底 0.004 |
| 要涨 V-NRMOS-SCOREQ（场景 meeting-room；线 SC-ACCEPT.nrmos_gain = +0.050） | 不过 | 不确定 · 退 · 不确定 · 报告种子差值均值 +0.001 · 种子噪声底 0.013；不过：_tmp/formal/cmp/b-s1-vs-a-s1/compare.json 判「不确定」；_tmp/formal/cmp/b-s0-vs-a-s1/compare.json 判「退」；_tmp/formal/cmp/b-s2-vs-a-s1/compare.json 判「不确定」；均值 +0.001 < 线 +0.050；涨幅 0.001 没过种子噪声底 0.013 |
| 要涨 V-NRMOS-DISTILL（场景 meeting-room；线 SC-ACCEPT.nrmos_gain = +0.050） | 不过 | 不确定 · 不确定 · 不确定 · 报告种子差值均值 +0.003 · 种子噪声底 0.003；不过：_tmp/formal/cmp/b-s1-vs-a-s1/compare.json 判「不确定」；_tmp/formal/cmp/b-s0-vs-a-s1/compare.json 判「不确定」；_tmp/formal/cmp/b-s2-vs-a-s1/compare.json 判「不确定」；均值 +0.003 < 线 +0.050 |
| 要涨 V-ESTOI（场景 transit-hub；线 SC-ACCEPT.estoi_gain = +0.010） | 不过 | 不确定 · 退 · 退 · 报告种子差值均值 +0.000 · 种子噪声底 0.004；不过：_tmp/formal/cmp/b-s1-vs-a-s1/compare.json 判「不确定」；_tmp/formal/cmp/b-s0-vs-a-s1/compare.json 判「退」；_tmp/formal/cmp/b-s2-vs-a-s1/compare.json 判「退」；均值 +0.000 < 线 +0.010；涨幅 0.000 没过种子噪声底 0.004 |
| 要涨 V-NRMOS-SCOREQ（场景 transit-hub；线 SC-ACCEPT.nrmos_gain = +0.050） | 不过 | 不确定 · 退 · 不确定 · 报告种子差值均值 -0.001 · 种子噪声底 0.016；不过：_tmp/formal/cmp/b-s1-vs-a-s1/compare.json 判「不确定」；_tmp/formal/cmp/b-s0-vs-a-s1/compare.json 判「退」；_tmp/formal/cmp/b-s2-vs-a-s1/compare.json 判「不确定」；均值 -0.001 < 线 +0.050；涨幅 -0.001 没过种子噪声底 0.016 |
| 要涨 V-NRMOS-DISTILL（场景 transit-hub；线 SC-ACCEPT.nrmos_gain = +0.050） | 不过 | 不确定 · 不确定 · 不确定 · 报告种子差值均值 -0.001 · 种子噪声底 0.007；不过：_tmp/formal/cmp/b-s1-vs-a-s1/compare.json 判「不确定」；_tmp/formal/cmp/b-s0-vs-a-s1/compare.json 判「不确定」；_tmp/formal/cmp/b-s2-vs-a-s1/compare.json 判「不确定」；均值 -0.001 < 线 +0.050；涨幅 -0.001 没过种子噪声底 0.007 |
| 不许退 V-ONSET（报告种子区间上界 ≤ SC-ACCEPT.onset_regress = +1.000 dB） | 判不了 | 8 个场景：car-passenger 上界 +0.300 · home-family 上界 +0.328 · home-quiet 上界 +0.107 · hotel-room 上界 +0.191 · phone-booth 上界 -0.002 · rail-air-cabin 上界 +0.559 · street-outdoor 上界 +0.312 · transit-hub 上界 +0.194 dB；证据不足，判不了：_tmp/formal/cmp/b-s1-vs-a-s1/compare.json · bus-metro-cabin · V-ONSET 只配上 29 段，清单有 32 段；_tmp/formal/cmp/b-s1-vs-a-s1/compare.json · cafe · V-ONSET 只配上 31 段，清单有 32 段；_tmp/formal/cmp/b-s1-vs-a-s1/compare.json · canteen · V-ONSET 只配上 29 段，清单有 32 段；_tmp/formal/cmp/b-s1-vs-a-s1/compare.json · cowork · V-ONSET 只配上 26 段，清单有 32 段；_tmp/formal/cmp/b-s1-vs-a-s1/compare.json · library-classroom · V-ONSET 只配上 28 段，清单有 32 段；_tmp/formal/cmp/b-s1-vs-a-s1/compare.json · meeting-room · V-ONSET 只配上 8 段，清单有 32 段；_tmp/formal/cmp/b-s1-vs-a-s1/compare.json · open-office · V-ONSET 只配上 25 段，清单有 32 段 |
| 不许退 V-BGSTAB（报告种子区间上界 ≤ SC-ACCEPT.bgstab_regress = +2.000 dB） | 判不了 | 9 个场景：bus-metro-cabin 上界 +0.595 · cafe 上界 +0.043 · canteen 上界 +1.076 · cowork 上界 +0.406 · meeting-room 上界 +0.601 · open-office 上界 -0.098 · rail-air-cabin 上界 +0.206 · street-outdoor 上界 +0.048 · transit-hub 上界 +0.426 dB；证据不足，判不了：_tmp/formal/cmp/b-s1-vs-a-s1/compare.json · car-passenger · V-BGSTAB 只配上 31 段，清单有 32 段；_tmp/formal/cmp/b-s1-vs-a-s1/compare.json · home-family · V-BGSTAB 只配上 10 段，清单有 32 段 |
| 不许退 V-TIMBRE（报告种子区间上界 ≤ SC-ACCEPT.timbre_regress = +1.000 dB） | 过 | 15 个场景：bus-metro-cabin 上界 -0.008 · cafe 上界 +0.003 · canteen 上界 +0.009 · car-passenger 上界 +0.005 · cowork 上界 +0.014 · home-family 上界 +0.007 · home-quiet 上界 +0.009 · hotel-room 上界 +0.007 · library-classroom 上界 +0.004 · meeting-room 上界 +0.009 · open-office 上界 +0.007 · phone-booth 上界 +0.009 · rail-air-cabin 上界 -0.003 · street-outdoor 上界 +0.002 · transit-hub 上界 +0.011 dB |
| 不新增否决段 V-EAT-ASR（报告种子） | 不过 | 对照否决 60 段 → 候选否决 66 段 · b 新增 6 段 · 一边判不了 24 段（不算增减） |
| 不新增否决段 V-SPLVL（报告种子） | 过 | 对照否决 12 段 → 候选否决 12 段 · b 新增 0 段 · 一边判不了 15 段（不算增减） |
| 覆盖：清单要的场景与片段都在每一份比较里 | 过 | 15 个场景、480 段都在比较里 |
| 其他场景不新增「不过」（目标场景以外） | 不过 | 不过：home-quiet · common · external-mic：unknown → 不过（exp025-a-s1 → exp025-b-s1） |
| 延迟仍等于基线 V-LAT | 判不了 | 候选 `_tmp/formal/exp025-b-s1/scorecard.json` 是外部系统：延迟只是声明值，判不了（014 第三节第 4 条；甲路没有实测延迟） |

阈值正本：`src/eval/src/thresholds/accept.rs`（`SC-ACCEPT`）；延迟的线是基线成绩单量出来的 V-LAT，不是另一个数。
