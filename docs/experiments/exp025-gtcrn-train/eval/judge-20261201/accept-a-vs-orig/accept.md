# 验收判定（计划 014 第三节）

人耳未测：本结论没做人耳盲听（D99 第 3 条）。

只在合成集上判：评测集是合成场景集，真实会议集未定（014 第三节第 6 条）。

评分模型之一只抓得到 0.20 的坏段（014 第三节第 5 条 · 调研 031）：听感没露头的坏段仍可能漏判。

**结论：不过**

目标场景：rail-air-cabin · canteen · meeting-room · transit-hub

报告种子（第一份 `--vs`）：`_tmp/formal/cmp/a-s1-vs-orig/compare.json`

其他种子：`_tmp/formal/cmp/a-s0-vs-orig/compare.json` · `_tmp/formal/cmp/a-s2-vs-orig/compare.json`

种子噪声底：`_tmp/formal/cmp/noise-a-s0-s1/compare.json` · `_tmp/formal/cmp/noise-a-s0-s2/compare.json` · `_tmp/formal/cmp/noise-a-s1-s2/compare.json`

| 判什么 | 结论 | 用到的数 / 依据 |
|---|---|---|
| 要涨 V-ESTOI（场景 rail-air-cabin；线 SC-ACCEPT.estoi_gain = +0.010） | 不过 | 涨 · 不确定 · 不确定 · 报告种子差值均值 +0.008 · 种子噪声底 0.005；不过：_tmp/formal/cmp/a-s0-vs-orig/compare.json 判「不确定」；_tmp/formal/cmp/a-s2-vs-orig/compare.json 判「不确定」；均值 +0.008 < 线 +0.010 |
| 要涨 V-NRMOS-SCOREQ（场景 rail-air-cabin；线 SC-ACCEPT.nrmos_gain = +0.050） | 不过 | 退 · 不确定 · 退 · 报告种子差值均值 -0.043 · 种子噪声底 0.018；不过：_tmp/formal/cmp/a-s1-vs-orig/compare.json 判「退」；_tmp/formal/cmp/a-s0-vs-orig/compare.json 判「不确定」；_tmp/formal/cmp/a-s2-vs-orig/compare.json 判「退」；均值 -0.043 < 线 +0.050；涨幅 -0.043 没过种子噪声底 0.018 |
| 要涨 V-NRMOS-DISTILL（场景 rail-air-cabin；线 SC-ACCEPT.nrmos_gain = +0.050） | 不过 | 不确定 · 不确定 · 不确定 · 报告种子差值均值 -0.018 · 种子噪声底 0.016；不过：_tmp/formal/cmp/a-s1-vs-orig/compare.json 判「不确定」；_tmp/formal/cmp/a-s0-vs-orig/compare.json 判「不确定」；_tmp/formal/cmp/a-s2-vs-orig/compare.json 判「不确定」；均值 -0.018 < 线 +0.050；涨幅 -0.018 没过种子噪声底 0.016 |
| 要涨 V-ESTOI（场景 canteen；线 SC-ACCEPT.estoi_gain = +0.010） | 不过 | 不确定 · 不确定 · 不确定 · 报告种子差值均值 +0.008 · 种子噪声底 0.002；不过：_tmp/formal/cmp/a-s1-vs-orig/compare.json 判「不确定」；_tmp/formal/cmp/a-s0-vs-orig/compare.json 判「不确定」；_tmp/formal/cmp/a-s2-vs-orig/compare.json 判「不确定」；均值 +0.008 < 线 +0.010 |
| 要涨 V-NRMOS-SCOREQ（场景 canteen；线 SC-ACCEPT.nrmos_gain = +0.050） | 不过 | 不确定 · 不确定 · 不确定 · 报告种子差值均值 -0.060 · 种子噪声底 0.016；不过：_tmp/formal/cmp/a-s1-vs-orig/compare.json 判「不确定」；_tmp/formal/cmp/a-s0-vs-orig/compare.json 判「不确定」；_tmp/formal/cmp/a-s2-vs-orig/compare.json 判「不确定」；均值 -0.060 < 线 +0.050；涨幅 -0.060 没过种子噪声底 0.016 |
| 要涨 V-NRMOS-DISTILL（场景 canteen；线 SC-ACCEPT.nrmos_gain = +0.050） | 不过 | 不确定 · 不确定 · 不确定 · 报告种子差值均值 -0.009 · 种子噪声底 0.038；不过：_tmp/formal/cmp/a-s1-vs-orig/compare.json 判「不确定」；_tmp/formal/cmp/a-s0-vs-orig/compare.json 判「不确定」；_tmp/formal/cmp/a-s2-vs-orig/compare.json 判「不确定」；均值 -0.009 < 线 +0.050；涨幅 -0.009 没过种子噪声底 0.038 |
| 要涨 V-ESTOI（场景 meeting-room；线 SC-ACCEPT.estoi_gain = +0.010） | 不过 | 涨 · 不确定 · 不确定 · 报告种子差值均值 +0.015 · 种子噪声底 0.003；不过：_tmp/formal/cmp/a-s0-vs-orig/compare.json 判「不确定」；_tmp/formal/cmp/a-s2-vs-orig/compare.json 判「不确定」 |
| 要涨 V-NRMOS-SCOREQ（场景 meeting-room；线 SC-ACCEPT.nrmos_gain = +0.050） | 不过 | 退 · 退 · 退 · 报告种子差值均值 -0.053 · 种子噪声底 0.011；不过：_tmp/formal/cmp/a-s1-vs-orig/compare.json 判「退」；_tmp/formal/cmp/a-s0-vs-orig/compare.json 判「退」；_tmp/formal/cmp/a-s2-vs-orig/compare.json 判「退」；均值 -0.053 < 线 +0.050；涨幅 -0.053 没过种子噪声底 0.011 |
| 要涨 V-NRMOS-DISTILL（场景 meeting-room；线 SC-ACCEPT.nrmos_gain = +0.050） | 不过 | 退 · 退 · 退 · 报告种子差值均值 -0.049 · 种子噪声底 0.009；不过：_tmp/formal/cmp/a-s1-vs-orig/compare.json 判「退」；_tmp/formal/cmp/a-s0-vs-orig/compare.json 判「退」；_tmp/formal/cmp/a-s2-vs-orig/compare.json 判「退」；均值 -0.049 < 线 +0.050；涨幅 -0.049 没过种子噪声底 0.009 |
| 要涨 V-ESTOI（场景 transit-hub；线 SC-ACCEPT.estoi_gain = +0.010） | 不过 | 涨 · 不确定 · 涨 · 报告种子差值均值 +0.006 · 种子噪声底 0.004；不过：_tmp/formal/cmp/a-s0-vs-orig/compare.json 判「不确定」；均值 +0.006 < 线 +0.010 |
| 要涨 V-NRMOS-SCOREQ（场景 transit-hub；线 SC-ACCEPT.nrmos_gain = +0.050） | 不过 | 不确定 · 退 · 退 · 报告种子差值均值 -0.042 · 种子噪声底 0.009；不过：_tmp/formal/cmp/a-s1-vs-orig/compare.json 判「不确定」；_tmp/formal/cmp/a-s0-vs-orig/compare.json 判「退」；_tmp/formal/cmp/a-s2-vs-orig/compare.json 判「退」；均值 -0.042 < 线 +0.050；涨幅 -0.042 没过种子噪声底 0.009 |
| 要涨 V-NRMOS-DISTILL（场景 transit-hub；线 SC-ACCEPT.nrmos_gain = +0.050） | 不过 | 退 · 退 · 退 · 报告种子差值均值 -0.068 · 种子噪声底 0.028；不过：_tmp/formal/cmp/a-s1-vs-orig/compare.json 判「退」；_tmp/formal/cmp/a-s0-vs-orig/compare.json 判「退」；_tmp/formal/cmp/a-s2-vs-orig/compare.json 判「退」；均值 -0.068 < 线 +0.050；涨幅 -0.068 没过种子噪声底 0.028 |
| 不许退 V-ONSET（报告种子区间上界 ≤ SC-ACCEPT.onset_regress = +1.000 dB） | 判不了 | 8 个场景：car-passenger 上界 -1.400 · home-family 上界 +0.850 · home-quiet 上界 -3.139 · hotel-room 上界 -1.696 · phone-booth 上界 -0.959 · rail-air-cabin 上界 -1.006 · street-outdoor 上界 -1.060 · transit-hub 上界 -0.028 dB；证据不足，判不了：_tmp/formal/cmp/a-s1-vs-orig/compare.json · bus-metro-cabin · V-ONSET 只配上 29 段，清单有 32 段；_tmp/formal/cmp/a-s1-vs-orig/compare.json · cafe · V-ONSET 只配上 31 段，清单有 32 段；_tmp/formal/cmp/a-s1-vs-orig/compare.json · canteen · V-ONSET 只配上 29 段，清单有 32 段；_tmp/formal/cmp/a-s1-vs-orig/compare.json · cowork · V-ONSET 只配上 26 段，清单有 32 段；_tmp/formal/cmp/a-s1-vs-orig/compare.json · library-classroom · V-ONSET 只配上 28 段，清单有 32 段；_tmp/formal/cmp/a-s1-vs-orig/compare.json · meeting-room · V-ONSET 只配上 8 段，清单有 32 段；_tmp/formal/cmp/a-s1-vs-orig/compare.json · open-office · V-ONSET 只配上 25 段，清单有 32 段 |
| 不许退 V-BGSTAB（报告种子区间上界 ≤ SC-ACCEPT.bgstab_regress = +2.000 dB） | 不过 | 不过：bus-metro-cabin 上界 +3.828 > +2.000；cafe 上界 +3.426 > +2.000；open-office 上界 +2.876 > +2.000；transit-hub 上界 +2.846 > +2.000；证据不足，判不了：_tmp/formal/cmp/a-s1-vs-orig/compare.json · car-passenger · V-BGSTAB 只配上 31 段，清单有 32 段；_tmp/formal/cmp/a-s1-vs-orig/compare.json · home-family · V-BGSTAB 只配上 10 段，清单有 32 段 |
| 不许退 V-TIMBRE（报告种子区间上界 ≤ SC-ACCEPT.timbre_regress = +1.000 dB） | 过 | 15 个场景：bus-metro-cabin 上界 +0.011 · cafe 上界 +0.047 · canteen 上界 +0.070 · car-passenger 上界 +0.061 · cowork 上界 +0.085 · home-family 上界 +0.080 · home-quiet 上界 +0.038 · hotel-room 上界 +0.051 · library-classroom 上界 +0.043 · meeting-room 上界 -0.168 · open-office 上界 +0.063 · phone-booth 上界 -0.006 · rail-air-cabin 上界 +0.025 · street-outdoor 上界 +0.047 · transit-hub 上界 +0.093 dB |
| 不新增否决段 V-EAT-ASR（报告种子） | 不过 | 对照否决 68 段 → 候选否决 60 段 · b 新增 8 段 · 一边判不了 28 段（不算增减） |
| 不新增否决段 V-SPLVL（报告种子） | 过 | 对照否决 177 段 → 候选否决 12 段 · b 新增 0 段 · 一边判不了 15 段（不算增减） |
| 覆盖：清单要的场景与片段都在每一份比较里 | 过 | 15 个场景、480 段都在比较里 |
| 其他场景不新增「不过」（目标场景以外） | 过 | 44 张非目标场景的卡在对照里全是不过，没有可新增的 |
| 延迟仍等于基线 V-LAT | 判不了 | 候选 `_tmp/formal/exp025-a-s1/scorecard.json` 是外部系统：延迟只是声明值，判不了（014 第三节第 4 条；甲路没有实测延迟） |

阈值正本：`src/eval/src/thresholds/accept.rs`（`SC-ACCEPT`）；延迟的线是基线成绩单量出来的 V-LAT，不是另一个数。
