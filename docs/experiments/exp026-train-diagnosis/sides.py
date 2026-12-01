"""exp026 · 两侧的取数：训练侧按配方 + 混音代码 + 切分表抽样，评测侧从本地音频实测。

训练侧（本机没有训练音频，按策略也不下载）：
- 旋钮（SNR · 电平 · 段数 · 削波 · 均衡 · 混响）全部由 `mix.plan` 抽，**不另写一份分布**——正本仍是
  `exp025-gtcrn-train/data/recipe.json` + `mix.py`
- 场景由 `loader.pick_scene` 抽，`same`/`scene_groups` 也来自 `loader`，同样是正本
- 唯一由本文件复刻的是「切分表的行 → 分片索引里的成员」这一步（`shard.pieces` 的 30 秒切片与跳过规则）：
  分片索引在云上，本机没有。复刻结果逐来源与 `builds/df759bb8d606a209/build.json` 的 counts 对拍：
  人声 · 噪声五来源逐条相等，RIR 差 2856 条 = 分片时 `rirs.Measured.valid` 判否被丢的数量（build.json dropped_rir
  共 3307，其中训练份 2856 · 开发份 451，两边各自对得上）
- RNG 的抽取顺序照 `loader._Base.plan`：人声 → 场景 → 3 个噪声成员 → RIR → `mix.plan`。每个样本用
  `default_rng([seed, SPLIT_CODE["train"], i])`；但喂的是定长假波形，`mix.fit` 抽截取起点用的随机数
  范围随真实音频长度变，所以**只保证分布与抽取顺序一致，不是逐样本重放真训练流**。传一条假 IR 只是为了让
  `mix.plan` 的混响分支照样消耗一个随机数（本配方 reverb.prob = 1.0，真训练每段都卷）

评测侧：`exp013` build 20261124165427-6323 的 480 段，音频在 AUDIO_ROOT 下。
- 人声电平 = `dsp.gated_level_db(owner.wav)`（**与 mix.render 同一个电平函数，正本在 exp013**）
- 非主人声 = mix − owner（相加性逐段数值核过：残差 max|·| ≤ ADD_TOL 记为相加）；不相加的 4 段用 noise + interf
- `noise.wav` 里**已含** `floor.wav`（compose.py:252 正本），再加一次就重复计，见 out/tables.md 的核对表
- SNR = 人声电平 − 非主人声**整段功率**；`noise_only` 那一栏只算非语音噪声（口径更接近训练侧的噪声堆）
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
EXP = HERE.parents[0]  # docs/experiments（本文件在 docs/experiments/exp026-train-diagnosis/ 下）
ROOT = HERE.parents[2]  # 仓库根
T = EXP / "exp025-gtcrn-train" / "data"  # 冻结：只 import，不改
E = EXP / "exp013-scene-suite"  # 冻结：只 import，不改
for _p in (str(T), str(E)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import loader  # noqa: E402  正本：pick_scene · scene_groups · scene_same · pool_members
import mix  # noqa: E402  正本：plan（旋钮抽样）· power_db
import shard  # noqa: E402  正本：CHUNK_S（切分表的行 → 分片成员）
import split as split_mod  # noqa: E402  正本：load_split（带哈希核对）
from dsp import gated_level_db  # noqa: E402  正本：电平函数（mix.render 同一个）

RECIPE = T / "recipe.json"
BUILD = T / "builds" / "df759bb8d606a209" / "build.json"
CLIPS = E / "builds" / "20261124165427-6323" / "clips.jsonl"
AUDIO_ROOT = Path("/Users/allenchen/xingan-chen/B-MyCreate/5-App/noise_canceling")
SEG_N = 1600  # 假波形只要够长：mix.fit 的随机数用法与真音频一致（长音频截片段，短波形循环）
ADD_TOL = 1e-3  # 相加性判据：float32 相减的残差量级 1e-8，链上削过的段 0.2 以上


# ------------------------------------------------------------ 训练侧：切分表 → 成员

def split_members(source, split_="train"):
    """复刻 shard.pieces：带 segments 的行按 CHUNK_S 切块（短于 0.5 秒的块丢），否则整文件一条。
    返回 [{key, src_path}]，写法与分片索引里的成员字典同字段（loader.pool_members 按 src_path 匹配正则）。"""
    _, rows = split_mod.load_split(source)
    out = []
    for r in rows:
        if "segments" in r:
            for sp, (a, b) in sorted(r["segments"].items()):
                if sp != split_:
                    continue
                step = int(shard.CHUNK_S * r["sr"])
                for s0 in range(a, b, step):
                    s1 = min(b, s0 + step)
                    if s1 - s0 < int(0.5 * r["sr"]):
                        continue
                    out.append({"key": f"{r['path']}@{s0}", "src_path": r["path"]})
        elif r["split"] == split_:
            out.append({"key": r["path"], "src_path": r["path"], "unit": r["unit"]})
    return out


def fake_index(sources, split_="train"):
    """loader.pool_members 要的形状：{"sources": {来源: {份: {"members": [...]}}}}。"""
    return {"sources": {s: {"kind": "repro", split_: {"members": split_members(s, split_)}} for s in sources}}


class TrainSide:
    """训练侧抽样器：成员表来自切分表，池 / 场景组 / 场景抽取全部交给 loader 的正本函数。"""

    def __init__(self, recipe_path=RECIPE, build_path=BUILD, split_="train"):
        self.recipe = loader.load_recipe(recipe_path)
        self.build = json.loads(Path(build_path).read_text())
        self.split = split_
        K = self.recipe["noise_pools"]
        self.sources = sorted({it["source"] for k, items in K.items() if not k.startswith("_") for it in items})
        # 对拍也要看人声与 RIR：分片时被丢掉的 RIR 只会在这里显形
        self.all_sources = sorted(set(self.sources) | set(self.recipe["speech"]["train"]) | set(self.recipe["rir"]))
        self.idx = fake_index(self.all_sources, split_)
        self.pools, self.missing = loader.pool_members(self.idx, self.recipe, split_)
        self.groups = loader.scene_groups(self.pools)
        self.same = loader.scene_same(self.groups)
        self.scenes = sorted(self.pools)
        self.n_speech = sum(self.build["counts"][s][split_] for s in self.recipe["speech"]["train"])
        self.n_rir = sum(self.build["counts"][s][split_] for s in self.recipe["rir"])
        self._dummy_ir = None

    # -- 对拍：复刻的成员数 vs build.json 的 counts（人声与噪声应逐条相等；RIR 差的是分片时丢掉的那些）
    def count_check(self):
        out = {}
        for name, rec in self.idx["sources"].items():
            got = len(rec[self.split]["members"])
            want = self.build["counts"].get(name, {}).get(self.split)
            out[name] = {"reproduced": got, "build_json": want, "same": got == want}
        return out

    def pool_wind(self, scene="street-outdoor"):
        """该场景噪声池里的风噪成员份额：loader._Base 每次从池里**有放回**抽 MAX_NOISES 个成员，
        mix.plan 再取前 k 个 —— 所以每段的命中概率 = 1 − (1 − w)^k，w = 风噪成员占池比例。"""
        pool = self.pools.get(scene) or []
        n_wind = sum(1 for _m, w, _src in pool if w)
        return {"scene": scene, "n": len(pool), "n_wind": n_wind, "share": (n_wind / len(pool)) if pool else None}

    def pool_source_share(self, scene):
        pool = self.pools.get(scene) or []
        out = {}
        for _m, _w, src in pool:
            out[src] = out.get(src, 0) + 1
        return {k: v / len(pool) for k, v in out.items()} if pool else {}

    def dummy_ir(self):
        """一条假 RIR（只为让 mix.plan 的混响分支消耗同样的随机数；它的 T60 不进任何统计）。"""
        if self._dummy_ir is None:
            from rirs import Measured  # exp013 正本
            rng = np.random.default_rng(20261127)
            n = 4096  # 短于 3 × 50 ms 时 rirs.tail_end_db 直接判 0（不可用），长度不能再压
            env = np.exp(-6.9 * np.arange(n) / 16000 / 0.1)
            ir = rng.normal(0, 1, n) * env
            ir[:8] = 0.0
            ir[8] = 1.0
            if not Measured("openslr28", "", "exp026-dummy", 0, ir, 1.0).valid:
                raise RuntimeError("假 IR 没通过 rirs.Measured.valid：随机数流会与真训练不同，先换一条")
            self._dummy_ir = ir
        return self._dummy_ir

    def samples(self, n, seed=0, seg_n=SEG_N):
        """n 个样本的旋钮与场景。抽取顺序与 loader._Base.plan 一致；每个样本由 (seed, 1, i) 决定。"""
        K = self.recipe["knobs"]
        ir = self.dummy_ir()
        speech = np.full(seg_n, 0.1)
        noise = np.full(seg_n, 0.1)
        out = []
        for i in range(int(n)):
            rng = np.random.default_rng([int(seed), loader.SPLIT_CODE[self.split], int(i)])
            rng.integers(self.n_speech)  # 人声成员（不读音频，只消耗同样的随机数）
            scene, replay = loader.pick_scene(rng, K["target_scene"], K["replay"], self.scenes, same=self.same)
            pool = self.pools[scene]
            picks = [pool[int(j)] for j in rng.integers(len(pool), size=mix.MAX_NOISES)]
            rng.integers(self.n_rir)  # RIR 成员
            pl = mix.plan(rng, speech, [(noise, w, f"{src}:{m['key']}") for m, w, src in picks], ir, K, seg_n)
            meta = pl.meta
            snr = meta["snr_db"]
            lv = meta["level_dbfs"]
            out.append({
                "i": i, "scene": scene, "replay": replay,
                "snr_db": None if meta["clean_input"] else snr,
                "level_dbfs": lv,
                # 第 5 步设完电平、峰值缩放（第 7 步）与削波（第 8 步）之前的口径：噪声电平 = 电平 − SNR
                "noise_level_db": None if meta["clean_input"] else lv - snr,
                "n_noises": meta["n_noises"],
                "noise_sources": tuple(meta["noises"]),
                "wind": bool(meta["wind"]),
                "high_snr": bool(meta["high_snr"]),
                "clean_input": bool(meta["clean_input"]),
                "near_silent": bool(meta["near_silent"]),
                "clip_u": float(pl.clip_u),
                "eq_speech": not bool(np.array_equal(pl.eq_speech, mix.IDENTITY)),
            })
        return out


# ------------------------------------------------------------ 评测侧：实测

def load_clips(path=CLIPS):
    return [json.loads(line) for line in Path(path).read_text().splitlines() if line.strip()]


def levels_from_stems(a):
    """四轨（mix · owner · noise · interf，numpy，可多带一条 floor）→ 电平与 SNR，不碰文件。
    电平用 `gated_level_db`（与 `mix.render` 设增益同一个函数）；
    SNR = 人声电平 − 非主人声整段功率（`mix.power_db`，与 render 里算噪声功率同一个函数）。"""
    sp = gated_level_db(a["owner"])
    nonowner = a["mix"] - a["owner"]
    resid = nonowner - (a["noise"] + a["interf"])
    additive = bool(float(np.max(np.abs(resid))) <= ADD_TOL)
    noise_lvl = mix.power_db(nonowner) if additive else mix.power_db(a["noise"] + a["interf"])
    noise_only = mix.power_db(a["noise"])
    out = {
        "speech_level_db": sp,
        "nonowner_level_db": noise_lvl,
        "noise_only_level_db": noise_only,
        "interf_level_db": mix.power_db(a["interf"]),
        "snr_db": sp - noise_lvl,
        "snr_noise_only_db": sp - noise_only,
        "additive": additive,
        "resid_max": float(np.max(np.abs(resid))),
    }
    if a.get("floor") is not None:  # 多算一条：floor 再加一次会让残差变大（证明 noise 已含 floor）
        out["floor_level_db"] = mix.power_db(a["floor"])
        out["resid_if_plus_floor_max"] = float(np.max(np.abs(resid - a["floor"])))
    return out


def measure_clip(c, audio_root=AUDIO_ROOT):
    """一段的实测：读 5 条轨，电平用 exp013 的 gated_level_db（与 mix.render 同一个函数）。"""
    a = {k: sf.read(str(Path(audio_root) / c["audio"][k]), dtype="float32")[0]
         for k in ("mix", "owner", "noise", "interf", "floor")}
    sounds = c["sounds"]
    has_speech_sound = any(s.get("is_speech") for s in sounds)
    return {
        "id": c["id"], "scene": c["scene"], "device": c["device"], "tier": c["tier"],
        "lang": c["lang"], "speech_kind": c["targets"][0]["src"]["kind"],
        **levels_from_stems(a),
        "has_interf_speech": bool(has_speech_sound or c["measured"].get("sir_db") is not None),
        "n_sounds": len(sounds),
        "sound_groups": tuple(s["group"] for s in sounds),
        "sound_cls": tuple(s["cls"] for s in sounds),
        "sound_src": tuple(s["src"].get("env") or s["src"].get("kind") for s in sounds),
        "sounds_is_speech": tuple(bool(s.get("is_speech")) for s in sounds),
        "measured_snr_db": c["measured"].get("snr_db"),
        "measured_snr_all_db": c["measured"].get("snr_all_db"),
        "measured_sir_db": c["measured"].get("sir_db"),
        "measured_owner_level_db": c["measured"].get("owner_level_dbfs"),
        "nominal_snr_db": c["nominal"].get("snr_db"),
        "nominal_sir_db": c["nominal"].get("sir_db"),
        "t60_s": c["measured"].get("t60_s"),
        "drr_db": c["measured"].get("drr_db"),
        "rir_dataset": c["targets"][0]["src"]["rir"].get("dataset"),
        "rir_file": c["targets"][0]["src"]["rir"].get("file"),
        "rir_kind": c["targets"][0]["src"]["rir"].get("kind"),
        "vpio_db": c["chain"].get("vpio_db"),
        "clip_drive_db": c["chain"].get("clip_drive_db"),
        "floor_clamped": bool(c["chain"].get("floor_clamped")),
        "mic_mode": c.get("mic_mode"),
    }


def measure_eval(clips=None, audio_root=AUDIO_ROOT):
    clips = load_clips() if clips is None else clips
    return [measure_clip(c, audio_root) for c in clips]


# ------------------------------------------------------------ 混响根源：训练池的类别份额（按路径）

RIR_CATS = (("simulated_rirs/smallroom/", "模拟·小房间"), ("simulated_rirs/mediumroom/", "模拟·中房间"),
            ("simulated_rirs/largeroom/", "模拟·大房间"), ("real_rirs_isotropic_noises/", "实测（openSLR 28 真实 RIR）"))


def rir_category_share(split_="train"):
    """openslr28-rir 切分表里训练份的 RIR 按路径归类。T60 本机量不出来（音频不在本机）→ 不量化。
    计数是**筛选前候选池**：分片时 `rirs.Measured.valid` 判否的会在这里显形（比 build.json 的 counts 多）。"""
    rows = split_members("openslr28-rir", split_)
    out, other = {}, 0
    for r in rows:
        p = r["src_path"]
        for frag, name in RIR_CATS:
            if frag in p:
                out[name] = out.get(name, 0) + 1
                break
        else:
            other += 1
    total = len(rows)
    if other:
        out["其他"] = other
    return {"n": total, "counts": out, "shares": {k: v / total for k, v in out.items()},
            "note": "筛选前候选池（切分表），不是实际训练成员"}


def rir_overlap_with_eval(eval_recs, split_="train"):
    """评测用的 RIR 文件有没有出现在训练池里（同名比对）：0 = 评测 RIR 完全没进训练。"""
    train_names = {Path(r["src_path"]).name for r in split_members("openslr28-rir", split_)}
    used = {(r["rir_dataset"], Path(r["rir_file"]).name) for r in eval_recs if r.get("rir_file")}
    hit = sorted(f"{d}/{f}" for d, f in used if f in train_names)
    return {"n_eval_files": len(used), "n_in_train_pool": len(hit), "hits": hit[:10]}


def eval_rir_dataset_of_train_pool(split_="train"):
    """训练池里实测 RIR 是哪个语料（按文件名前缀）：REVERB2014 / AIR / RWCP / MIT(h) / 其它。"""
    rows = [r["src_path"] for r in split_members("openslr28-rir", split_) if "real_rirs" in r["src_path"]]
    out = {}
    for p in rows:
        name = Path(p).name
        if name.startswith("RVB2014"):
            k = "REVERB2014"
        elif name.startswith("air_"):
            k = "AIR"
        elif name.startswith("RWCP"):
            k = "RWCP"
        elif re.match(r"h\d+_", name):
            k = "MIT"
        else:
            k = "其它"
        out[k] = out.get(k, 0) + 1
    return {"n": len(rows), "counts": out}
