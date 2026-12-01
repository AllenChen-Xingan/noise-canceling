"""假设 1：每一步的真实更新有多大（裁剪把等效步长压到多少）。

这是什么：在本机 CPU 上用合成小样，按 `train.py` 的同一套构造（模型起点 / 损失 / 优化器 / 学习率调度 / 裁剪）
跑 N 步，逐步记三个读数：裁剪前梯度范数 · 这一步有没有被裁 · 相对更新 `‖θ_{t+1} − θ_t‖ / ‖θ_t‖`（只算可训练参数）。
三种配置跑**同一批数据**、同一个起点，所以差别只来自 lr 与裁剪阈值。

用法（在本目录）：
    python step_probe.py --steps 200 --out probe.json

- 训练逻辑一行不抄：模型 `train.build_model`、损失 `train.loss_cfg` + `losses.TrainLoss`（权重按 `train.calibrate` 标定）、
  优化器 `torch.optim.Adam`、调度 `train._lr_lambda`、裁剪判据 `trainlog.ClipStats`。本文件只加「量更新」这一件事。
- 默认 `--warmup-steps 0`：探针要量**稳态**步长，不走正式训练的 500 步爬升（要复现爬升就传 `--warmup-steps 500`）。
- 更新范数的分位数只看 warmup（`--warmup`，默认 50 步）之后；warmup 之后一步不剩时那些统计写 null（不退回全部步）。
  梯度范数看全部步。
- 只出读数，不判成败；结论由人按这些数字写。
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import torch

HERE = Path(__file__).resolve().parent
T = HERE.parents[1] / "exp025-gtcrn-train" / "trainer"  # exp025 训练代码（只读，不复制）
if str(T) not in sys.path:  # 直接跑本脚本时也要能找到 T/（测试里由 conftest.py 加）
    sys.path.insert(0, str(T))

import config as cfgmod
import data
import losses
import train
import trainlog
from stats import pctl

DEFAULT_CONFIG = T / "configs" / "default.yaml"

# 三种配置：假设 1 的三个对照（正式训练 = 第一条）
DEFAULT_CONFIGS = (
    {"name": "lr1e-4_clip3.0", "lr": 1e-4, "clip": 3.0},
    {"name": "lr1e-4_noclip", "lr": 1e-4, "clip": None},
    {"name": "lr1e-3_clip3.0", "lr": 1e-3, "clip": 3.0},
)


# ---------- 与 train.py 同一套构造（import，不抄） ----------

def make_model(cfg, device) -> torch.nn.Module:
    """起点与训练相同：`train.build_model`（含官方权重）+ 冻结批归一化（`train.set_train`）。"""
    model = train.build_model(cfg, device)
    train.set_train(model, cfg)
    return model


def take_batches(cfg, n: int) -> list[dict]:
    """训练用的前 n 批（与 `train.py` 同一个取数口、同一个种子）。"""
    it = data.make_source(cfg).train_batches()
    return [next(it) for _ in range(n)]


def crit_from_cal(cfg, cal: dict, device) -> losses.TrainLoss:
    """与 `train.py` 同一句构造：标定出的 w_lvl / w_on 权重。"""
    return losses.TrainLoss(train.loss_cfg(cfg, cal["lvl"]["weight"], cal["on"]["weight"])).to(device)


def crit_for(cfg, model, calib_batches, device) -> tuple[losses.TrainLoss, dict]:
    """先用 `train.calibrate` 在开发份小批上标定权重（与开训前的第 1 步同一段代码），再建损失。"""
    cal = train.calibrate(model, cfg, calib_batches, device)
    if cal is None:
        raise RuntimeError("标定被叫停（should_stop），没有权重可用")
    return crit_from_cal(cfg, cal, device), cal


# ---------- 量更新 ----------

@torch.no_grad()
def flat_params(model) -> torch.Tensor:
    """所有可训练参数拉成一维（`requires_grad` 为假的 ERB 滤波器组不进范数）。"""
    ps = [p.detach().reshape(-1) for p in model.parameters() if p.requires_grad]
    if not ps:
        return torch.zeros(0)
    return torch.cat(ps).clone()


def grad_norm(model) -> float:
    """裁剪前总范数，算法与 `torch.nn.utils.clip_grad_norm_` 的返回值逐项一致（stack 再取 2 范数）。"""
    gs = [p.grad.detach() for p in model.parameters() if p.grad is not None]
    if not gs:
        return 0.0
    return float(torch.linalg.vector_norm(torch.stack([torch.linalg.vector_norm(g, 2.0) for g in gs]), 2.0))


def step_once(model, crit, batch, opt, sched, clip, device=None) -> dict:
    """走一步：前向 · 反传 · 记裁剪前范数 · 按 clip 裁剪（None = 不裁）· 更新 · 量参数变化。"""
    if device is None:
        device = next(model.parameters()).device
    loss, logs = train.forward_loss(model, crit, batch, device)
    opt.zero_grad(set_to_none=True)
    loss.backward()
    gn = grad_norm(model)
    if not math.isfinite(gn):
        raise RuntimeError(f"梯度范数不是有限数：{gn}")
    clipped = False
    if clip is not None:
        torch.nn.utils.clip_grad_norm_(model.parameters(), clip)
        clipped = trainlog.ClipStats(clip).clipped(gn)  # 判据正本在 T/trainlog.py
    before = flat_params(model)
    lr = float(sched.get_last_lr()[0])
    opt.step()
    sched.step()
    denom = float(torch.linalg.vector_norm(before))
    update = float(torch.linalg.vector_norm(flat_params(model) - before)) / denom if denom > 0 else 0.0
    total = logs.get("total")
    return {"grad_norm": gn, "clipped": clipped, "update": update, "lr": lr,
            "loss": float(total) if total is not None else float(loss.detach())}


def _mean(xs) -> float | None:
    xs = list(xs)
    return sum(xs) / len(xs) if xs else None


def run_config(cfg, spec: dict, batches: list[dict], warmup: int, crit, device, progress=None) -> dict:
    """一种配置跑完全部批次，返回这一步的读数汇总。模型每次都从同一个起点重建。

    `progress(i, 读数)` 每步问一次（`main` 用它报进展；默认不报）。
    """
    model = make_model(cfg, device)
    opt = torch.optim.Adam([p for p in model.parameters() if p.requires_grad], lr=spec["lr"],
                           betas=tuple(cfg.optim.betas))
    sched = torch.optim.lr_scheduler.LambdaLR(opt, train._lr_lambda(cfg.optim.warmup_steps))
    theta0 = flat_params(model)
    rows = []
    for i, b in enumerate(batches):
        rows.append(step_once(model, crit, b, opt, sched, spec["clip"], device))
        if progress is not None:
            progress(i, rows[-1])
    theta_n = flat_params(model)
    warm_rows = rows[warmup:]  # 一定按 warmup 切：切完为空就写 null，不拿全部步充数
    gn = [r["grad_norm"] for r in rows]
    drift_denom = float(torch.linalg.vector_norm(theta0))
    row = {"name": spec["name"], "lr": spec["lr"], "clip": spec["clip"],
           "steps": len(rows), "warmup": warmup, "warm_rows": len(warm_rows),
           "clip_frac": _mean(r["clipped"] for r in rows),
           "clip_frac_warm": _mean(r["clipped"] for r in warm_rows) if warm_rows else None,
           "grad_norm": pctl(gn) | {"max": max(gn) if gn else None},
           "grad_norm_first": gn[0] if gn else None,
           "update": pctl(r["update"] for r in warm_rows),
           "update_all": pctl((r["update"] for r in rows), ps=(50,)),
           "update_first": rows[0]["update"] if rows else None,
           "drift": (float(torch.linalg.vector_norm(theta_n - theta0)) / drift_denom) if drift_denom > 0 else None,
           "lr_first": rows[0]["lr"] if rows else None, "lr_last": rows[-1]["lr"] if rows else None,
           "loss_first": rows[0]["loss"] if rows else None, "loss_last": rows[-1]["loss"] if rows else None}
    return row


def probe(cfg, *, steps: int, specs=DEFAULT_CONFIGS, warmup: int = 50, seed: int = 0,
          batch_list: list[dict] | None = None, calib=None, device="cpu", progress=None) -> dict:
    """跑全部配置。`batch_list` / `calib` 只给测试用（省一次取数与标定）。"""
    device = torch.device(device) if not isinstance(device, torch.device) else device
    cfg.run.seed = seed  # 同一个种子 = 同一个起点、同一批数据
    names = [s["name"] for s in specs]
    if len(set(names)) != len(names):
        raise ValueError(f"配置名重复：{names}")
    batches = (batch_list if batch_list is not None else take_batches(cfg, steps))[:steps]
    if len(batches) < steps:
        raise ValueError(f"只取到 {len(batches)} 批，不够 {steps} 步")
    base = make_model(cfg, device)  # 标定用的一份（起点与每种配置要跑的完全相同）
    trainable = sum(p.numel() for p in base.parameters() if p.requires_grad)
    if calib is None:
        n_cal = max(1, int(cfg.data.calib_batches))
        cal_batches = data.make_source(cfg).calib_batches(n_cal)
        crit, cal = crit_for(cfg, base, cal_batches, device)
    else:
        cal_batches, cal = calib
        crit = crit_from_cal(cfg, cal, device)
    del base
    out = {"steps": steps, "warmup": warmup, "seed": seed, "device": str(device),
           "model": {"variant": cfg.model.variant, "init": cfg.model.init, "bn": cfg.model.bn,
                     "trainable_params": trainable},
           "data": {"kind": cfg.data.kind, "seg_s": cfg.data.seg_s, "batch": cfg.data.batch,
                    "calib_batches": len(cal_batches)},
           "optim": {"lr_warmup_steps": cfg.optim.warmup_steps, "betas": list(cfg.optim.betas)},
           "loss_weights": cal, "configs": {}}
    for spec in specs:
        tick = None
        if progress is not None:
            step = max(1, len(batches) // 10)

            def tick(i, row, _name=spec["name"], _step=step):
                if i % _step == 0 or i + 1 == len(batches):
                    progress(_name, i + 1, row)
        out["configs"][spec["name"]] = run_config(cfg, spec, batches, warmup, crit, device, tick)
    return out


# ---------- 命令行 ----------

def parse_specs(items) -> list[dict]:
    """`名字:lr:clip`，clip 可写 none / null / 空 = 不裁剪。"""
    out = []
    for it in items:
        parts = it.split(":")
        if len(parts) != 3:
            raise ValueError(f"配置要写成 名字:lr:clip：{it!r}")
        name, lr, clip = parts
        c = None if clip.strip().lower() in ("none", "null", "") else float(clip)
        out.append({"name": name, "lr": float(lr), "clip": c})
    return out


def build_cfg(a) -> cfgmod.Config:
    over = {"data.kind": "synthetic", "data.num_workers": 0, "data.dev_n": 4, "data.dev_batches": 1,
            "data.calib_batches": a.calib_batches, "model.variant": a.variant,
            "optim.warmup_steps": a.warmup_steps, "device": a.device}
    if a.seg_s is not None:
        over["data.seg_s"] = a.seg_s
    if a.batch is not None:
        over["data.batch"] = a.batch
    return cfgmod.load(a.config, over)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="每步真实更新有多大（exp026 假设 1）")
    ap.add_argument("--steps", type=int, default=200)
    ap.add_argument("--out", required=True, help="输出 JSON 路径")
    ap.add_argument("--config", default=str(DEFAULT_CONFIG), help="基准配置（默认 exp025 的 default.yaml）")
    ap.add_argument("--variant", default="A", help="模型变体（默认 A：验收失败的那个）")
    ap.add_argument("--batch", type=int, default=None, help="批量（默认取配置文件的值）")
    ap.add_argument("--seg-s", type=float, default=None, help="片段秒数（默认取配置文件的值）")
    ap.add_argument("--calib-batches", type=int, default=8, help="标定损失权重用几批（CPU 上少跑几批）")
    ap.add_argument("--warmup", type=int, default=50, help="算更新分位数时跳过前几步")
    ap.add_argument("--warmup-steps", type=int, default=0, help="学习率爬升步数（0 = 直接按目标 lr）")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--device", default="cpu")
    ap.add_argument("--cfg", action="append", default=None, help="自定义配置 名字:lr:clip（可多次）")
    a = ap.parse_args(argv)
    specs = parse_specs(a.cfg) if a.cfg else list(DEFAULT_CONFIGS)
    out = probe(build_cfg(a), steps=a.steps, specs=specs, warmup=a.warmup, seed=a.seed, device=a.device,
                progress=lambda name, i, r: print(f"  {name} 第 {i} 步：gn={r['grad_norm']:.3g}，"
                                                  f"更新={r['update']:.3g}", flush=True))
    Path(a.out).write_text(json.dumps(out, ensure_ascii=False, indent=2))
    for name, r in out["configs"].items():
        print(f"{name}: 被裁 {r['clip_frac']}，gn p50={r['grad_norm']['p50']}，"
              f"更新 p50={r['update']['p50']}，总漂移={r['drift']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
