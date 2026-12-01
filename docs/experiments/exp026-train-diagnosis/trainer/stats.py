"""分位数读数：`formal_gn` 与 `step_probe` 共用这一处算法（同一批数字在两处不许算出两个值）。

约定 p10 / p50 / p90 用 numpy 的线性插值（`np.percentile` 默认），与其他诊断脚本一致；
样本为空时返回 `None`，由调用方决定写不写这一项（不要填 0，0 是一个真的读数）。
"""
from __future__ import annotations

import numpy as np


def pctl(xs, ps=(10, 50, 90)) -> dict:
    a = np.asarray([float(x) for x in xs], dtype=float)
    if a.size == 0:
        return {f"p{p}": None for p in ps}
    return {f"p{p}": float(np.percentile(a, p)) for p in ps}
