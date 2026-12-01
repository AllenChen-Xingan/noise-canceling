"""V2 电平对齐后重打分（调研 036 第七节）：原版与 A 组（a-s1）的输出按语音段电平对齐到同一目标，再打 SCOREQ / Distill-MOS。

做法：
- 语音段 = 干净人声参考（`owner.wav`）20 ms 帧能量高于本段最大帧 −40 dB 的帧；在这些帧上算输出的 RMS
- 两个系统的输出都乘一个增益，使语音段 RMS = −26 dBFS；超过 0 dBFS 的峰按比例整段再压（记次数）
- SCOREQ 打原始输出和对齐后输出；Distill-MOS 只打原始输出：它在模型内逐段做峰值归一，整段乘增益不改分（4 段试跑实测差 ≤ 1e-6）
- 不打带噪原声：系统之间比较时，原声分两边相同，会抵消；本机与云上是否一致，用「A − 原版」的差对照 clips.jsonl 核
- 本机打分约 4.5 秒一次（实测），只跑 4 个目标场景（128 段），按 --shard k/N 分进程
- 打分用 evalrun 里编译的 `vdn-eval nrmos <kind> <模型> <wav>…`（与成绩单同一实现、同一模型文件、sha256 由它自己核）

用法（evalrun 根目录）：
  python v2.py <主目录> <输出 json> [--shard k/N]
输出：每段 {clip, scene, level_db: {orig, a}, gain_db, raw: {scoreq, distill}, aligned: {scoreq}}。
"""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf

TARGET_DB = -26.0
TARGETS = {"rail-air-cabin", "canteen", "meeting-room", "transit-hub"}
FRAME = 320  # 20 ms @ 16 kHz
SYSTEMS = {"orig": "v2-orig", "a": "v2-a-s1"}
MODELS = {
    "scoreq": Path.home() / ".cache/scoreq/onnx-models/adapt_nr_telephone.onnx",
    "distill": Path.home() / "vdn-data/models/distillmos/distill_mos_v7-seg122880.onnx",
}
BUILD = "docs/experiments/exp013-scene-suite/builds/20261124165427-6323/clips.jsonl"
V = "target/release/vdn-eval"


def frame_db(x):
    n = len(x) // FRAME
    e = (x[: n * FRAME].reshape(n, FRAME) ** 2).mean(axis=1)
    return 10 * np.log10(e + 1e-20)


def speech_mask(owner):
    db = frame_db(owner)
    return db > db.max() - 40.0


def speech_rms_db(x, mask):
    n = min(len(mask), len(x) // FRAME)
    fr = x[: n * FRAME].reshape(n, FRAME)[mask[:n]]
    return 10 * np.log10((fr ** 2).mean() + 1e-20)


def score(kind, wavs):
    out = subprocess.run([V, "nrmos", kind, str(MODELS[kind]), *map(str, wavs)],
                         capture_output=True, text=True, check=True).stdout
    rows = [json.loads(l) for l in out.splitlines() if l.strip()]
    got = {r["wav"]: r["mos"] for r in rows if "mos" in r}
    assert len(got) == len(wavs), ("有段没打出分", [r for r in rows if "error" in r][:3])
    return [got[str(w)] for w in wavs]


def main(main_root, out_json, shard=(0, 1)):
    main_root = Path(main_root)
    clips = [c for c in (json.loads(l) for l in open(BUILD) if l.strip()) if c["scene"] in TARGETS]
    clips = clips[shard[0]::shard[1]]
    tmp = Path(tempfile.mkdtemp(prefix="v2-"))
    rows, plan = [], {k: [] for k in ("raw", "aligned")}
    clipped = 0
    for c in clips:
        owner, _ = sf.read(main_root / c["audio"]["owner"], dtype="float32")
        mask = speech_mask(owner)
        row = {"clip": c["id"], "scene": c["scene"], "level_db": {}, "gain_db": {}}
        for k, name in SYSTEMS.items():
            src = main_root / f"_tmp/exp016/{name}/local1/mix/{c['id']}.wav"
            x, sr = sf.read(src, dtype="float32")
            assert sr == 16000, src
            lv = speech_rms_db(x, mask)
            g = 10 ** ((TARGET_DB - lv) / 20)
            y = x * g
            peak = float(np.abs(y).max())
            if peak > 0.999:
                y *= 0.999 / peak
                clipped += 1
            dst = tmp / f"{k}-{c['id']}.wav"
            sf.write(dst, y, sr, subtype="FLOAT")
            row["level_db"][k] = round(float(lv), 3)
            row["gain_db"][k] = round(float(20 * np.log10(g)), 3)
            plan["raw"].append((row, k, src))
            plan["aligned"].append((row, k, dst))
        rows.append(row)
    for kind in MODELS:
        for part, items in plan.items():
            if kind == "distill" and part == "aligned":
                continue
            vals = score(kind, [w for _, _, w in items])
            for (row, k, _), v in zip(items, vals):
                row.setdefault(part, {}).setdefault(kind, {})[k] = v
    json.dump({"target_db": TARGET_DB, "peak_limited": clipped, "rows": rows},
              open(out_json, "w"), ensure_ascii=False, indent=1)
    print(f"{len(rows)} 段，压峰 {clipped} 次 → {out_json}")


if __name__ == "__main__":
    sh = sys.argv[sys.argv.index("--shard") + 1].split("/") if "--shard" in sys.argv else ("0", "1")
    main(sys.argv[1], sys.argv[2], (int(sh[0]), int(sh[1])))
