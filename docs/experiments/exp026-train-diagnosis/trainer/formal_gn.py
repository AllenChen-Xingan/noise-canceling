"""假设 1 的另一半：读正式运行的 `metrics.jsonl`，看梯度范数有多大、被裁的步占多少、裁剪系数把 lr 缩放多少。

这是什么：exp025 的 6 个正式运行（`exp025-formal-{A,B}-s{0,1,2}`）每 `log_every` 步写一行训练读数，
里面有 `grad_norm`（裁剪前总范数）与 `lr`。本脚本只读这些文件、只算读数，不判成败。

用法：
    python formal_gn.py <runs_dir> --out gn.json

判法（与 `train.py` 的裁剪逐位一致，正本是 `trainlog.ClipStats`）：
- 训练行 = 有 `grad_norm` 的行（开发行有 `dev`、没有 `grad_norm`，不算）
- 裁剪阈值与 warmup 步数优先取该运行的 `run.json` 里的配置（那是正本）；读不到才用默认 3.0 / 500
- 「高于阈值」按**严格大于**算（阈值本身在 torch 里已被缩了一点，见 `trainlog.clip_coef`）
- 读数「lr × 裁剪系数」= `lr × min(1, clip / (grad_norm + 1e-6))`：这是梯度被裁剪缩小的倍数，再乘 lr。
  它**不是** Adam 实际走的步长（Adam 下步子怎么变见 `trainer.md` 第 1.2 节）；范数为 0 时系数取 1。
  warmup 之后的步才统计（`step > warmup_step`），只取带 `lr` 的行。
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path

from stats import pctl

CLIP_DEFAULT = 3.0  # configs/formal.yaml 的 optim.grad_clip（读不到 run.json 时用）
WARMUP_DEFAULT = 500  # configs/formal.yaml 的 optim.warmup_steps（同上）
METRICS = "metrics.jsonl"


def read_metrics(path: Path) -> list[dict]:
    """metrics.jsonl → 行列表。空行跳过；不是 JSON 对象的行立刻报错（读不懂就不猜）。"""
    out = []
    for i, line in enumerate(Path(path).read_text().splitlines(), start=1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as e:
            raise ValueError(f"{path} 第 {i} 行不是合法 JSON：{e}") from e
        if not isinstance(row, dict):
            raise TypeError(f"{path} 第 {i} 行不是 JSON 对象：{line.strip()[:40]!r}")
        out.append(row)
    return out


def run_clip_warmup(run_dir: Path) -> tuple[float, int]:
    """该运行的裁剪阈值与 warmup 步数：取 run.json 的配置，缺项 / 读不到就用默认值。"""
    clip, warmup = CLIP_DEFAULT, WARMUP_DEFAULT
    p = Path(run_dir) / "run.json"
    if not p.exists():
        return clip, warmup
    try:
        rec = json.loads(p.read_text())
    except (json.JSONDecodeError, OSError):
        return clip, warmup
    opt = ((rec or {}).get("config") or {}).get("optim") or {}
    if isinstance(opt.get("grad_clip"), (int, float)) and opt["grad_clip"] > 0:
        clip = float(opt["grad_clip"])
    if isinstance(opt.get("warmup_steps"), int) and opt["warmup_steps"] >= 0:
        warmup = int(opt["warmup_steps"])
    return clip, warmup


CLIP_EPS = 1e-6  # 与 torch `clip_grad_norm_` 的同名常数一致（见 `trainlog.clip_coef`）


def clip_coef(grad_norm: float, clip: float) -> float:
    """裁剪把梯度缩小的倍数：`min(1, clip / (grad_norm + 1e-6))`。范数为 0 时为 1。

    正本是 exp025 训练代码的 `trainlog.clip_coef`（torch 实际用的那个系数），这里只多一道封顶：
    范数低于阈值时 torch 的系数大于 1，而梯度没被改，缩小倍数就是 1。
    """
    return min(1.0, float(clip) / (float(grad_norm) + CLIP_EPS))


def _num(v) -> float | None:
    """读数转 float；不是有限数就当没有这一行（坏读数不进分布，也不许把 JSON 写成 NaN）。"""
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    return f if f == f and abs(f) != float("inf") else None


def run_stats(run_dir) -> dict:
    run_dir = Path(run_dir)
    rows = read_metrics(run_dir / METRICS)
    clip, warmup = run_clip_warmup(run_dir)
    tr = [r for r in rows if _num(r.get("grad_norm")) is not None]
    dev = [r for r in rows if r.get("dev") is not None]
    gn = [float(_num(r["grad_norm"])) for r in tr]
    post = [r for r in tr if _num(r.get("step")) is not None and _num(r.get("step")) > warmup]
    eff = [float(_num(r["lr"])) * clip_coef(float(_num(r["grad_norm"])), clip)
           for r in post if _num(r.get("lr")) is not None]
    out = {"name": run_dir.name, "metrics": str(run_dir / METRICS), "n_rows": len(rows),
           "n_train_rows": len(tr), "n_dev_rows": len(dev), "clip": clip, "warmup_step": warmup,
           "n_above_clip": sum(1 for g in gn if g > clip),
           "grad_norm": (pctl(gn) | {"max": max(gn)}) if gn else None,
           "frac_above_clip": (sum(1 for g in gn if g > clip) / len(gn)) if gn else None,
           "n_after_warmup": len(post), "n_after_warmup_with_lr": len(eff),
           "median_lr_times_clip_coef_after_warmup": statistics.median(eff) if eff else None}
    return out


def scan(runs_dir) -> dict:
    runs_dir = Path(runs_dir)
    if not runs_dir.is_dir():
        raise FileNotFoundError(f"没有这个目录：{runs_dir}")
    out = {}
    for p in sorted(runs_dir.iterdir()):
        if p.is_dir() and (p / METRICS).exists():
            out[p.name] = run_stats(p)
    return {"runs_dir": str(runs_dir), "runs": out}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="读正式运行的梯度范数与裁剪读数（exp026 假设 1）")
    ap.add_argument("runs_dir", help="装着 exp025-formal-*/metrics.jsonl 的目录")
    ap.add_argument("--out", required=True, help="输出 JSON 路径")
    a = ap.parse_args(argv)
    out = scan(a.runs_dir)
    Path(a.out).write_text(json.dumps(out, ensure_ascii=False, indent=2))
    for name, r in out["runs"].items():
        gn = r["grad_norm"]
        print(f"{name}: 训练行 {r['n_train_rows']}，被裁 {r['frac_above_clip']}，"
              f"p50={gn['p50'] if gn else None}，lr × 裁剪系数中位数={r['median_lr_times_clip_coef_after_warmup']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
