"""V2 对照（codex 第 1 轮 P1 #3）：只把 A（a-s1）的输出调到原版同一段的语音段电平，原版不动，再打 SCOREQ。

和 v2.py 的区别：v2.py 把两边都调到 −26 dBFS（两边都改了）；这里只改 A，原版保持原样。
两种做法下分差都缩小，才能说「分差里有一块跟着电平走」。
电平取 v2-rows.json 里 v2.py 算好的语音段电平（含残余噪声的输出 RMS，不是分离后的纯语音电平）。
用法（evalrun 根目录）：python v2_match.py <主目录> <v2-rows.json> <输出 json> [--shard k/N]
"""

import json
import sys
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf

sys.path.insert(0, str(Path(__file__).parent))
from v2 import score  # noqa: E402  同一个打分入口（evalrun 的 vdn-eval nrmos）


def main(main_root, rows_json, out_json, shard=(0, 1)):
    rows = json.load(open(rows_json))["rows"][shard[0]::shard[1]]
    tmp = Path(tempfile.mkdtemp(prefix="v2m-"))
    wavs, limited = [], 0
    for r in rows:
        src = Path(main_root) / f"_tmp/exp016/v2-a-s1/local1/mix/{r['clip']}.wav"
        x, sr = sf.read(src, dtype="float32")
        g = 10 ** ((r["level_db"]["orig"] - r["level_db"]["a"]) / 20)
        y = x * g
        peak = float(np.abs(y).max())
        if peak > 0.999:
            y *= 0.999 / peak
            limited += 1
        dst = tmp / f"{r['clip']}.wav"
        sf.write(dst, y, sr, subtype="FLOAT")
        wavs.append(dst)
    vals = score("scoreq", wavs)
    out = [{"clip": r["clip"], "scene": r["scene"], "a_matched_scoreq": v,
            "orig_raw_scoreq": r["raw"]["scoreq"]["orig"], "a_raw_scoreq": r["raw"]["scoreq"]["a"]}
           for r, v in zip(rows, vals)]
    json.dump({"peak_limited": limited, "rows": out}, open(out_json, "w"), ensure_ascii=False, indent=0)
    print(f"{len(out)} 段，压峰 {limited} 次 → {out_json}")


if __name__ == "__main__":
    sh = sys.argv[sys.argv.index("--shard") + 1].split("/") if "--shard" in sys.argv else ("0", "1")
    main(sys.argv[1], sys.argv[2], sys.argv[3], (int(sh[0]), int(sh[1])))
