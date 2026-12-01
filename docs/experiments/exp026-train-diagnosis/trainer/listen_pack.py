"""盲听包：把 `level_probe.py` 的输出做成「这对里 X 和 Y 哪个好」的人耳题。

这是什么：每对写三个 wav——输入混音、X、Y。哪个模型是 X 由 `--seed` 抽取，**答案表（揭盲表）写到听测目录之外**
（`--key` 指定），听测目录里的文件名只带序号，不带模型名和片段名。这样人不看仓库也能盲听。
依据：CLAUDE.md 五.1「揭盲表丢失之坑」——人人手的产物绝不原地覆盖，答案表必须留在仓里。

用法（在本目录）：
    python listen_pack.py --src O --clips a,b,c,d --models orig,a_s1 --seed 1 \\
        --listen-dir L --key L.key.json

- `--src` 是 `level_probe.py` 的 `--out-dir`：需要 `<src>/input/<片段>.wav` 与 `<src>/<模型>/<片段>.wav`
- 听测目录里每对恰好三个文件：`pair{i}-input.wav` · `pair{i}-X.wav` · `pair{i}-Y.wav`
- 答案表里记：种子 · 每个文件改名 → 模型 · 片段名 · 每个文件的 sha256（事后核对人手上那份没变）
- 答案表路径落在听测目录里（含子目录）时直接拒绝：那是踩过的坑
- **绝不覆盖**（CLAUDE.md 五.1）：听测目录已存在（空目录也算）或答案表已存在就拒绝退出，不写一个字；
  所有源文件先查一遍，缺一个就什么都不写
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import shutil
import sys
from pathlib import Path

SIDES = ("input", "X", "Y")  # 每对三个文件；X / Y 是待比的模型，input 是对照


def sha256_file(path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def key_inside_listen_dir(key, listen_dir) -> bool:
    """答案表会不会被放进去（含子目录）。解析符号链接后再比。"""
    k, d = Path(key).resolve(), Path(listen_dir).resolve()
    return k == d or d in k.parents


def pair_name(pair: int, side: str) -> str:
    return f"pair{pair}-{side}.wav"


def run(src, clips, model_names, *, seed: int, listen_dir, key) -> dict:
    """写听测文件与答案表；返回答案表（与写到 `key` 的那份相同）。"""
    src, listen_dir, key = Path(src), Path(listen_dir), Path(key)
    models = list(model_names)
    if len(models) != 2:
        raise ValueError(f"要恰好两个模型（X / Y 各一个），现在是 {models}")
    if len(set(models)) != 2:
        raise ValueError(f"两个模型名不能相同：{models}")
    if not (src / "input").is_dir():
        raise FileNotFoundError(f"{src}/input 不存在（先跑 level_probe.py 写出输入对照）")
    if key_inside_listen_dir(key, listen_dir):
        raise ValueError(f"答案表不许放进听测目录里：{key} 在 {listen_dir} 内")
    clips = list(clips)
    if not clips:
        raise ValueError("片段列表是空的")
    # 绝不覆盖：人可能已经在这个目录里听、或旧 build 的答案表还在（CLAUDE.md 五.1 揭盲表丢失之坑）
    if listen_dir.exists():
        raise FileExistsError(f"听测目录已存在，拒绝覆盖：{listen_dir}（换一个新的目录）")
    if key.exists():
        raise FileExistsError(f"答案表已存在，拒绝覆盖：{key}（换一个新的路径）")
    # 先把每一对的源文件全查一遍：缺一个就一个字都不写，不留半个听测目录
    rng = random.Random(seed)
    plan = []
    for i, clip in enumerate(clips, start=1):
        x, y = (models[1], models[0]) if rng.random() < 0.5 else (models[0], models[1])
        sources = {"input": src / "input" / f"{clip}.wav", "X": src / x / f"{clip}.wav",
                   "Y": src / y / f"{clip}.wav"}
        for side in SIDES:
            if not sources[side].exists():
                raise FileNotFoundError(f"缺文件：{sources[side]}")
        plan.append((i, clip, x, y, sources))
    listen_dir.mkdir(parents=True, exist_ok=False)
    pairs = []
    for i, clip, x, y, sources in plan:
        files = {}
        for side in SIDES:
            dst = listen_dir / pair_name(i, side)
            shutil.copyfile(sources[side], dst)
            files[dst.name] = sha256_file(dst)
        pairs.append({"pair": i, "clip": clip, "x": x, "y": y, "files": files})
    key.parent.mkdir(parents=True, exist_ok=True)
    if key.exists():  # 查过之后再被别的进程写出来：仍然不覆盖
        raise FileExistsError(f"答案表已存在，拒绝覆盖：{key}（换一个新的路径）")
    out = {"seed": seed, "models": models, "clips": clips, "listen_dir": str(listen_dir),
           "question": "每对三个文件：input 是输入，X / Y 是两版降噪；哪一版更像同一个人、更干净？",
           "pairs": pairs}
    key.write_text(json.dumps(out, ensure_ascii=False, indent=2))
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="做盲听包（exp026 假设 3 的人耳部分）")
    ap.add_argument("--src", required=True, help="level_probe.py 的输出目录")
    ap.add_argument("--clips", required=True, help="片段名，逗号分隔（与 level_probe 的同一批）")
    ap.add_argument("--models", required=True, help="两个模型名，逗号分隔，如 orig,a_s1")
    ap.add_argument("--seed", type=int, required=True, help="决定每对里谁是 X（写进答案表）")
    ap.add_argument("--listen-dir", required=True, help="给电脑前的听测目录（只放 wav）")
    ap.add_argument("--key", required=True, help="答案表 JSON 路径（不许在听测目录里）")
    a = ap.parse_args(argv)
    clips = [c.strip() for c in a.clips.split(",") if c.strip()]
    models = [m.strip() for m in a.models.split(",") if m.strip()]
    out = run(a.src, clips, models, seed=a.seed, listen_dir=a.listen_dir, key=a.key)
    print(f"写好了 {len(out['pairs'])} 对，听测目录 {out['listen_dir']}，答案表 {a.key}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
