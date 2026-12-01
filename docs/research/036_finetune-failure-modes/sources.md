# 036 · 来源清单

> 2026-12-01 · 调研 036（issue #242）· 只读网络检索，没下载、没跑任何外部代码。
> 「核对深度」一列：**读页** = 打开了原页面（issue 全文 / 论文摘要页 / 源码文件）；**摘要级** = 只看到搜索摘要，正文未读，引用时只用其摘要层面的说法。

## GTCRN 作者与官方代码

| 编号 | 来源 | 链接 | 核对深度 | 本文用到的要点 |
|---|---|---|---|---|
| S1 | GTCRN issue #100「微调」，作者 Xiaobin-Rong 回答 | https://github.com/Xiaobin-Rong/gtcrn/issues/100 | 读页 | 不留原数据易遗忘；新数据窄且少时，原:新 约 2:1 |
| S2 | GTCRN issue #84「请教数据集准备和微调」 | https://github.com/Xiaobin-Rong/gtcrn/issues/84 | 读页 | 用户 lr 5e-5 微调后在新噪声测试集上反而变差；作者：混入原数据与 DNS3 人声、加长预热、每轮评测 |
| S3 | GTCRN issue #76「纯背景噪音下产生音乐噪声」 | https://github.com/Xiaobin-Rong/gtcrn/issues/76 | 读页 | 作者：泛化不足；微调用小学习率；加「纯噪声→静音」训练对 |
| S4 | GTCRN issue #79「大规模数据集处理细节」 | https://github.com/Xiaobin-Rong/gtcrn/issues/79 | 读页 | 作者：RIR 不归一化、保留早期混响很重要；按开发集损失挑检查点 |
| S5 | GTCRN issue #87「如何提高 SMOS」 | https://github.com/Xiaobin-Rong/gtcrn/issues/87 | 读页 | 用户：压噪分高、语音分低；作者：简单技巧解决不了，改用更贴近感知的损失（指 Loud-loss） |
| S6 | GTCRN issue #97「loss 的选择」 | https://github.com/Xiaobin-Rong/gtcrn/issues/97 | 读页 | 作者：损失沿用文献（谱域 + 时域、压缩幅度），无特殊设计 |
| S7 | GTCRN 官方 `loss.py`（HybridLoss） | https://github.com/Xiaobin-Rong/gtcrn/blob/main/loss.py | 读页（源码） | `30*(压缩实部+虚部 MSE) + 70*(幅度^0.3 MSE) + SI-SNR`；前两项依赖信号电平 |

## 数据与损失（Microsoft 等）

| 编号 | 来源 | 链接 | 核对深度 | 要点 |
|---|---|---|---|---|
| S8 | Braun & Tashev 2020, Data augmentation and loss normalization for deep noise suppression | https://arxiv.org/abs/2008.06412 | 读页（摘要） | 电平增强配上依赖电平的损失会因序列电平不均而伤训练；序列级归一化可解；SNR 宽范围连续采样起正则作用 |
| S9 | Braun et al. 2021, Towards efficient models for real-time deep noise suppression | https://arxiv.org/abs/2101.09249 | 摘要级 | 训练数据含混响、多说话人、多噪声、多麦克风电平；SNR 正态采样（摘要级） |
| S10 | Braun & Gamper 2022, Effect of noise suppression losses on speech distortion and ASR performance | https://arxiv.org/abs/2111.11606 | 摘要级 | 压缩复谱损失里幅度项在「压噪」与「语音失真」之间取舍；失真与伪影常显著伤 ASR |
| S11 | Braun & Tashev, A consolidated view of loss functions for supervised DL-based SE | https://arxiv.org/abs/2009.12286 | 摘要级 | 损失比较要把架构、特征、训练流程固定住，否则结论不可信 |
| S12 | Xia et al. 2020, Weighted speech distortion losses for real-time SE | https://arxiv.org/abs/2001.10601 | 摘要级 | 提出可分别控制语音失真与压噪权重的损失（含按 SNR 加权） |
| S13 | ICASSP 2023 DNS Challenge 主页与论文 | https://www.microsoft.com/en-us/research/academic-program/deep-noise-suppression-challenge-icassp-2023 · https://arxiv.org/abs/2303.11510 | 读页（主页） | 往届提交「因压噪过度删掉主说话人语音」，识别准确率与语音质量分明显下降；BAK/OVRL 涨而 SIG 不涨 |
| S14 | Iwamoto et al. 2022, How bad are artifacts? | https://arxiv.org/abs/2201.06685 | 读页（摘要） | 增强误差里「伪影」分量是伤 ASR 的主因；混回一点原始输入（OA）可单调提高信号伪影比 |
| S15 | Ochiai et al. 2024, Rethinking processing distortions | https://arxiv.org/abs/2404.14860 | 摘要级 | 单通道增强对多条件训练过的 ASR 常只微升甚至变差；OA 是推理期后处理 |
| S16 | Close, Hain, Goetze 2024, Hallucination in perceptual metric-driven SE | https://arxiv.org/abs/2403.11732 | 摘要级 | 直接优化 DNSMOS 的系统会学到「骗分」失真；CHiME-7 UDASE 中 DNSMOS 等无参考分与人评相关差 |
| S17 | Lessons learned from the URGENT 2024 SE challenge | https://arxiv.org/abs/2506.01611 | 摘要级 | UTMOS、SCOREQ 与人评相关最高；DNSMOS 线性相关尚可但排序不一致；建议多维评测 |
| S18 | Ragano et al. 2024, SCOREQ | https://arxiv.org/abs/2410.06675 | 摘要级 | 作者自述：无参考质量分在未见过的失真上仍有域失配问题 |
| S19 | Stahl & Gamper 2025, Distillation and pruning for SSL-based SQA（Distill-MOS） | https://arxiv.org/abs/2502.05356 | 摘要级 | 由 XLS-R 质量模型蒸馏的小模型；训练于约 10 万条带 MOS 标注的片段 |
| S28 | Loud-loss（GTCRN 作者在 S5 推荐） | https://arxiv.org/abs/2511.05945 | 读页（摘要） | MSE 被高能低频主导，不反映听感；按等响曲线加权；GTCRN 上 VB-DEMAND WB-PESQ 2.17→2.93 |

