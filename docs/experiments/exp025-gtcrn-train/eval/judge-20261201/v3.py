"""V3 配对置信区间（调研 036 第七节）：A 组对原版的差，和 A 组种子之间的差放在一起看。

只读各系统的 clips.jsonl，不花钱。分组与 SC-AGG 一致：按源片段（去掉设备后缀）成组 bootstrap，
95% 区间，10000 次。种子固定，结果可复现。
用法（evalrun 根目录）：python3 <本文件> _tmp/formal > v3.md
"""

import json
import random
import sys
from collections import defaultdict
from itertools import combinations

ITEMS = ["V-NRMOS-SCOREQ", "V-NRMOS-DISTILL", "V-ESTOI", "V-BGSTAB"]
TARGETS = ["rail-air-cabin", "canteen", "meeting-room", "transit-hub"]
SYSTEMS = ["exp025-orig", "exp025-a-s0", "exp025-a-s1", "exp025-a-s2"]
REPS, LEVEL, SEED = 10_000, 0.95, 20261201


def load(root, sys_name):
    vals, veto, scene = {}, {}, {}
    for line in open(f"{root}/{sys_name}/clips.jsonl"):
        r = json.loads(line)
        scene[r["clip"]] = r["scene"]
        for s in r["scores"]:
            if s["v"] in ITEMS and isinstance(s.get("value"), (int, float)):
                vals[(r["clip"], s["v"])] = float(s["value"])
            if s["v"] == "V-EAT-ASR":
                veto[r["clip"]] = s.get("veto")
    return vals, veto, scene


def source_of(clip):
    return clip.rsplit("-", 1)[0]


def boot(diffs):
    """diffs: {clip: b−a}。返回 (均值, 下界, 上界, 组数)。"""
    by = defaultdict(list)
    for c, d in diffs.items():
        by[source_of(c)].append(d)
    groups = list(by.values())
    if len(groups) < 2:
        return None
    total = sum(sum(g) for g in groups) / sum(len(g) for g in groups)
    rng = random.Random(SEED)
    means = []
    for _ in range(REPS):
        pick = [groups[rng.randrange(len(groups))] for _ in groups]
        n = sum(len(g) for g in pick)
        means.append(sum(sum(g) for g in pick) / n)
    means.sort()
    lo = means[int((1 - LEVEL) / 2 * REPS)]
    hi = means[int((1 + LEVEL) / 2 * REPS) - 1]
    return total, lo, hi, len(groups)


def diffs(a, b, item, clips):
    out = {}
    for c in clips:
        if (c, item) in a and (c, item) in b:
            out[c] = b[(c, item)] - a[(c, item)]
    return out


def fmt(r):
    if r is None:
        return "—"
    m, lo, hi, g = r
    return f"{m:+.3f} [{lo:+.3f}, {hi:+.3f}]（{g} 组）"


def main(root):
    data = {s: load(root, s) for s in SYSTEMS}
    scene = data["exp025-orig"][2]
    scopes = [("全部 480 段", list(scene))] + [
        (t, [c for c in scene if scene[c] == t]) for t in TARGETS
    ]
    vs_orig = [("exp025-orig", f"exp025-a-s{k}") for k in range(3)]
    seed_pairs = list(combinations([f"exp025-a-s{k}" for k in range(3)], 2))
    print("# V3 配对置信区间（A 组 vs 原版，与种子之间的差对照）\n")
    print(f"差值 = 后者 − 前者；95% 区间，按源片段成组 bootstrap {REPS} 次，种子 {SEED}。\n")
    for item in ITEMS:
        print(f"## {item}\n")
        print("| 范围 | " + " | ".join(f"{b[7:]} − 原版" for _, b in vs_orig)
              + " | " + " | ".join(f"{y[7:]} − {x[7:]}" for x, y in seed_pairs) + " | 判读 |")
        print("|---" * (2 + len(vs_orig) + len(seed_pairs)) + "|")
        for name, clips in scopes:
            ro = [boot(diffs(data[a][0], data[b][0], item, clips)) for a, b in vs_orig]
            rs = [boot(diffs(data[x][0], data[y][0], item, clips)) for x, y in seed_pairs]
            noise = max((abs(r[0]) for r in rs if r), default=float("nan"))
            effect = [r[0] for r in ro if r]
            same_sign = len(effect) == 3 and (all(e > 0 for e in effect) or all(e < 0 for e in effect))
            beyond = all(abs(e) > noise for e in effect) if effect else False
            verdict = ("三个种子同向且都超过种子间最大差" if same_sign and beyond
                       else "落在种子间差以内或方向不一致")
            print(f"| {name} | " + " | ".join(fmt(r) for r in ro) + " | "
                  + " | ".join(fmt(r) for r in rs) + f" | {verdict}（种子间最大 |差| {noise:.3f}） |")
        print()
    print("## V-EAT-ASR 否决翻转（逐段，判不了的段不算）\n")
    print("| 对比 | 共同可判段 | 前者否决 | 后者否决 | 新增 | 消失 | 翻转合计 |")
    print("|---|---|---|---|---|---|---|")
    for a, b in vs_orig + seed_pairs:
        va, vb = data[a][1], data[b][1]
        both = [c for c in va if c in vb and va[c] is not None and vb[c] is not None]
        new = sum(1 for c in both if vb[c] and not va[c])
        gone = sum(1 for c in both if va[c] and not vb[c])
        print(f"| {b[7:]} vs {a[7:]} | {len(both)} | {sum(1 for c in both if va[c])} | "
              f"{sum(1 for c in both if vb[c])} | {new} | {gone} | {new + gone} |")


if __name__ == "__main__":
    main(sys.argv[1])
