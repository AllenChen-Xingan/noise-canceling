"""V3 配对置信区间（调研 036 第七节）：A 组对原版的差，和 A 组种子之间的差放在一起看。

只读各系统的 clips.jsonl，不花钱。分组与 SC-AGG 一致：按源片段（去掉设备后缀）成组 bootstrap，
95% 区间，10000 次。种子固定，结果可复现。
用法（evalrun 根目录）：python3 <本文件> _tmp/formal [a|b] > v3.md（a：A 组 vs 原版；b：B 组 vs a-s1）
"""

import json
import random
import sys
from collections import defaultdict
from itertools import combinations

ITEMS = ["V-NRMOS-SCOREQ", "V-NRMOS-DISTILL", "V-ESTOI", "V-BGSTAB"]
TARGETS = ["rail-air-cabin", "canteen", "meeting-room", "transit-hub"]
GROUPS = {
    "a": ("exp025-orig", "原版", "a", "orig"),
    "b": ("exp025-a-s1", "a-s1", "b", "a-s1"),
}
REPS, LEVEL, SEED = 10_000, 0.95, 20261201


def load(root, sys_name):
    vals, scene = {}, {}
    for line in open(f"{root}/{sys_name}/clips.jsonl"):
        r = json.loads(line)
        scene[r["clip"]] = r["scene"]
        for s in r["scores"]:
            if s["v"] in ITEMS and isinstance(s.get("value"), (int, float)):
                vals[(r["clip"], s["v"])] = float(s["value"])
    return vals, scene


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


def main(root, grp="a"):
    base, base_zh, g, base_tag = GROUPS[grp]
    systems = [base] + [f"exp025-{g}-s{k}" for k in range(3)]
    data = {s: load(root, s) for s in systems}
    scene = data[base][1]
    scopes = [("全部 480 段", list(scene))] + [
        (t, [c for c in scene if scene[c] == t]) for t in TARGETS
    ]
    vs_orig = [(base, f"exp025-{g}-s{k}") for k in range(3)]
    seed_pairs = list(combinations([f"exp025-{g}-s{k}" for k in range(3)], 2))
    print(f"# V3 配对置信区间（{g.upper()} 组 vs {base_zh}，与种子之间的差对照）\n")
    print(f"差值 = 后者 − 前者；95% 区间，按源片段成组 bootstrap {REPS} 次，种子 {SEED}。\n")
    for item in ITEMS:
        print(f"## {item}\n")
        print("| 范围 | " + " | ".join(f"{b[7:]} − {base_zh}" for _, b in vs_orig)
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
    print("## V-EAT-ASR 否决翻转（读 compare.json 的逐段否决，口径与 compare 相同；一边判不了的段不算）\n")
    print("| 对比 | 前者否决 | 后者否决 | 新增 | 消失 | 翻转合计 | 一边判不了 |")
    print("|---|---|---|---|---|---|---|")
    names = [(f"{g}-s{k}-vs-{base_tag}", f"{g}-s{k} vs {base_zh}") for k in range(3)] + [
        (f"noise-{g}-s{x}-s{y}", f"{g}-s{y} vs {g}-s{x}") for x, y in [(0, 1), (0, 2), (1, 2)]]
    for d, label in names:
        cmp = json.load(open(f"{root}/cmp/{d}/compare.json"))
        v = next(x for x in cmp["scopes"][0]["vetoes"] if x["v"] == "V-EAT-ASR")
        n, g = len(v["new_in_b"]), len(v["gone_in_b"])
        print(f"| {label} | {v['a']} | {v['b']} | {n} | {g} | {n + g} | {len(v['undecided'])} |")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "a")