## 微调、遗忘与优化

| 编号 | 来源 | 链接 | 核对深度 | 要点 |
|---|---|---|---|---|
| S20 | Lee et al. 2020, SERIL | https://arxiv.org/abs/2005.11760 | 读页（摘要） | 语音增强在新噪声上直接微调会灾难性遗忘旧噪声环境；正则化方法相对微调减少遗忘 52% |
| S21 | Kumar et al. 2022, Fine-tuning can distort pretrained features (LP-FT) | https://arxiv.org/abs/2202.10054 | 摘要级 | 全量微调会扭曲预训练特征，分布偏移大时域外更差（图像任务） |
| S22 | Gupta et al. 2023, Continual pre-training: how to (re)warm your model | https://arxiv.org/abs/2308.04014 | 读页（摘要） | 在新数据上重新升高学习率，短期先抬高新旧两边的损失（语言模型） |
| S23 | Zhang et al. 2019, Why gradient clipping accelerates training | https://arxiv.org/abs/1905.11881 | 摘要级 | 裁剪 / 归一化梯度在某类光滑性条件下优于固定步长 |
| S24 | Gradient shaping beyond clipping（2025 预印本） | https://arxiv.org/abs/2510.01578 | 摘要级 | 裁剪阈值实际在调节有效更新幅度；阈值小更稳但更慢（单一预印本） |

## 数据域差

| 编号 | 来源 | 链接 | 核对深度 | 要点 |
|---|---|---|---|---|
| S25 | Generalization of learning-based SE（2023） | https://arxiv.org/abs/2309.06183 | 读页（摘要） | 语音失配对泛化伤害最大；噪声与房间失配靠多库训练可较好泛化 |
| S26 | Schröter et al. 2021, DeepFilterNet | https://arxiv.org/abs/2110.05588 | 摘要级 | SNR 取 {−5,0,5,10,20,40} dB；语音与噪声随机增益 {−6,0,6} dB、二阶滤波；可设「衰减上限」，训练时夹住增益 |
| S27 | DPDFNet 2025 | https://arxiv.org/abs/2512.16420 | 摘要级 | 加增益扰动防止过拟合到特定响度、让模型对整体音量不敏感 |
| S29 | Krisp 博客：降噪质量评测 | https://krisp.ai/blog/noise-cancellation-quality-evaluation/ | 摘要级 | 合成混音测试集只用于早期，「不模拟真实使用」；后期用标准房间实录 |
| S30 | CHiME-7 UDASE 任务说明 | https://arxiv.org/abs/2307.03533 | 摘要级 | 测试域与合成训练域差别大时性能差；会话式、多说话人、混响录音 |
| S31 | URGENT 系列「干净」数据残余失真（2026） | https://arxiv.org/abs/2603.02641 | 摘要级 | 即使组织方过滤，大量「干净」样本仍有明显残余失真；DNSMOS 过滤效果有限 |
| S32 | Sørensen & Andersen 2005, 自然残余噪声的语音增强 | https://link.springer.com/content/pdf/10.1155/ASP.2005.2954.pdf | 摘要级 | 噪声估计与真实噪声不一致会产生伪影；目标是让残余噪声听起来自然 |

## 查了但没查到

- GTCRN 仓库里没有关于「梯度裁剪阈值」「学习率不衰减」的讨论；官方训练模板 SEtrain 的裁剪阈值本线未核到。
- 没找到专门研究「深度降噪模型背景泵吸（背景噪声随语音起伏）」的论文。经典增益类降噪的文献 / 专利搜索摘要里提到「增益上升太快会泵吸、平滑过度会拖尾」，但出处页（EURASIP ASMP 2011 文章，https://link.springer.com/article/10.1186/1687-4722-2011-7）被登录墙挡住，未核对，本文不作为证据引用。
- 没找到 Krisp / NVIDIA / Picovoice 公开的训练 SNR 分布或真实与合成数据比例。
- 没找到 LibriSpeech 单独作为降噪训练人声的质量评估。
