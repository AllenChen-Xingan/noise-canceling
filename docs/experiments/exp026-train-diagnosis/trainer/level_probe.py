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
    return {"n_frames": int(n), "speech_frames": int(speech.sum()), "noise_frames": int(noise.sum()),
            "unused_frames": int(n - speech.sum() - noise.sum()), "owner_max_db": omax,
            "noise_in_db": noise_in, "noise_out_db": noise_out,
            "suppression_db": None if None in (noise_in, noise_out) else noise_in - noise_out,
            "speech_delta_db": None if None in (speech_out, speech_own) else speech_out - speech_own,
            "speech_mix_delta_db": None if None in (speech_out, speech_mix) else speech_out - speech_mix}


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

METRIC_KEYS = ("suppression_db", "speech_delta_db", "speech_mix_delta_db", "noise_in_db", "noise_out_db")


def _means(rows: list[dict], name: str) -> dict:
    out = {"clips": sum(1 for r in rows if r["model"] == name)}
    for k in METRIC_KEYS:
        vals = [r[k] for r in rows if r["model"] == name and r.get(k) is not None]
        out[k] = (sum(vals) / len(vals)) if vals else None
        out[f"{k}_n"] = len(vals)
    return out


def run(eval_dir, clips, model_specs, out_dir, device="cpu") -> dict:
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
            rows.append({"model": name, "clip": clip, **frame_metrics(owner, mix, med)})
    return {"eval_dir": str(eval_dir), "out_dir": str(out_dir), "clips": list(clips), "models": names,
            "frames": {"samples": FRAME, "speech_rel_db": SPEECH_REL_DB, "noise_rel_db": NOISE_REL_DB},
            "rows": rows, "means": {n: _means(rows, n) for n in names}}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="压噪量与人身电平（exp026 假设 3）")
    ap.add_argument("--eval-dir", required=True, help="评测 build 目录（每段一个文件夹，含 mix.wav · owner.wav）")
    ap.add_argument("--clips", required=True, help="片段名，逗号分隔")
    ap.add_argument("--model", action="append", default=[], required=True,
                    help="orig 或 名字=检查点路径（可多次）")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--json", required=True, help="读数 JSON 路径")
    ap.add_argument("--device", default="cpu")
    a = ap.parse_args(argv)
    clips = [c.strip() for c in a.clips.split(",") if c.strip()]
    if not clips:
        raise SystemExit("--clips 是空的")
    out = run(a.eval_dir, clips, a.model, a.out_dir, a.device)
    Path(a.json).write_text(json.dumps(out, ensure_ascii=False, indent=2))
    for name, m in out["means"].items():
        print(f"{name}: 压低 {m['suppression_db']}，人声对干净轨 {m['speech_delta_db']} dB"
              f"（{m['clips']} 段）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
