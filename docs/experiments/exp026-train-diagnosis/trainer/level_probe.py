"""假设 3：每个模型到底把噪声压掉多少、又把人声压低多少。

这是什么：在评测 build 的固定片段上，整段前向一遍（`losses.stft` → 模型 → `losses.istft`），写出 wav，
再按 20 ms 帧算三个读数：噪内压低量 · 人声段电平变化（对干净轨 / 对输入）。只出读数，不判成败。

用法（在本目录）：
    python level_probe.py --eval-dir D --clips a,b --model orig --model a_s1=path/best.pt \\
        --out-dir O --json probe.json

- 评测 build 目录布局：`<eval-dir>/<片段>/mix.wav` 与 `<eval-dir>/<片段>/owner.wav`（16 kHz 单声道 float）
- 模型：`orig` = 官方起点权重（`models.build("A")` + `official.load_start_state()`）；
  `名字=路径` = 一个检查点（`torch.load(...)["model"]` 装进 `models.build("A")`）
- 输出：`<out-dir>/<模型>/<片段>.wav`（16 kHz PCM_16，夹到 [-1, 1]）与 `<out-dir>/input/<片段>.wav`（输入混音，
  给 `listen_pack.py` 当「输入」对照用）
- 帧分类（与 `src/eval` 的 20 ms 帧同长）：帧长 320 样本、不重叠。人声帧 = 干净轨（owner）帧电平
  ≥ 该片段最大帧电平 − 30 dB；噪声帧 = 低于最大 − 50 dB；两者之间不参与计算（报告里给帧数）。
- 背景泵动（研究 036 第 8 节 V1）：噪声帧按「距最近人声帧多远」分两类：近 = 200 ms（10 帧）内，
  远 = 至少 500 ms（25 帧）。`pump_db` = 输出在近处比远处高多少、减去混音在近处比远处高多少；
  正值 = 人声旁边把背景放开、停顿里压低。另给 `gain_env_corr` = 帧增益 dB 与干净轨包络 dB 的相关系数。
- 纯噪输入（V1b，`--noise-only`）：没有说话的片段（`noise.wav`）整段过一遍模型，看输出电平起伏比输入大多少
  （`std_ratio_db` = 输出帧 dB 的标准差 − 输入帧 dB 的标准差）。只取输入电平高于 最大 − 60 dB 的帧。
- 人声电平两种读法：`speech_delta_db` 看人声帧的**总**输出功率（含残留噪声，会把「变小声」抬高）；
  `speech_proj_delta_db` 先投影到干净轨再读（`alpha = <y, s> / <s, s>`，20·log10|alpha|），不受残留噪声抬升；
  `residual_speech_frames_db` = 人声帧上非目标部分（`y − alpha·s`）相对目标本身有多响。
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
import torch

HERE = Path(__file__).resolve().parent
T = HERE.parents[1] / "exp025-gtcrn-train" / "trainer"  # exp025 训练代码（只读，不复制）
if str(T) not in sys.path:  # 直接跑本脚本时也要能找到 T/（测试里由 conftest.py 加）
    sys.path.insert(0, str(T))

import losses
import models
import official

SR = 16_000  # 评测 build 的采样率（正本 losses.SR）
FRAME = 320  # 20 ms
SPEECH_REL_DB = 30.0  # 人声帧：干净轨帧电平 ≥ max − 30 dB
NOISE_REL_DB = 50.0  # 噪声帧：干净轨帧电平 < max − 50 dB
DB_FLOOR = 1e-20  # 与 losses.db10 的下限一致：0 功率不会变成 −inf
NEAR_FRAMES = 10  # 200 ms：距最近人声帧 ≤ 10 帧算「近」
FAR_FRAMES = 25  # 500 ms：距最近人声帧 ≥ 25 帧算「远」
MIN_PUMP_FRAMES = 5  # 近处或远处不足 5 帧就不写 pump_db（数字太小会骗人）
MIN_CORR_FRAMES = 20  # 帧数不足 20 不写相关系数
ENV_FLOOR_DB = 60.0  # 包络下限：干净轨帧电平不高于 最大 − 60 dB 时按该值算
CORR_EPS_DB = 1e-6  # 增益或包络的起伏小于这个值（dB）算「没有起伏」：相关系数没定义，写 null
STD_FLOOR_DB = 60.0  # 纯噪起伏只算输入电平高于 最大 − 60 dB 的帧
LSD_FLOOR = 1e-8  # 对数谱距离里的功率下限（线性功率）：两边都静音的音符不该变成 −∞
HOP = 256  # 与 losses.HOP 同一个值：STFT 帧中心之间的样本数（帧映射用）


# ---------- 音频读写 ----------

def clamp_audio(x) -> np.ndarray:
    return np.clip(np.asarray(x, dtype=np.float32), -1.0, 1.0)


def write_wav(path, wav) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    sf.write(path, clamp_audio(wav), SR, subtype="PCM_16")


def read_wav(path) -> np.ndarray:
    x, sr = sf.read(str(path), dtype="float32", always_2d=False)
    if sr != SR:
        raise ValueError(f"{path} 的采样率是 {sr}，应为 {SR}")
    if x.ndim > 1:  # 多声道：取平均（评测 build 应该是单声道，这只是不崩）
        x = x.mean(axis=1)
    return np.ascontiguousarray(x, dtype=np.float32)


def clip_paths(eval_dir, clip: str) -> tuple[Path, Path]:
    d = Path(eval_dir) / clip
    mix, owner = d / "mix.wav", d / "owner.wav"
    for p in (mix, owner):
        if not p.exists():
            raise FileNotFoundError(f"评测片段缺文件：{p}")
    return mix, owner


def noise_path(eval_dir, clip: str) -> Path:
    """纯噪片段（只有 `noise.wav`，没有人声）：V1b 用。"""
    p = Path(eval_dir) / clip / "noise.wav"
    if not p.exists():
        raise FileNotFoundError(f"纯噪片段缺文件：{p}")
    return p


# ---------- 帧读数 ----------

def frame_power(x) -> np.ndarray:
    """每帧的平均功率（线性域，float64）；末尾不满一帧的样本不用（与 20 ms 帧同口径）。"""
    v = np.asarray(x, dtype=np.float64).reshape(-1)
    n = v.size // FRAME
    return (v[: n * FRAME].reshape(n, FRAME) ** 2).mean(axis=1)


def power_db(p):
    return 10.0 * np.log10(np.maximum(np.asarray(p, dtype=np.float64), DB_FLOOR))


def classify_frames(owner) -> tuple[np.ndarray, np.ndarray, float]:
    """(人声帧掩码, 噪声帧掩码, 该片段干净轨最大帧电平 dB)。整段安静时两类都空。"""
    po = frame_power(owner)
    if po.size == 0:
        empty = np.zeros(0, dtype=bool)
        return empty, empty, -200.0
    omax = float(power_db(po.max()))
    if omax <= float(power_db(0.0)):  # 整段全零：没有可参照的电平，谁也不分类
        empty = np.zeros(po.size, dtype=bool)
        return empty, empty, omax
    db = power_db(po)
    return db >= omax - SPEECH_REL_DB, db < omax - NOISE_REL_DB, omax


def _mean_db(p: np.ndarray, mask: np.ndarray) -> float | None:
    if not mask.any():
        return None
    return float(power_db(p[mask].mean()))


def noise_distance(n: int, speech: np.ndarray) -> np.ndarray | None:
    """每一帧到最近人声帧的距离（帧数）；没有人声帧时返回 None。"""
    s = np.flatnonzero(speech)
    if s.size == 0:
        return None
    idx = np.arange(n)
    pos = np.searchsorted(s, idx)
    left = np.where(pos > 0, idx - s[np.clip(pos - 1, 0, s.size - 1)], n)
    right = np.where(pos < s.size, s[np.clip(pos, 0, s.size - 1)] - idx, n)
    return np.minimum(left, right)


def gain_env_corr(p_mix, p_out, p_own, speech, noise, omax) -> float | None:
    """帧增益 dB（输出 − 混音）与干净轨包络 dB 的皮尔逊相关系数（只看人声帧与噪声帧）。

    正值 = 人声越响的地方越少压（增益跟着说话走）；负值 = 反着来。包络下限 = 最大 − 60 dB。
    """
    sel = speech | noise
    if int(sel.sum()) < MIN_CORR_FRAMES:
        return None
    gain = power_db(p_out[sel]) - power_db(p_mix[sel])
    env = np.maximum(power_db(p_own[sel]), omax - ENV_FLOOR_DB)
    if float(gain.std()) < CORR_EPS_DB or float(env.std()) < CORR_EPS_DB:
        return None  # 一边完全没有起伏（只剩浮点灰尘）：相关系数没有定义，不写 NaN
    return float(np.corrcoef(env, gain)[0, 1])


def pump_db(p_mix, p_out, near, far) -> float | None:
    """输出在近处比远处高多少、减去混音在近处比远处高多少（dB）。任一侧不足 5 帧就 null。"""
    if int(near.sum()) < MIN_PUMP_FRAMES or int(far.sum()) < MIN_PUMP_FRAMES:
        return None
    d_out = _mean_db(p_out, near) - _mean_db(p_out, far)
    d_mix = _mean_db(p_mix, near) - _mean_db(p_mix, far)
    return d_out - d_mix


def _finite_pair(ref, est):
    """两段截到相长、转 float64；差不到一帧或出现非有限数时返回 None。"""
    n = min(len(ref), len(est))
    if n == 0:
        return None
    a, b = np.asarray(ref, dtype=np.float64)[:n], np.asarray(est, dtype=np.float64)[:n]
    if not (np.all(np.isfinite(a)) and np.all(np.isfinite(b))):
        return None
    return a, b


def si_snr_db(owner, out) -> float | None:
    """整段输出的尺度不变信噪比（dB）。公式正本在 `T/losses.py` 的 `si_snr_db`（只 import，不拄）。

    干净轨整段为零（没有可比的信号）时返回 None：那时任何输出都能拿到一个好看的数字，写出来会骗人。
    """
    pair = _finite_pair(owner, out)
    if pair is None:
        return None
    ref, est = pair
    if float((ref ** 2).sum()) <= 0.0:
        return None
    t = torch.as_tensor
    val = float(losses.si_snr_db(t(est)[None], t(ref)[None])[0])
    return val if np.isfinite(val) else None


def speech_lsd_db(owner, out, speech: np.ndarray) -> float | None:
    """只看人声帧的对数谱距离（dB）：每帧先对频段取均方根（10log10|Y|² − 10log10|S|²），再对帧平均。

    - STFT 参数与 `losses.stft` 完全一致（512 / 256 / 半哈宁窗·开方）；功率下限 1e-8
    - **电平不归一化**：输出整体乘 0.5 直接读成 6.02 dB（这正是要看的「变小声」）。
    - 20 ms 帧 → STFT 帧按时间映射：STFT 帧 i 的中心在第 i·256 个样本，落在第 ⌊i·256 / 320⌋ 个 20 ms 帧。
    - 没有人声帧时返回 None（不拿噪声段的谱差冒充）。
    """
    pair = _finite_pair(owner, out)
    if pair is None or not speech.any():
        return None
    ref, est = pair
    t = torch.as_tensor
    with torch.no_grad():
        p_s = losses.stft(t(ref.astype(np.float32))[None]).pow(2).sum(-1)[0]  # (257, T_stft)
        p_y = losses.stft(t(est.astype(np.float32))[None]).pow(2).sum(-1)[0]
        d = 10 * torch.log10(p_y.clamp(min=LSD_FLOOR)) - 10 * torch.log10(p_s.clamp(min=LSD_FLOOR))
        per_frame = d.pow(2).mean(dim=0).sqrt().numpy()  # 每帧对频段取均方根 → (T_stft,)
    idx = (np.arange(per_frame.size) * HOP) // FRAME  # STFT 帧中心落在哪个 20 ms 帧
    ok = idx < speech.size
    sel = np.zeros(per_frame.size, dtype=bool)
    sel[ok] = speech[idx[ok]]
    if not sel.any():
        return None
    return float(per_frame[sel].mean())


def std_metrics(noise_in, out) -> dict:
    """纯噪输入：输入 / 输出帧 dB 的时间起伏（标准差）。只取输入电平高于 最大 − 60 dB 的帧。"""
    n = min(len(noise_in), len(out)) // FRAME
    if n == 0:
        raise ValueError("片段太短：不到一帧（320 样本）")
    p_in = frame_power(noise_in)
    p_out = frame_power(np.asarray(out, dtype=np.float64)[: n * FRAME])
    d_in = power_db(p_in)
    sel = d_in > (float(d_in.max()) - STD_FLOOR_DB)
    row = {"n_frames": int(n), "frames_used": int(sel.sum()),
           "in_std_db": None, "out_std_db": None, "std_ratio_db": None}
    if int(sel.sum()) < 2:  # 一帧（或零帧）算不出起伏
        return row
    in_std = float(d_in[sel].std())
    out_std = float(power_db(p_out[sel]).std())
    return row | {"in_std_db": in_std, "out_std_db": out_std, "std_ratio_db": out_std - in_std}


def speech_projection(owner, out, speech: np.ndarray) -> tuple[float | None, float | None]:
    """人声帧的样本拼起来，把输出投影到干净轨上：返回（投影系数 dB，残留相对人声 dB）。

    - `alpha = <y, s> / <s, s>`；`投影电平变化 = 20·log10|α|`：y = 0.5·s 时读 −6.02 dB，
      不受残留噪声抬高（旧的总功率读数 `speech_delta_db` 会被抬）。
    - `残留 = 10·log10(平均功率(y − α·s) / 平均功率(s))`：人声帧上非目标部分相对目标本身有多响。
    - 人声帧是空的、或人声全是 0（`<s, s>` = 0）时两项都写 null：那时的数字没有意义。
    """
    if not speech.any():
        return None, None
    frames_s = np.asarray(owner, dtype=np.float64).reshape(-1, FRAME)[speech]
    frames_y = np.asarray(out, dtype=np.float64).reshape(-1, FRAME)[speech]
    s, y = frames_s.reshape(-1), frames_y.reshape(-1)
    ss = float(s @ s)
    if ss <= 0.0:
        return None, None
    alpha = float(y @ s) / ss
    res = y - alpha * s
    delta = 20.0 * float(np.log10(max(abs(alpha), DB_FLOOR)))
    residual = float(power_db(float(res @ res) / res.size) - power_db(ss / s.size))
    return delta, residual


def frame_metrics(owner, mix, out) -> dict:
    """一个片段、一个模型的读数。owner / mix / out 同长（样本）。"""
    n = min(len(owner), len(mix), len(out)) // FRAME
    if n == 0:
        raise ValueError("片段太短：不到一帧（320 样本）")
    owner, mix, out = (np.asarray(x, dtype=np.float64)[: n * FRAME] for x in (owner, mix, out))
    speech, noise, omax = classify_frames(owner)
    p_mix, p_out, p_own = frame_power(mix), frame_power(out), frame_power(owner)
    noise_in, noise_out = _mean_db(p_mix, noise), _mean_db(p_out, noise)
    speech_out, speech_own, speech_mix = _mean_db(p_out, speech), _mean_db(p_own, speech), _mean_db(p_mix, speech)
    dist = noise_distance(n, speech)
    near = None if dist is None else noise & (dist <= NEAR_FRAMES)
    far = None if dist is None else noise & (dist >= FAR_FRAMES)
    proj_delta, proj_residual = speech_projection(owner, out, speech)
    return {"n_frames": int(n), "speech_frames": int(speech.sum()), "noise_frames": int(noise.sum()),
            "unused_frames": int(n - speech.sum() - noise.sum()), "owner_max_db": omax,
            "noise_in_db": noise_in, "noise_out_db": noise_out,
            "suppression_db": None if None in (noise_in, noise_out) else noise_in - noise_out,
            "speech_delta_db": None if None in (speech_out, speech_own) else speech_out - speech_own,
            "speech_proj_delta_db": proj_delta,
            "residual_speech_frames_db": proj_residual,
            "speech_mix_delta_db": None if None in (speech_out, speech_mix) else speech_out - speech_mix,
            "near_frames": 0 if near is None else int(near.sum()),
            "far_frames": 0 if far is None else int(far.sum()),
            "pump_db": None if near is None else pump_db(p_mix, p_out, near, far),
            "gain_env_corr": gain_env_corr(p_mix, p_out, p_own, speech, noise, omax),
            "si_snr_db": si_snr_db(owner, out),
            "speech_lsd_db": speech_lsd_db(owner, out, speech)}


# ---------- 模型 ----------

def load_model(spec: str, device) -> torch.nn.Module:
    """`orig` = 官方起点；`名字=路径` = 检查点的 ["model"]。"""
    device = torch.device(device)
    m = models.build("A")
    if spec.strip() == "orig":
        m.load_base(official.load_start_state())
    else:
        _, _, path = spec.partition("=")
        if not path:
            raise ValueError(f"模型要写成 名字=检查点路径（或写 orig）：{spec!r}")
        state = torch.load(path, map_location="cpu", weights_only=False)
        m.load_state_dict(state["model"])
    return m.to(device).eval()


def parse_model_spec(spec: str) -> str:
    """模型名（输出目录名与 JSON 里的名字）。"""
    name = spec.strip().split("=", 1)[0]
    if not name:
        raise ValueError(f"模型没有名字：{spec!r}")
    return name


@torch.no_grad()
def enhance(model, mix, device=None) -> np.ndarray:
    """整段前向：stft → 模型（cond = None，变体 A）→ istft，返回夹住的波形（长度与输入相同）。"""
    device = device if device is not None else next(model.parameters()).device
    model.eval()
    x = torch.as_tensor(np.asarray(mix, dtype=np.float32), device=device)[None, :]
    pred = model(losses.stft(x), None)
    y = losses.istft(pred, x.shape[-1])
    return clamp_audio(y[0].detach().cpu().numpy())


# ---------- 跑全部 ----------

METRIC_KEYS = ("suppression_db", "speech_delta_db", "speech_proj_delta_db", "residual_speech_frames_db",
               "speech_mix_delta_db", "pump_db", "gain_env_corr",
               "si_snr_db", "speech_lsd_db", "near_frames", "far_frames", "noise_in_db", "noise_out_db")
NOISE_ONLY_KEYS = ("in_std_db", "out_std_db", "std_ratio_db")


def _means(rows: list[dict], name: str) -> dict:
    """一个模型的均值：有人声的片段（`clips`）与纯噪片段（`noise_only_clips`）分开平均。

    某一项在几段上是 null（帧数不够）时，均值只用有的那几段，并把段数写进 `<项>_n`。
    """
    reg = [r for r in rows if r["model"] == name and not r.get("noise_only")]
    non = [r for r in rows if r["model"] == name and r.get("noise_only")]
    out = {"clips": len(reg), "noise_only_clips": len(non)}
    for keys, group in ((METRIC_KEYS, reg), (NOISE_ONLY_KEYS, non)):
        for k in keys:
            vals = [r[k] for r in group if r.get(k) is not None]
            out[k] = (sum(vals) / len(vals)) if vals else None
            out[f"{k}_n"] = len(vals)
    return out


def run(eval_dir, clips, model_specs, out_dir, device="cpu", noise_only_clips=()) -> dict:
    device = torch.device(device) if not isinstance(device, torch.device) else device
    eval_dir, out_dir = Path(eval_dir), Path(out_dir)
    names = [parse_model_spec(s) for s in model_specs]
    if len(set(names)) != len(names):
        raise ValueError(f"模型名重复：{names}")
    loaded = [(n, load_model(s, device)) for n, s in zip(names, model_specs)]
    rows = []
    for clip in clips:
        mix_path, owner_path = clip_paths(eval_dir, clip)
        mix, owner = read_wav(mix_path), read_wav(owner_path)
        if len(mix) != len(owner):
            raise ValueError(f"{clip}：mix {len(mix)} 样本、owner {len(owner)} 样本，长度不同")
        write_wav(out_dir / "input" / f"{clip}.wav", mix)  # 输入对照：给盲听包当 pair{i}-input
        for name, model in loaded:
            med = enhance(model, mix, device)
            write_wav(out_dir / name / f"{clip}.wav", med)
            rows.append({"model": name, "clip": clip, "noise_only": False, **frame_metrics(owner, mix, med)})
    for clip in noise_only_clips:
        noise = read_wav(noise_path(eval_dir, clip))
        write_wav(out_dir / "input" / f"{clip}-noiseonly.wav", noise)
        for name, model in loaded:
            med = enhance(model, noise, device)
            write_wav(out_dir / name / f"{clip}-noiseonly.wav", med)
            rows.append({"model": name, "clip": clip, "noise_only": True, **std_metrics(noise, med)})
    return {"eval_dir": str(eval_dir), "out_dir": str(out_dir), "clips": list(clips),
            "noise_only_clips": list(noise_only_clips), "models": names,
            "frames": {"samples": FRAME, "speech_rel_db": SPEECH_REL_DB, "noise_rel_db": NOISE_REL_DB,
                       "near_frames": NEAR_FRAMES, "far_frames": FAR_FRAMES},
            "rows": rows, "means": {n: _means(rows, n) for n in names}}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="压噪量与人身电平（exp026 假设 3）")
    ap.add_argument("--eval-dir", required=True, help="评测 build 目录（每段一个文件夹，含 mix.wav · owner.wav）")
    ap.add_argument("--clips", required=True, help="片段名，逗号分隔")
    ap.add_argument("--noise-only", default="", help="纯噪片段名，逗号分隔（只要 noise.wav；V1b）")
    ap.add_argument("--model", action="append", default=[], required=True,
                    help="orig 或 名字=检查点路径（可多次）")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--json", required=True, help="读数 JSON 路径")
    ap.add_argument("--device", default="cpu")
    a = ap.parse_args(argv)
    clips = [c.strip() for c in a.clips.split(",") if c.strip()]
    if not clips:
        raise SystemExit("--clips 是空的")
    noise_only = [c.strip() for c in a.noise_only.split(",") if c.strip()]
    out = run(a.eval_dir, clips, a.model, a.out_dir, a.device, noise_only_clips=noise_only)
    Path(a.json).write_text(json.dumps(out, ensure_ascii=False, indent=2))
    for name, m in out["means"].items():
        print(f"{name}: 压低 {m['suppression_db']}，人声对干净轨 {m['speech_delta_db']} dB"
              f"（投影 {m['speech_proj_delta_db']} dB，残留 {m['residual_speech_frames_db']} dB），"
              f"泵动 {m['pump_db']} dB（{m['clips']} 段）；纯噪起伏 {m['std_ratio_db']} dB"
              f"（{m['noise_only_clips']} 段）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
