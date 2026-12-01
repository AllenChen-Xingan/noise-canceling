"""exp026 · 统计与作图小工具：分位数摘要 · markdown 表 · 手写 SVG。

- `summarize(values)`：n / median / p10 / p90 / min / max / mean，一次给全；None 丢掉、n 记实际条数
- `share_outside(values, lo, hi)`：落在 [lo, hi] 之外的条数与比例（缺口表用）
- `strip_svg(...)`：分位条（p10–p90 盒子 + 中位数刻线 + min–max 须），一行一个口径
- `bar_pair_svg(...)`：两项一组的分组条形图（训练侧份额 vs 评测侧份额）
SVG 全部手写，不依赖 matplotlib（本机没装，也不许装）。
"""
import html
import json
from pathlib import Path

import numpy as np

PROBS = (10.0, 50.0, 90.0)


def _r(x):
    return None if x is None else round(float(x), 3)


r3 = _r  # 给「只是把一个数圆一下」的调用点用（本模块外不碰下划线名）


def numbers(values):
    """丢掉 None / NaN，返回 float 数组。"""
    out = [float(v) for v in values if v is not None and np.isfinite(float(v))]
    return np.asarray(out, float)


def summarize(values, probs=PROBS):
    """n · 中位数 · p10 · p90 · min · max · mean。空输入只回 {"n": 0}。"""
    a = numbers(values)
    if a.size == 0:
        return {"n": 0}
    p10, p50, p90 = np.percentile(a, probs)
    return {"n": int(a.size), "median": _r(p50), "p10": _r(p10), "p90": _r(p90),
            "min": _r(a.min()), "max": _r(a.max()), "mean": _r(a.mean())}


def share_outside(values, lo, hi):
    """values 里 < lo 或 > hi 的条数与比例（分母 = 有效值条数）。"""
    a = numbers(values)
    if a.size == 0 or lo is None or hi is None:
        return {"n": 0, "outside": 0, "share": None}
    out = int(np.sum((a < lo) | (a > hi)))
    return {"n": int(a.size), "outside": out, "share": _r(out / a.size)}


def share_table(values):
    """计数 → {值: {n, share}}，按值排序。给段数、类别这类离散量。"""
    a = numbers(values)
    if a.size == 0:
        return {}
    vals, cnt = np.unique(a, return_counts=True)
    return {str(int(v)) if float(v).is_integer() else str(_r(v)): {"n": int(c), "share": _r(c / a.size)}
            for v, c in zip(vals, cnt)}


def ifmt(x, nd=2):
    """数字进 markdown：None → —。"""
    return "—" if x is None else f"{x:.{nd}f}"


def pct(x, nd=1):
    return "—" if x is None else f"{100 * x:.{nd}f} %"


def md_table(headers, rows):
    """标准 markdown 表。单元格里的 | 要转义，否则表格会断行（配方正则里就有 SCAFE|PRESTO）。"""
    def cell(x):
        return str(x).replace("|", "\\|")

    out = ["| " + " | ".join(cell(h) for h in headers) + " |",
           "|" + "|".join(["---"] * len(headers)) + "|"]
    for r in rows:
        out.append("| " + " | ".join(cell(c) for c in r) + " |")
    return "\n".join(out)


def row1(label, s, fmt=ifmt):
    """一行分位摘要：标签 · n · 中位数 · p10 · p90 · min · max。"""
    if not s or s.get("n", 0) == 0:
        return [label, 0, "—", "—", "—", "—", "—"]
    return [label, s["n"], fmt(s["median"]), fmt(s["p10"]), fmt(s["p90"]), fmt(s["min"]), fmt(s["max"])]


SUMMARY_HEAD = ["量", "n", "中位数", "p10", "p90", "min", "max"]


def write_json(path, obj):
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=1, sort_keys=False) + "\n")


# ---------------------------------------------------------------- SVG

CSS = ('<style>text{font-family:-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;font-size:11px;fill:#222}'
       '.ax{stroke:#999;stroke-width:1}.gr{stroke:#e6e6e6;stroke-width:1}'
       '.bx{fill:#9ec6e8;stroke:#2b6ca3;stroke-width:1}.md{stroke:#0b2e4a;stroke-width:2}'
       '.wh{stroke:#555;stroke-width:1}.lb{fill:#555}.ti{font-size:13px;font-weight:600}'
       '.b1{fill:#2b6ca3}.b2{fill:#e0913c}</style>')


def _open(w, h, title):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">',
            f"<title>{html.escape(title)}</title>", CSS,
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fff"/>']


def _ticks(lo, hi, want=6):
    """像样的刻度步长（1 · 2 · 2.5 · 5 × 10^k）。"""
    span = max(hi - lo, 1e-9)
    raw = span / max(want, 1)
    mag = 10 ** np.floor(np.log10(raw))
    for m in (1, 2, 2.5, 5, 10):
        if raw <= m * mag:
            step = m * mag
            break
    else:
        step = 10 * mag
    start = np.ceil(lo / step) * step
    out, v = [], float(start)
    while v <= hi + 1e-9:
        out.append(round(v, 6))
        v += step
    return out, step


