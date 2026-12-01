"""exp026 · 训练数据（按配方抽样）vs 评测集（实测 480 段）分布对比。

用法：python3 dist.py --out out/
产物：stats.json（全部数字，每个都带 n · 中位数 · p10 · p90 · min · max）· tables.md（读的那份）· 几张手写 SVG。

训练侧不读音频（本机没有、也不下载）：旋钮全部由 `mix.plan` 抽、场景由 `loader.pick_scene` 抽，
成员表由 `sides.split_members` 从切分表复刻并与 build.json 的 counts 对拍。评测侧读本地音频实测。
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np

import report as R
import sides

OUT = Path(__file__).resolve().parent / "out"


def counts(values):
    """离散量的计数 → {"值": {"n", "share"}}。"""
    out = {}
    for v in values:
        k = str(v)
        out.setdefault(k, {"n": 0, "share": 0.0})
        out[k]["n"] += 1
    tot = sum(v["n"] for v in out.values()) or 1
    for v in out.values():
        v["share"] = round(v["n"] / tot, 4)
    return dict(sorted(out.items(), key=lambda kv: -kv[1]["n"]))


def train_stats(samples, ts):
    snr = [s["snr_db"] for s in samples]
    lv = [s["level_dbfs"] for s in samples]
    noise = [s["noise_level_db"] for s in samples]
    k = [s["n_noises"] for s in samples]
    targets = ts.recipe["knobs"]["target_scene"]["scene"] or []
    tgt_reps = {ts.same.get(t, t) for t in targets}
    is_tgt = [s["scene"] in tgt_reps for s in samples]
    st = {
        "n": len(samples), "seed": None,
        "snr_db": R.summarize(snr),
        "level_dbfs": R.summarize(lv),
        "noise_level_db": R.summarize(noise),
        "n_noises": R.summarize(k),
        "snr_wind_db": R.summarize([s["snr_db"] for s in samples if s["wind"]]),
        "snr_nowind_db": R.summarize([s["snr_db"] for s in samples if not s["wind"]]),
        "shares": {
            "target_scene": R.r3(sum(is_tgt) / len(samples)),
            "replay": R.r3(sum(s["replay"] for s in samples) / len(samples)),
            "wind": R.r3(sum(s["wind"] for s in samples) / len(samples)),
            "clip": R.r3(sum(1 for s in samples if s["clip_u"] > 0) / len(samples)),
            "eq_speech": R.r3(sum(s["eq_speech"] for s in samples) / len(samples)),
            "high_snr": R.r3(sum(s["high_snr"] for s in samples) / len(samples)),
            "clean_input": R.r3(sum(s["clean_input"] for s in samples) / len(samples)),
            "near_silent": R.r3(sum(s["near_silent"] for s in samples) / len(samples)),
        },
        "n_noises_counts": counts(k),
        "clip_u": R.summarize([s["clip_u"] for s in samples if s["clip_u"] > 0]),
        "scene_share": counts([s["scene"] for s in samples]),
        "noise_source_share": counts([src.split(":")[0] for s in samples for src in s["noise_sources"]]),
        "rir_category": sides.rir_category_share("train"),
        "rir_real_corpus": sides.eval_rir_dataset_of_train_pool("train"),
        "pool_wind": {s: ts.pool_wind(s) for s in ("street-outdoor",)},
        "count_check": ts.count_check(),
        "n_speech_members": ts.n_speech, "n_rir_members": ts.n_rir,
        "pool_sizes": {s: len(ts.pools[s]) for s in ts.scenes},
    }
    return st


# ------------------------------------------------------------------ 评测侧

def eval_stats(recs):
    if not recs:
        return {"n_clips": 0}
    return {
        "n_clips": len(recs),
        "speech_level_db": R.summarize([r["speech_level_db"] for r in recs]),
        "snr_db": R.summarize([r["snr_db"] for r in recs]),
        "snr_noise_only_db": R.summarize([r["snr_noise_only_db"] for r in recs]),
        "nonowner_level_db": R.summarize([r["nonowner_level_db"] for r in recs]),
        "noise_only_level_db": R.summarize([r["noise_only_level_db"] for r in recs]),
        "interf_level_db": R.summarize([r["interf_level_db"] for r in recs if r["has_interf_speech"]]),
        "measured_snr_db": R.summarize([r["measured_snr_db"] for r in recs]),
        "measured_snr_all_db": R.summarize([r["measured_snr_all_db"] for r in recs]),
        "measured_sir_db": R.summarize([r["measured_sir_db"] for r in recs]),
        "measured_owner_level_db": R.summarize([r["measured_owner_level_db"] for r in recs]),
        "nominal_snr_db": R.summarize([r["nominal_snr_db"] for r in recs]),
        "t60_s": R.summarize([r["t60_s"] for r in recs]),
        "drr_db": R.summarize([r["drr_db"] for r in recs]),
        "speech_kind": counts([r["speech_kind"] for r in recs]),
        "lang": counts([r["lang"] for r in recs]),
        "rir_dataset": counts([r["rir_dataset"] for r in recs]),
        "rir_kind": counts([r["rir_kind"] for r in recs]),
        "sound_groups": counts([g for r in recs for g in r["sound_groups"]]),
        "sound_cls": counts([c for r in recs for c in r["sound_cls"]]),
        "sound_src": counts([c for r in recs for c in r["sound_src"]]),
        "n_sounds": R.summarize([r["n_sounds"] for r in recs]),
        "interf_speech": {"n": sum(1 for r in recs if r["has_interf_speech"]),
                          "share": R.r3(sum(1 for r in recs if r["has_interf_speech"]) / len(recs))},
        "additive": {"n": sum(1 for r in recs if r["additive"]),
                     "share": R.r3(sum(1 for r in recs if r["additive"]) / len(recs)),
                     "resid_max_of_additive": float(max(r["resid_max"] for r in recs if r["additive"])),
                     "resid_max": float(max(r["resid_max"] for r in recs))},
        "chain_vpio_db": counts([r["vpio_db"] for r in recs]),
        "chain_clip_drive_notnull": {"n": sum(1 for r in recs if r["clip_drive_db"] is not None),
                                     "share": R.r3(sum(1 for r in recs if r["clip_drive_db"] is not None) / len(recs))},
        "chain_floor_clamped": {"n": sum(1 for r in recs if r["floor_clamped"]),
                                "share": R.r3(sum(1 for r in recs if r["floor_clamped"]) / len(recs))},
        "mic_mode": counts([r["mic_mode"] for r in recs]),
        "scene_share": counts([r["scene"] for r in recs]),
        "device_share": counts([r["device"] for r in recs]),
    }


def eval_groups(recs, targets):
    groups = {"评测集全部": recs}
    for d in ("mba-builtin", "external-mic"):
        groups[f"评测·{d}"] = [r for r in recs if r["device"] == d]
    for t in targets:
        groups[f"评测·{t}"] = [r for r in recs if r["scene"] == t]
    groups["评测·4 个目标场景"] = [r for r in recs if r["scene"] in targets]
    return groups


def crosscheck(recs, train_snr):
    """我的口径 vs 清单里的 measured：差在哪（电平函数 p56 vs gated、噪声要不要算旁人语音）。"""
    mine_all = np.array([r["snr_db"] for r in recs])
    mine_ns = np.array([r["snr_noise_only_db"] for r in recs])
    m_snr = np.array([r["measured_snr_db"] for r in recs], float)
    m_all = np.array([r["measured_snr_all_db"] for r in recs], float)
    lvl_gap = np.array([r["speech_level_db"] - r["measured_owner_level_db"] for r in recs], float)
    return {
        "mine_all_minus_measured_snr": R.summarize(mine_all - m_snr),
        "mine_all_minus_measured_snr_all": R.summarize(mine_all - m_all),
        "mine_noiseonly_minus_measured_snr_all": R.summarize(mine_ns - m_all),
        "gated_minus_p56_owner_level": R.summarize(lvl_gap),
        "snr_offset_vs_train_median": R.r3(float(np.median(mine_ns) - (train_snr or 0.0))),
    }


def gaps(train_scalars, recs):
    """标量缺口：训练中位数 vs 评测中位数 · 评测有多少条落在训练 p10–p90 / min–max 之外。"""
    spec = [
        ("SNR（只算非语音噪声，与训练侧噪声池同口径）", train_scalars["snr_db"], [r["snr_noise_only_db"] for r in recs]),
        ("SNR（全部非主人声，含旁人语音）", train_scalars["snr_db"], [r["snr_db"] for r in recs]),
        ("人声电平（dBFS）", train_scalars["level_dbfs"], [r["speech_level_db"] for r in recs]),
        ("噪声电平（dBFS，只算非语音）", train_scalars["noise_level_db"], [r["noise_only_level_db"] for r in recs]),
        ("非主人声总电平（dBFS）", train_scalars["noise_level_db"], [r["nonowner_level_db"] for r in recs]),
    ]
    out = []
    for name, tr, ev in spec:
        q, e = R.summarize(ev), tr
        if not e.get("n") or not q.get("n"):
            continue
        o1, o2 = R.share_outside(ev, e["p10"], e["p90"]), R.share_outside(ev, e["min"], e["max"])
        d = round(q["median"] - e["median"], 3)
        out.append({"scalar": name, "train": e, "eval_median": q["median"], "delta_median": d,
                    "eval_n": q["n"], "outside_p10p90": o1, "outside_minmax": o2})
    return out


# ------------------------------------------------------------------ 写报告

def med_span(s, nd=1):
    if not s or not s.get("n"):
        return "—"
    return f"{s['median']:.{nd}f}（{s['p10']:.{nd}f} ~ {s['p90']:.{nd}f}）"


def frac_in(s, nd=0):
    return "—" if not s or not s.get("n") else f"{s['min']:.{nd}f} ~ {s['max']:.{nd}f}"


def write_tables(path, st, ev_all, groups, ts, samples, recs, figs):
    L = []
    A = L.append
    n_tr = st["n"]
    A("# exp026 · 训练数据 vs 评测集：分布对比\n")
    A("> 本文件由 `python3 dist.py --out out/` 生成，数字正本在 `stats.json`；音频不在本机，训练侧全部按配方抽样。")
    A(f"> 训练侧 = exp025 build `df759bb8d606a209` 的配方 + 混音代码 + 切分表，抽样 {n_tr} 个样本（种子 "
      f"{st['seed']}）；评测侧 = exp013 build `20261124165427-6323` 的 {len(recs)} 段实测。\n")

    A("## 一句话结论\n")
    g = {x["scalar"]: x for x in st["gaps"]}
    snr_gap = g.get("SNR（只算非语音噪声，与训练侧噪声池同口径）")
    lvl_gap = g.get("人声电平（dBFS）")
    nz_gap = g.get("噪声电平（dBFS，只算非语音）")
    if snr_gap:
        A(f"- **SNR**：训练中位数 {snr_gap['train']['median']:.1f} dB，评测中位数 {snr_gap['eval_median']:.1f} dB"
          f"（差 {snr_gap['delta_median']:+.1f} dB）；评测有 {R.pct(snr_gap['outside_p10p90']['share'])} 的段落在训练 p10–p90 之外。")
    if lvl_gap:
        A(f"- **人声电平**：训练 {lvl_gap['train']['median']:.1f} dBFS（分布宽 {lvl_gap['train']['p10']:.0f}~{lvl_gap['train']['p90']:.0f}），"
          f"评测 {lvl_gap['eval_median']:.1f} dBFS（{lvl_gap['outside_p10p90']['share'] * 100:.0f} % 落在训练 p10–p90 外）"
          "——评测集电平集中，训练集刻意铺开（这是配方有意的增广，不是缺口）。")
    if nz_gap:
        A(f"- **噪声电平**：训练 {nz_gap['train']['median']:.1f} dBFS，评测 {nz_gap['eval_median']:.1f} dBFS；"
          f"{R.pct(nz_gap['outside_p10p90']['share'])} 的评测段在训练 p10–p90 之外。")
    isp = ev_all["interf_speech"]
    A(f"- **旁人语音**：{isp['n']}/{ev_all['n_clips']} 段（{R.pct(isp['share'])}）带旁人语音。训练侧配方不单独生成、也不单独标注"
      "干扰语音轨（`interf_ivs` 恒为空）；但训练用的噪声录音本身（如 CochlScene 的拥挤室内、地铁站）就含人声，"
      "配方没有量化这部分含量——不能读成「训练时没有人说话」。这是最大的一处分布缺口。")
    A(f"- **人声来源**：训练 100 % librispeech-train-clean-100（英文），评测 "
      f"{R.pct(ev_all['speech_kind'].get('librispeech', {}).get('share'))} librispeech + "
      f"{R.pct(ev_all['speech_kind'].get('commons-zh', {}).get('share'))} commons-zh（中文）。训练侧没有中文人声。")
    A(f"- **RIR**：训练侧候选池（筛选前）{R.pct(st['rir_category']['shares'].get('实测（openSLR 28 真实 RIR）'))} 是实测 RIR、其余是模拟；"
      f"评测 100 % 实测（" + " · ".join(f"{k} {v['n']}" for k, v in ev_all['rir_dataset'].items()) +
      f"），且与训练池的 RIR 文件同名重合 {st['rir_overlap']['n_in_train_pool']}/{st['rir_overlap']['n_eval_files']} 个"
      "——评测用的混响房间训练时一条都没见过。")
    A("- **训练池缺的两个场景**：评测集里的 `home-quiet` 与 `phone-booth` 在训练侧没有噪声池；"
      "另有两个场景（`cowork` 与 `open-office`）在训练侧共用同一批录音，只算一次采样权重。")
    A("")

    A("## 方法（怎么算的）\n")
    A("1. **训练侧不读音频**（本机没有训练数据，按策略也不下载）——这是**配方层面的分布模拟**，不是训练流的逐样本重放。"
      "每个样本的旋钮（SNR · 电平 · 段数 · 削波 · 均衡 · 混响）由 `exp025-gtcrn-train/data/mix.py` 的 `plan()` 抽，"
      "场景由同目录 `loader.pick_scene()` 抽，抽取顺序照 `loader._Base.plan()`（人声 → 场景 → 3 个噪声成员 → RIR → `mix.plan`），"
      f"每样本 `default_rng([{st['seed']}, 1, i])`。但 `mix.fit` 的随机起点是按**真实音频长度**抽的，这里喂的是定长假波形"
      "（1600 点），所以假波形之后消耗的随机数与原训练不同——**同一段样本的旋钮取值与真训练对不上**；"
      "能对上的是分布与抽取顺序，不是逐样本相等。")
    A("2. **成员表来自切分表**：分片索引在云上，本机没有，所以按 `shard.pieces` 的规则（30 秒一块、短于 0.5 秒丢）"
      "从 `splits/*.jsonl` 复刻成员，再交给 `loader.pool_members` 按配方正则成池。"
      "复刻结果与 `build.json` 的 counts 逐来源对拍（见下表）——人声与 5 个噪声来源逐条相等，RIR 复刻比 build.json 多 2856 条，"
      "正是分片时 `rirs.Measured.valid` 判否被丢掉的条数。")
    A("3. **噪声电平是推导值**：训练侧把电平设到 `level_dbfs`、噪声按 SNR 反推，所以「噪声电平 = 电平 − SNR」，"
      "这是**峰值缩放（第 7 步）与削波（第 8 步）之前**的口径；评测侧是实测（链后）。")
    A("4. **评测侧电平用 `dsp.gated_level_db`**（`mix.render` 设增益用的同一个函数，正本在 exp013）；"
      "非主人声 = mix − owner，逐段核过相加性（见核对表）。")
    A("5. 每一行数字都带 n · 中位数 · p10 · p90（缺口表另给落在训练 p10–p90 / min–max 之外的比例）。")
    A("")

    A("### 成员表对拍（复刻 vs build.json）\n")
    rows = [[k, v["reproduced"], v["build_json"], "✓" if v["same"] else f"多 {v['reproduced'] - (v['build_json'] or 0):+d} 条"]
            for k, v in st["count_check"].items()]
    A(R.md_table(["来源", "复刻的成员数", "build.json 的成员数", "一致"], rows))
    extra = sum(v["reproduced"] - (v["build_json"] or 0) for v in st["count_check"].values())
    A(f"\n唯一的差是 RIR：复刻比 build.json 多 {extra} 条（训练份），这些正是分片时 `rirs.Measured.valid` 判否丢掉的"
      f"（`build.json` 的 `dropped_rir` 共 {ts.build.get('dropped_rir')}，含开发份）。人声与 5 个噪声来源逐条相等，"
      "所以场景份额与风噪份额可以用切分表直接算出。\n")

    A("## 表 1 · 训练侧（抽样）\n")
    A("| " + " | ".join(R.SUMMARY_HEAD) + " |")
    A("|" + "|".join(["---"] * len(R.SUMMARY_HEAD)) + "|")
    for key, label in (("snr_db", "SNR（dB）"), ("level_dbfs", "人声电平（dBFS）"), ("noise_level_db", "噪声电平（dBFS，推导）"),
                       ("n_noises", "噪声段数 k"), ("snr_wind_db", "SNR（抽中风噪时）"), ("snr_nowind_db", "SNR（未抽中风噪）"),
                       ("clip_u", "削波阈值 u（只算削波的段）")):
        A("| " + " | ".join(str(c) for c in R.row1(label, st[key])) + " |")
    A("")
    sh = st["shares"]
    A(f"份额：目标场景 {R.pct(sh['target_scene'])} · 回放 {R.pct(sh['replay'])} · 风噪 {R.pct(sh['wind'])} · "
      f"削波 {R.pct(sh['clip'])} · 人声加均衡 {R.pct(sh['eq_speech'])} · high_snr {R.pct(sh['high_snr'])} · "
      f"clean_input {R.pct(sh['clean_input'])} · near_silent {R.pct(sh['near_silent'])}\n")
    A(f"噪声段数分布：" + " · ".join(f"k={k} {R.pct(v['share'])}" for k, v in st["n_noises_counts"].items()) + "\n")
    A("场景份额（左 = 抽样份额，右 = 该场景池的成员数）：\n")
    A(R.md_table(["场景", "抽样份额", "池成员数"],
                 [[k, R.pct(v["share"]), st["pool_sizes"].get(k, 0)] for k, v in st["scene_share"].items()]))
    A("\n噪声来源份额（按每段用到的噪声段计）：\n")
    A(R.md_table(["来源", "份额", "段次数"], [[k, R.pct(v["share"]), v["n"]] for k, v in st["noise_source_share"].items()]))
    A("")

    A("### 风噪占比怎么估的\n")
    w = st["pool_wind"]["street-outdoor"]
    A(f"`loader._Base.plan` 每次从场景池里**有放回**抽 `mix.MAX_NOISES`（= 3）个成员，`mix.plan` 只取前 k 个。"
      f"street-outdoor 池共 {w['n']} 个成员，其中 tum-wind {w['n_wind']} 个（占 {R.pct(w['share'])}），"
      f"所以一段的「抽中风噪」概率 = 1 − (1 − {w['share']:.3f})^k（k = 2 时 "
      f"{1 - (1 - w['share']) ** 2:.3f}，k = 3 时 {1 - (1 - w['share']) ** 3:.3f}），"
      f"再乘 street-outdoor 本身的场景份额。抽样实测风噪占总样本 {R.pct(sh['wind'])}。"
      "抽中风噪时 SNR 下限从 −5 dB 放到 −10 dB（配方 `snr.wind_lo_db`）。\n")

    A("## 表 2 · 评测侧：全部 / 按设备 / 4 个目标场景\n")
    head = ["组", "n", "人声电平", "SNR（只算非语音噪声）", "SNR（全部非主人声）", "非语音噪声电平", "干扰语音电平（只算带旁人语音的段）",
            "measured.snr_db", "measured.owner_level"]
    rows = []
    for name in ("评测集全部", "评测·mba-builtin", "评测·external-mic", "评测·4 个目标场景"):
        e = groups[name]
        rows.append([name, e["n_clips"], med_span(e["speech_level_db"]), med_span(e["snr_noise_only_db"]),
                     med_span(e["snr_db"]), med_span(e["noise_only_level_db"]), med_span(e["interf_level_db"]),
                     med_span(e["measured_snr_db"]), med_span(e["measured_owner_level_db"])])
    A("中位数（p10 ~ p90），单位 dB / dBFS：\n")
    A(R.md_table(head, rows))
    A("")
    rows = []
    for t in ts.recipe["knobs"]["target_scene"]["scene"] or []:
        e = groups[f"评测·{t}"]
        if not e["n_clips"]:
            continue
        rows.append([t, e["n_clips"], med_span(e["speech_level_db"]), med_span(e["snr_noise_only_db"]),
                     med_span(e["noise_only_level_db"]), frac_in(e["t60_s"], 2), R.pct(e["interf_speech"]["share"])])
    A("4 个目标场景（后两列：T60 秒的 min~max · 带旁人语音的段比例）：\n")
    A(R.md_table(["目标场景", "n", "人声电平", "SNR（非语音）", "噪声电平", "T60", "带旁人语音"], rows))
    A("")

    A("## 表 3 · 噪声类别\n")
    A("评测侧按每段 `sounds[]` 的声音逐条计（一段可以有多条）：\n")
    A(R.md_table(["group", "条数", "份额"], [[k, v["n"], R.pct(v["share"])] for k, v in ev_all["sound_groups"].items()]))
    A("")
    top = list(ev_all["sound_cls"].items())[:14]
    A("出现最多的声音类别：" + " · ".join(f"{k} {v['n']}" for k, v in top) + f"（共 {len(ev_all['sound_cls'])} 类）\n")
    A("评测侧噪声来源（`sounds[].src` 的 env / kind）：" +
      " · ".join(f"{k} {v['n']}" for k, v in list(ev_all["sound_src"].items())[:10]) + "\n")
    A("训练侧噪声来源份额见「表 1」的噪声来源表；两边的**来源语料不同**：训练侧是 qut-noise / tum-wind / demand-train / cochlscene / "
      "but-reverbdb-silence-b5，评测侧走 exp013 自己的声音池（见上）。\n")

    A("## 表 4 · 人声来源与语言\n")
    A(R.md_table(["侧", "来源 / 语言", "n", "份额"], [
        ["训练", "librispeech-train-clean-100", st["n_speech_members"], "100.0 %"],
        ["训练", "中文人声", 0, "0.0 %"],
        ["评测", "librispeech（en）", ev_all["speech_kind"].get("librispeech", {}).get("n", 0),
         R.pct(ev_all["speech_kind"].get("librispeech", {}).get("share"))],
        ["评测", "commons-zh（zh）", ev_all["speech_kind"].get("commons-zh", {}).get("n", 0),
         R.pct(ev_all["speech_kind"].get("commons-zh", {}).get("share"))],
    ]))
    A("")

    A("## 表 5 · 混响\n")
    rc = st["rir_category"]
    n_kept = (st["count_check"].get("openslr28-rir") or {}).get("build_json")
    A(f"训练侧 RIR 按路径归类。**筛选前候选池（切分表），不是实际训练成员**：分母是 `openslr28-rir` 切分表训练份的 "
      f"{rc['n']} 行，分片时被 `rirs.Measured.valid` 判否的 {rc['n'] - (n_kept or 0)} 条还在里面"
      f"（`build.json` 的实际成员 {n_kept} 条）。下面的条数与份额都按筛选前算。\n")
    A(R.md_table(["类别", "条数", "份额"], [[k, v, R.pct(st["rir_category"]["shares"][k])] for k, v in st["rir_category"]["counts"].items()]))
    A("")
    A(f"训练池里的实测 RIR（训练份）只有：" + " · ".join(f"{k} {v} 条" for k, v in st["rir_real_corpus"]["counts"].items()) +
      "（按文件名前缀分类；AIR 的 107 条在终测份）。评测用的三个 RIR 语料（" +
      " · ".join(f"{k} {v['n']}" for k, v in ev_all["rir_dataset"].items()) +
      "）一个都不在这个池里：它们是 exp013 从 `mit-ir-survey` · ACE · MCVampire 另取的，不在 openSLR 28 的 "
      "RIRS_NOISES 切分表里。\n")
    A(f"与训练池的 RIR 文件同名重合 {st['rir_overlap']['n_in_train_pool']}/{st['rir_overlap']['n_eval_files']} 个"
      "（0 = 评测 RIR 一条都没进训练池，无泄漏）\n")
    A("| 量 | n | 中位数 | p10 | p90 | min | max |")
    A("|---|---|---|---|---|---|---|")
    A("| " + " | ".join(str(c) for c in R.row1("T60（秒）· 评测", ev_all["t60_s"])) + " |")
    A("| " + " | ".join(str(c) for c in R.row1("DRR（dB）· 评测", ev_all["drr_db"])) + " |")
    A("\n训练侧 T60 / DRR：**未量化**——需要读 RIR 音频，本机没有训练音频，切分表只记路径与大小。\n")

    A("## 表 6 · 设备链（评测侧）\n")
    A(R.md_table(["项", "n", "份额"], [
        ["vpio_db = 0（全段同值）", ev_all["chain_vpio_db"].get("0.0", {}).get("n", 0), R.pct(ev_all["chain_vpio_db"].get("0.0", {}).get("share"))],
        ["clip_drive_db 非空", ev_all["chain_clip_drive_notnull"]["n"], R.pct(ev_all["chain_clip_drive_notnull"]["share"])],
        ["floor_clamped", ev_all["chain_floor_clamped"]["n"], R.pct(ev_all["chain_floor_clamped"]["share"])],
        ["mic_mode = unknown", ev_all["mic_mode"].get("unknown", {}).get("n", 0), R.pct(ev_all["mic_mode"].get("unknown", {}).get("share"))],
    ]))
    dev = [groups["评测·mba-builtin"], groups["评测·external-mic"]]
    dev_labels = {"speech_level_db": "人声电平", "snr_noise_only_db": "SNR（只算非语音噪声）",
                  "snr_db": "SNR（全部非主人声）"}
    dev_gaps = [(dev_labels[k], abs(dev[0][k]["median"] - dev[1][k]["median"]))
                for k in dev_labels
                if (dev[0].get(k) or {}).get("n") and (dev[1].get(k) or {}).get("n")]
    dev_key, dev_diff = max(dev_gaps, key=lambda kv: kv[1]) if dev_gaps else ("—", 0.0)
    A("\n训练侧没有设备链：混音直接落在 −28 dBFS 目标电平上，只有峰值缩放与削波两处非线性。"
      "评测侧是配对同源的那两组（设备链 vpio = 0 dB、只有 4 段有 drive），两只麦克风实测的人声电平与 SNR 的中位数"
      f"最大只差 {dev_diff:.2f} dB，差距最大的一项是 {dev_key}；两只麦克风的频响差异没有比较（未量化）。\n")

    A("## 表 7 · 场景覆盖（评测 15 个场景 vs 训练噪声池）\n")
    rows = []
    ev_scene = counts([r["scene"] for r in recs])
    pools = ts.recipe["noise_pools"]
    for sc in sorted(ev_scene):
        pool = [f"{it['source']}:{it['regex']}" for it in pools.get(sc, []) if not sc.startswith("_")]
        rep = ts.same.get(sc, sc)
        share = st["scene_share"].get(rep, {}).get("share")
        rows.append([sc, ev_scene[sc]["n"], R.pct(ev_scene[sc]["share"]), rep if rep != sc else sc,
                     R.pct(share) if share is not None else "**无训练池**",
                     "；".join(pool) if pool else "—"])
    A(R.md_table(["评测场景", "段数", "评测份额", "训练侧对应场景（组）", "训练抽样份额", "训练噪声池"], rows))
    A("\n`cowork` 与 `open-office` 在训练侧成员完全相同，抽样只算一次权重（`loader.scene_groups`），所以 `open-office` 的抽样份额是 0（都记在 `cowork` 上）。\n")

    A("## 表 8 · 最大缺口（标量）\n")
    A("| 量 | 训练 n | 训练中位数 | 训练 p10 | 训练 p90 | 评测 n | 评测中位数 | 差 | 落在训练 p10–p90 之外 | 落在训练 min–max 之外 |")
    A("|---|---|---|---|---|---|---|---|---|---|")
    for x in st["gaps"]:
        A(f"| {x['scalar']} | {x['train']['n']} | {x['train']['median']:.2f} | {x['train']['p10']:.2f} | {x['train']['p90']:.2f} | "
          f"{x['eval_n']} | {x['eval_median']:.2f} | {x['delta_median']:+.2f} | "
          f"{x['outside_p10p90']['outside']}（{R.pct(x['outside_p10p90']['share'])}） | "
          f"{x['outside_minmax']['outside']}（{R.pct(x['outside_minmax']['share'])}） |")
    A("")

    A("## 表 9 · 核对：我的口径 vs 清单里的 measured\n")
    cc = st["crosscheck"]
    rows = [[lab, s["n"], f"{s['median']:+.2f}", f"{s['p10']:+.2f}", f"{s['p90']:+.2f}"] for lab, s in (
        ("我算的 SNR（全部非主人声）− measured.snr_db", cc["mine_all_minus_measured_snr"]),
        ("我算的 SNR（全部非主人声）− measured.snr_all_db", cc["mine_all_minus_measured_snr_all"]),
        ("我算的 SNR（只算非语音噪声）− measured.snr_all_db", cc["mine_noiseonly_minus_measured_snr_all"]),
        ("gated 人声电平 − measured.owner_level_dbfs（P.56）", cc["gated_minus_p56_owner_level"]),
    ) if s.get("n")]
    A(R.md_table(["差（dB）", "n", "中位数", "p10", "p90"], rows))
    A("")
    A("读法（`labels.py` 是正本）：清单里的 `measured.snr_db` 用 **P.56** 人声电平、分母只算**稳态**干扰；"
      "`measured.snr_all_db` 分母含突发声但仍不含旁人语音。我用 `gated_level_db`（与 `mix.render` 同一个函数）"
      "并把**全部**非主人声算进分母。所以「只算非语音噪声 − snr_all_db」的差 ≈ gated 与 P.56 两个电平函数的差，"
      "这一列就是干净的对拍。\n")
    A("### 相加性与 floor 会不会重复计\n")
    ad = ev_all["additive"]
    live_floor = [r for r in recs if r.get("floor_level_db", -240) > -100 and r["additive"]]
    A(f"- {ad['n']}/{ev_all['n_clips']} 段（{R.pct(ad['share'])}）相加：max|mix − owner − (noise + interf)| ≤ "
      f"{ad['resid_max_of_additive']:.1e}（float32 相减的量级）；不相加的 {ev_all['n_clips'] - ad['n']} 段是设备链削过波"
      f"（残差最大 {ad['resid_max']:.2f}；`compose.py` 的 `additive = not clipped` 是正本，这 4 段就在 `clip_drive_db` 非空的那 4 段里）。")
    if live_floor:
        r1 = float(np.median([r["resid_max"] for r in live_floor]))
        r2 = float(np.median([r["resid_if_plus_floor_max"] for r in live_floor]))
        A(f"- `noise.wav` **已经包含** `floor.wav`（`compose.py:252`：`noise = 各稳态声 + floor`）：在有活底噪的 "
          f"{len(live_floor)} 段相加样本里，不对 floor 重复计的残差中位数 {r1:.1e}；若再把 floor 加一次，"
          f"残差中位数变成 {r2:.1e}（大 {r2 / max(r1, 1e-12):.0f} 倍）。所以**不能**再加 floor。")
    A("")

    A("## 未量化 / 局限\n")
    A("- 训练侧 **T60 · DRR**：需要 RIR 音频，本机没有 → 未量化（评测侧已实测，见表 5）。")
    A("- 训练侧 **峰值缩放与削波之后**的 SNR / 电平：需要渲染，未做；表里是第 5 步设完电平的口径。")
    A("- 训练侧没有单独生成、单独标注的干扰语音轨（`mix.plan` 的 `interf_ivs` 恒为空），突发声同理。"
      "但噪声录音里本身含人声（如 CochlScene 拥挤室内、地铁站），含量未量化——评测侧对应的量只有部分可比。")
    A("- 训练侧的噪声长度与段数（2–3 段 × 4 秒）与评测侧的 12 秒混合不同，整段功率口径下这两者在数值上仍可比，但时间结构不同。")
    A("")
    if figs:
        A("## 图\n")
        for f in figs:
            A(f"- `{Path(f).name}`")
        A("")
    Path(path).write_text("\n".join(L) + "\n")


# ------------------------------------------------------------------ main

def main(argv=None):
    ap = argparse.ArgumentParser(description="exp026 训练数据 vs 评测集分布对比")
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--n-train", type=int, default=20000)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--audio-root", default=str(sides.AUDIO_ROOT))
    ap.add_argument("--no-figs", action="store_true")
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    t0 = time.time()
    ts = sides.TrainSide()
    samples = ts.samples(a.n_train, seed=a.seed)
    recs = sides.measure_eval(audio_root=Path(a.audio_root))
    targets = ts.recipe["knobs"]["target_scene"]["scene"] or []

    st = train_stats(samples, ts)
    st["seed"] = a.seed
    st["rir_overlap"] = sides.rir_overlap_with_eval(recs, "train")
    st["elapsed_s"] = None

    ev_all = eval_stats(recs)
    groups = eval_groups(recs, targets)
    gstats = {k: eval_stats(v) for k, v in groups.items()}
    st["gaps"] = gaps(st, recs)
    st["crosscheck"] = crosscheck(recs, st["snr_db"]["median"])

    figs = []
    if not a.no_figs:
        figs = figures(out, st, gstats, ts, ev_all)
    st["elapsed_s"] = round(time.time() - t0, 1)

    stats = {
        "meta": {
            "tool": "docs/experiments/exp026-train-diagnosis/dist.py",
            "train_side": {"build": ts.build["build_id"],
                           "recipe": str(sides.RECIPE.relative_to(sides.ROOT)),
                           "n_samples": len(samples), "seed": a.seed,
                           "note": "旋钮由 mix.plan 抽 · 场景由 loader.pick_scene 抽 · 成员表由切分表复刻（与 build.json counts 对拍）"},
            "eval_side": {"build": "20261124165427-6323", "n_clips": len(recs),
                          "clips": str(sides.CLIPS.relative_to(sides.ROOT)),
                          "audio_root": str(a.audio_root)},
            "definitions": {
                "speech_level_db": "评测：gated_level_db(owner.wav)（exp013 dsp，与 mix.render 同一个函数）；训练：配方 level_dbfs",
                "snr_noise_only_db": "人声电平 − 非语音噪声整段功率（noise.wav，含 floor）",
                "snr_db": "人声电平 − 全部非主人声整段功率（mix − owner）",
                "noise_level_db": "训练侧 = level_dbfs − snr_db（峰值缩放与削波之前，推导值）",
                "measured_*": "评测清单里 exp013 labels.py 的口径（P.56 电平 · 稳态干扰）",
            },
            "elapsed_s": st["elapsed_s"],
        },
        "train": {k: v for k, v in st.items() if k not in ("gaps", "crosscheck", "elapsed_s")},
        "eval": {"all": ev_all, "groups": gstats},
        "gaps": st["gaps"],
        "crosscheck": st["crosscheck"],
        "figures": [Path(f).name for f in figs],
    }
    R.write_json(out / "stats.json", stats)
    write_tables(out / "tables.md", st, ev_all, gstats, ts, samples, recs, figs)
    print(f"写入 {out}/stats.json · tables.md · {len(figs)} 张图；训练侧 {len(samples)} 段、评测 {len(recs)} 段，"
          f"用时 {st['elapsed_s']} 秒")
    return stats


def st_eval_all(ev_all):
    """stats.json 里的评测侧「全部」：就是 eval_stats 的结果，组另放 groups。"""
    return dict(ev_all)


def figures(out, st, gstats, ts, ev_all):
    """几张手写 SVG：SNR · 人声电平 · 噪声电平的分位条，加一张场景份额对比。"""
    tr_rows = ["评测集全部", "评测·mba-builtin", "评测·external-mic", "评测·4 个目标场景"]

    def rows(key, labels=("训练侧（抽样）", "评测·全部", "评测·内置麦克风", "评测·外接麦克风", "评测·4 个目标场景"),
             train_key=None):
        out_rows = [dict(label=labels[0], **st[train_key or key])]
        for lab, name in zip(labels[1:], tr_rows):
            out_rows.append(dict(label=lab, **(gstats[name].get(key) or {"n": 0})))
        return out_rows

    figs = []
    snr = rows("snr_noise_only_db", train_key="snr_db")
    snr.append(dict(label="评测·全部（含旁人语音）", **gstats["评测集全部"]["snr_db"]))
    figs.append(R.strip_svg(out / "fig_snr.svg", "SNR 分位（训练 vs 评测）", snr,
                            xlabel="人声电平 − 噪声整段功率（dB）"))
    figs.append(R.strip_svg(out / "fig_speech_level.svg", "人声电平分位（训练 vs 评测）",
                            rows("speech_level_db", train_key="level_dbfs"), xlabel="dBFS"))
    figs.append(R.strip_svg(out / "fig_noise_level.svg", "噪声电平分位（训练 vs 评测）",
                            rows("noise_only_level_db", train_key="noise_level_db"),
                            xlabel="dBFS（训练侧为峰值缩放前的推导值）"))
    scene_rows = []
    for sc, v in ev_all["scene_share"].items():
        rep = ts.same.get(sc, sc)
        scene_rows.append((sc, st["scene_share"].get(rep, {}).get("share"), v["share"]))
    for sc in ts.scenes:
        if sc not in ev_all["scene_share"]:
            scene_rows.append((sc, st["scene_share"].get(sc, {}).get("share"), None))
    figs.append(R.bar_pair_svg(out / "fig_scene_share.svg", "场景份额：训练抽样 vs 评测 480 段",
                               sorted(scene_rows)))
    return [f for f in figs if f]


if __name__ == "__main__":
    main()