def strip_svg(path, title, rows, xlabel="dB", lo=None, hi=None, width=760):
    """rows: [{label, n, median, p10, p90, min, max}]。p10–p90 画盒子，中位数画竖线，min–max 画须。"""
    rows = [r for r in rows if r.get("n")]
    if not rows:
        return None
    allv = [v for r in rows for v in (r["p10"], r["p90"], r["min"], r["max"])]
    lo = min(allv) if lo is None else lo
    hi = max(allv) if hi is None else hi
    if hi - lo < 1e-6:
        lo, hi = lo - 1, hi + 1
    pad = (hi - lo) * 0.04
    lo, hi = lo - pad, hi + pad
    left, right, top, rowh, bottom = 170, 96, 52, 40, 46
    plotw = width - left - right
    h = top + rowh * len(rows) + bottom

    def x(v):
        return left + (v - lo) / (hi - lo) * plotw

    ticks, _ = _ticks(lo, hi)
    out = _open(width, h, title)
    out.append(f'<text class="ti" x="{left}" y="24">{html.escape(title)}</text>')
    out.append(f'<text class="lb" x="{left}" y="40">n 见每行右侧 · 盒子 = p10–p90 · 竖线 = 中位数 · 须 = min–max</text>')
    for t in ticks:
        out.append(f'<line class="gr" x1="{x(t):.1f}" y1="{top - 6}" x2="{x(t):.1f}" y2="{top + rowh * len(rows)}"/>')
        out.append(f'<text class="lb" x="{x(t):.1f}" y="{top + rowh * len(rows) + 14}" text-anchor="middle">{t:g}</text>')
    base = top + rowh * len(rows)
    out.append(f'<line class="ax" x1="{left}" y1="{base}" x2="{left + plotw}" y2="{base}"/>')
    out.append(f'<text class="lb" x="{left + plotw}" y="{base + 32}" text-anchor="end">{html.escape(xlabel)}</text>')
    for i, r in enumerate(rows):
        y = top + rowh * i + rowh / 2
        out.append(f'<text x="{left - 10}" y="{y + 4:.1f}" text-anchor="end">{html.escape(r["label"])}</text>')
        out.append(f'<line class="wh" x1="{x(r["min"]):.1f}" y1="{y:.1f}" x2="{x(r["max"]):.1f}" y2="{y:.1f}"/>')
        for v in (r["min"], r["max"]):
            out.append(f'<line class="wh" x1="{x(v):.1f}" y1="{y - 5:.1f}" x2="{x(v):.1f}" y2="{y + 5:.1f}"/>')
        x0, x1 = x(r["p10"]), x(r["p90"])
        out.append(f'<rect class="bx" x="{x0:.1f}" y="{y - 9:.1f}" width="{max(x1 - x0, 1.2):.1f}" height="18" rx="2"/>')
        out.append(f'<line class="md" x1="{x(r["median"]):.1f}" y1="{y - 9:.1f}" x2="{x(r["median"]):.1f}" y2="{y + 9:.1f}"/>')
        out.append(f'<text class="lb" x="{left + plotw + 8}" y="{y + 4:.1f}">n={r["n"]} · 中位 {r["median"]:.1f}</text>')
    out.append("</svg>")
    Path(path).write_text("\n".join(out) + "\n")
    return path


def bar_pair_svg(path, title, rows, a_label="训练侧", b_label="评测侧", xlabel="份额（%）", width=760):
    """rows: [(label, a, b)]，a / b 是 0–1 的份额（None 表示该项不存在）。"""
    rows = [r for r in rows if r[1] is not None or r[2] is not None]
    if not rows:
        return None
    top, rowh, bottom, left, right = 64, 26, 40, 170, 20
    plotw = width - left - right
    hi = max(max(v for v in (r[1], r[2]) if v is not None) for r in rows)
    hi = max(hi, 1e-6) * 1.08
    h = top + rowh * len(rows) + bottom
    out = _open(width, h, title)
    out.append(f'<text class="ti" x="{left}" y="24">{html.escape(title)}</text>')

    def sw(v):
        return 0 if v is None else v / hi * plotw

    out.append(f'<rect class="b1" x="{left}" y="34" width="10" height="10"/>'
               f'<text class="lb" x="{left + 15}" y="43">{html.escape(a_label)}</text>'
               f'<rect class="b2" x="{left + 90}" y="34" width="10" height="10"/>'
               f'<text class="lb" x="{left + 105}" y="43">{html.escape(b_label)}</text>')
    ticks, _ = _ticks(0, hi, 5)
    for i, r in enumerate(rows):
        y = top + rowh * i
        out.append(f'<text x="{left - 10}" y="{y + 10}" text-anchor="end">{html.escape(r[0])}</text>')
        for j, v in enumerate((r[1], r[2])):
            if v is None:
                out.append(f'<text class="lb" x="{left + 2}" y="{y + 10 + j * 10}">（无）</text>')
                continue
            out.append(f'<rect class="b{j + 1}" x="{left}" y="{y + 2 + j * 10}" width="{sw(v):.1f}" height="8"/>')
            out.append(f'<text class="lb" x="{left + sw(v) + 4:.1f}" y="{y + 10 + j * 10}">{100 * v:.1f}</text>')
    base = top + rowh * len(rows)
    for t in ticks:
        xx = left + t / hi * plotw
        out.append(f'<line class="gr" x1="{xx:.1f}" y1="{top - 4}" x2="{xx:.1f}" y2="{base}"/>')
        out.append(f'<text class="lb" x="{xx:.1f}" y="{base + 14}" text-anchor="middle">{t:g}</text>')
    out.append(f'<line class="ax" x1="{left}" y1="{base}" x2="{left + plotw}" y2="{base}"/>')
    out.append(f'<text class="lb" x="{left + plotw}" y="{base + 30}" text-anchor="end">{html.escape(xlabel)}</text>')
    out.append("</svg>")
    Path(path).write_text("\n".join(out) + "\n")
    return path
