"""judge-20261201 三个分析脚本（v3 / v2 / v2_match）的最小单元测试。

全部用临时目录里现造的合成数据：不跑真模型、不调 `vdn-eval`、不连网、不读真 clips.jsonl。
用法（项目根下，<python> 要有 numpy + soundfile）：
  <python> -m unittest discover -s docs/experiments/exp025-gtcrn-train/eval/judge-20261201 -p 'test_*.py' -v
"""

import contextlib
import io
import json
import sys
import tempfile
import unittest
import warnings
from pathlib import Path
from unittest import mock

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import v2  # noqa: E402
import v2_match  # noqa: E402
import v3  # noqa: E402

SR = 16000
F32 = "FLOAT"


# ---- 造数据的小工具（都只在临时目录里写文件） ----
def write_wav(path, x, sr=SR):
    """写 16 kHz f32 单声道 wav；父目录不存在就建。"""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    sf.write(path, np.asarray(x, dtype=np.float32), sr, subtype=F32)
    return path


def sine(seconds=2.0, amp=0.1, freq=440.0, sr=SR):
    """定幅正弦：20 ms 帧能量几乎恒定，`v2.speech_mask` 会把所有帧都算进语音段。"""
    t = np.arange(int(seconds * sr), dtype=np.float64) / sr
    return (amp * np.sin(2 * np.pi * freq * t)).astype(np.float32)


def read_float(path):
    """读回 wav 的波形与采样率（f32）。"""
    x, sr = sf.read(str(path), dtype="float32")
    return x, sr


@contextlib.contextmanager
def quiet():
    """被浏脚本里的 `open()` 不留句柄（既有行为，不改脚本）：只为让测试命令的输出干净。"""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", ResourceWarning)
        yield


def rhythm(sources, shift, sd, seed=20261201):
    """造配对差：`sources` 个源 × 2 个设备，值 = 真值 + 小噪声。"""
    rng = np.random.default_rng(seed)
    return {f"scene-c{i:02d}-{dev}": shift + float(rng.normal(0.0, sd))
            for i in range(sources) for dev in ("mba", "ext")}


class V3Boot(unittest.TestCase):
    """`boot()`：按源片段成组的 bootstrap 区间。"""

    SHIFT = 0.05

    def test_interval_contains_true_shift(self):
        r = v3.boot(rhythm(40, self.SHIFT, 0.005))
        self.assertIsNotNone(r)
        m, lo, hi, groups = r
        # 真值落在 95% 区间里，点估计贴着真值（40 组的抽样误差约 0.001）
        self.assertLessEqual(lo, self.SHIFT, f"下界 {lo} 高过真值")
        self.assertGreaterEqual(hi, self.SHIFT, f"上界 {hi} 低过真值")
        self.assertAlmostEqual(m, self.SHIFT, delta=0.01)
        self.assertEqual(groups, 40)

    def test_groups_are_sources_not_clips(self):
        # 80 段 `scene-cNN-mba` / `scene-cNN-ext` 只算 40 个组：`source_of` 去掉最后一段后缀
        diffs = rhythm(40, self.SHIFT, 0.005)
        self.assertEqual(len(diffs), 80)
        self.assertEqual(v3.source_of("scene-c00-mba"), "scene-c00")
        self.assertEqual(v3.source_of("scene-c00-ext"), "scene-c00")
        self.assertEqual(v3.boot(diffs)[3], 40)
        # 每个源内部两段同值：组数照旧，均值正好是真值，区间退化成一个点
        flat = rhythm(40, self.SHIFT, 0.0)
        m, lo, hi, groups = v3.boot(flat)
        self.assertEqual(groups, 40)
        self.assertAlmostEqual(m, self.SHIFT, places=12)
        self.assertAlmostEqual(lo, self.SHIFT, places=12)
        self.assertAlmostEqual(hi, self.SHIFT, places=12)

    def test_same_input_same_output(self):
        diffs = rhythm(40, self.SHIFT, 0.005)
        self.assertEqual(v3.boot(diffs), v3.boot(dict(diffs)))

    def test_fewer_than_two_groups_returns_none(self):
        # 只有 1 个源（两段同源）→ 没有可重抽的组；空输入同理
        self.assertIsNone(v3.boot({"scene-c00-mba": 0.1, "scene-c00-ext": 0.2}))
        self.assertIsNone(v3.boot({"scene-c00-mba": 0.1}))
        self.assertIsNone(v3.boot({}))


class V3Main(unittest.TestCase):
    """`main()` 冒烟：假 clips.jsonl + 假 compare.json，只看 markdown 骨架和该有的数。"""

    COMPARE_NAMES = [
        f"a-s{k}-vs-orig" for k in range(3)
    ] + [f"noise-a-s{x}-s{y}" for x, y in [(0, 1), (0, 2), (1, 2)]]

    def build_clips(self, root, name, offset, seed):
        """写一个系统的 clips.jsonl：4 个目标场景 × 2 个源 × 2 个设备，4 个指标都给值。"""
        rng = np.random.default_rng(seed)
        rows = []
        for target in v3.TARGETS:
            for i in range(2):
                for dev in ("mba", "ext"):
                    clip = f"{target}-c{i:02d}-{dev}"
                    rows.append({
                        "clip": clip,
                        "scene": target,
                        "scores": [{"v": item, "value": 3.0 + offset + float(rng.normal(0, 0.1))}
                                   for item in v3.ITEMS],
                    })
        path = root / name / "clips.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n")

    def build_compare(self, root, a, b):
        """compare.json 的最小形状：只要 v3 读的那一段 V-EAT-ASR 否决。"""
        body = {"scopes": [{"vetoes": [{"v": "V-EAT-ASR", "a": a, "b": b,
                                        "new_in_b": [], "gone_in_b": [], "undecided": []}]}]}
        for name in self.COMPARE_NAMES:
            path = root / "cmp" / name / "compare.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(body, ensure_ascii=False))

    def build_root(self, root):
        self.build_clips(root, "exp025-orig", 0.0, 1)
        for k in range(3):
            self.build_clips(root, f"exp025-a-s{k}", 0.2 + 0.01 * k, 10 + k)
        self.build_compare(root, a=3, b=2)

    def test_main_prints_markdown_skeleton(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            self.build_root(root)
            buf = io.StringIO()
            # 把重抽次数压小（区间宽度只影响文案，不影响骨架）
            with mock.patch.object(v3, "REPS", 400), quiet(), \
                    contextlib.redirect_stdout(buf):
                v3.main(str(root), "a")
        md = buf.getvalue()
        heads = [l for l in md.splitlines() if l.startswith("## ")]
        # 4 个指标各一节，末尾一节 EAT 否决翻转
        self.assertEqual(len(heads), len(v3.ITEMS) + 1, heads)
        for item in v3.ITEMS:
            self.assertIn(f"## {item}", md)
        self.assertIn("## V-EAT-ASR 否决翻转", md)
        # 每个指标下 5 个范围（全部 + 4 个目标场景）各有 3 组对比 + 3 对种子间，共 7 行带 " | " 的数据列
        self.assertIn("全部 480 段", md)
        for target in v3.TARGETS:
            self.assertIn(f"| {target} |", md)
        # EAT 表：表头 + 6 行对比（3 组 vs 原版、3 对种子间）
        self.assertIn("| 对比 | 前者否决 | 后者否决 | 新增 | 消失 | 翻转合计 | 一边判不了 |", md)
        for label in ("a-s0 vs 原版", "a-s1 vs 原版", "a-s2 vs 原版",
                      "a-s1 vs a-s0", "a-s2 vs a-s0", "a-s2 vs a-s1"):
            self.assertIn(f"| {label} | 3 | 2 | 0 | 0 | 0 | 0 |", md)


class V2Match(unittest.TestCase):
    """`v2_match.main()`：只把 A 调到原版同一段的语音段电平，落点要回到原版那个数。"""

    CLIP = "canteen-c00-mba"

    def rows_json(self, root, clip, lv_orig, lv_a):
        """v2.py 产出的 rows 最小形状（v2_match 只读这几项）。"""
        path = root / "v2-rows.json"
        path.write_text(json.dumps({"target_db": v2.TARGET_DB, "peak_limited": 0, "rows": [{
            "clip": clip, "scene": "canteen",
            "level_db": {"orig": lv_orig, "a": lv_a},
            "gain_db": {"orig": 0.0, "a": 0.0},
            "raw": {"scoreq": {"orig": 1.0, "a": 1.1},
                    "distill": {"orig": 2.0, "a": 2.1}},
            "aligned": {"scoreq": {"orig": 1.2, "a": 1.3}},
        }]}, ensure_ascii=False))
        return path

    def test_matched_wav_lands_on_orig_level(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            owner = write_wav(root / "_tmp/exp016/owner/canteen-c00.wav", sine(amp=0.05))
            mask = v2.speech_mask(read_float(owner)[0])
            a_wav = write_wav(root / f"_tmp/exp016/v2-a-s1/local1/mix/{self.CLIP}.wav",
                              sine(amp=0.02))
            orig_wav = write_wav(root / f"_tmp/exp016/v2-orig/local1/mix/{self.CLIP}.wav",
                                 sine(amp=0.04, freq=330))
            lv_a = float(v2.speech_rms_db(read_float(a_wav)[0], mask))
            lv_orig = float(v2.speech_rms_db(read_float(orig_wav)[0], mask))
            rows = self.rows_json(root, self.CLIP, lv_orig, lv_a)
            calls = []

            def fake_score(kind, wavs):
                """不真打分：只记下写了哪些 wav，回一串占位的分。"""
                calls.append((kind, [Path(w) for w in wavs]))
                return [1.5] * len(wavs)

            out = root / "v2-match.json"
            with mock.patch.object(v2_match, "score", fake_score), quiet(), \
                    contextlib.redirect_stdout(io.StringIO()):
                v2_match.main(str(root), str(rows), str(out))

            self.assertEqual(len(calls), 1)
            kind, wavs = calls[0]
            self.assertEqual(kind, "scoreq")
            self.assertEqual(len(wavs), 1)
            y, sr = read_float(wavs[0])
            self.assertEqual(sr, SR)
            # 对齐后语音段电平 = 原版那段（同一 owner 掩码 + 同一段长）
            self.assertAlmostEqual(float(v2.speech_rms_db(y, mask)), lv_orig, delta=0.1)

            data = json.loads(out.read_text())
            self.assertEqual(data["peak_limited"], 0)
            row = data["rows"][0]
            self.assertEqual(row["clip"], self.CLIP)
            self.assertEqual(row["scene"], "canteen")
            self.assertEqual(row["a_matched_scoreq"], 1.5)
            self.assertEqual(row["orig_raw_scoreq"], 1.0)
            self.assertEqual(row["a_raw_scoreq"], 1.1)


class V2Main(unittest.TestCase):
    """`v2.main()`：两边都对齐到 −26 dBFS 再打分，输出结构与写出的 wav 都核一遍。"""

    CLIPS = [("canteen-c00-mba", "canteen"), ("meeting-room-c01-ext", "meeting-room")]

    def build(self, root):
        """造 main 根目录：清单 + owner + 两个系统的原始输出。"""
        clips = []
        for cid, scene in self.CLIPS:
            owner_rel = f"_tmp/exp016/owner/{cid.rsplit('-', 1)[0]}.wav"
            write_wav(root / owner_rel, sine(amp=0.05, freq=220))
            write_wav(root / f"_tmp/exp016/v2-orig/local1/mix/{cid}.wav",
                      sine(amp=0.03, freq=330))
            write_wav(root / f"_tmp/exp016/v2-a-s1/local1/mix/{cid}.wav",
                      sine(amp=0.02, freq=440))
            clips.append({"id": cid, "scene": scene,
                          "audio": {"owner": owner_rel,
                                    "mix": f"_tmp/exp009/unused/{cid}.wav"}})
        build = root / "builds" / "clips.jsonl"
        build.parent.mkdir(parents=True, exist_ok=True)
        build.write_text("\n".join(json.dumps(c, ensure_ascii=False) for c in clips) + "\n")
        return build

    def test_main_output_and_aligned_levels(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            build = self.build(root)
            calls = []

            def fake_score(kind, wavs):
                """不真打分：记下每次的 wav 列表，按顺序回一串可辨认的定值。"""
                calls.append((kind, [Path(w) for w in wavs]))
                base = {"scoreq": 1.0, "distill": 2.0}[kind]
                return [base + 0.1 * i for i in range(len(wavs))]

            out = root / "v2-rows.json"
            buf = io.StringIO()
            with mock.patch.object(v2, "BUILD", str(build)), \
                    mock.patch.object(v2, "score", fake_score), quiet(), \
                    contextlib.redirect_stdout(buf):
                v2.main(str(root), str(out))

            self.assertIn("2 段，压峰 0 次", buf.getvalue())
            data = json.loads(out.read_text())
            self.assertEqual(data["target_db"], -26.0)
            self.assertEqual(data["peak_limited"], 0)
            rows = data["rows"]
            self.assertEqual(len(rows), len(self.CLIPS))
            self.assertEqual([r["clip"] for r in rows], [c for c, _ in self.CLIPS])
            for row in rows:
                self.assertEqual(set(row["level_db"]), {"orig", "a"})
                self.assertEqual(set(row["gain_db"]), {"orig", "a"})
                for k in ("orig", "a"):
                    # 电平 + 增益 = 目标电平（两边都对齐到 −26）
                    self.assertAlmostEqual(row["level_db"][k] + row["gain_db"][k],
                                           v2.TARGET_DB, delta=0.002)
                self.assertEqual(set(row["raw"]), {"scoreq", "distill"})
                for kind in ("scoreq", "distill"):
                    self.assertEqual(set(row["raw"][kind]), {"orig", "a"})
                self.assertEqual(set(row["aligned"]), {"scoreq"})
                self.assertEqual(set(row["aligned"]["scoreq"]), {"orig", "a"})
                self.assertNotIn("distill", row["aligned"])

            # 打分调用：scoreq 的 raw / aligned 各一次，distill 只有 raw 一次
            kinds = [(k, len(w)) for k, w in calls]
            self.assertEqual(sorted(kinds), sorted([("scoreq", 4), ("scoreq", 4), ("distill", 4)]))

            # 写出的对齐 wav：语音段电平落在 −26 dBFS 上（掩码取同一 owner）
            written = [w for k, wavs in calls if k == "scoreq" for w in wavs
                       if root not in w.parents]
            self.assertEqual(len(written), 4)  # 2 段 × 2 系统
            # 文件名 `<系统>-<片段>.wav`：两套各写一份，别混用同一个名字
            self.assertEqual(sorted(w.stem for w in written),
                             sorted(f"{k}-{cid}" for k in v2.SYSTEMS for cid, _ in self.CLIPS))
            for w in written:
                cid = w.stem.split("-", 1)[1]  # 片段 id 自己带连字符，只去掉系统那一段
                owner_rel = f"_tmp/exp016/owner/{cid.rsplit('-', 1)[0]}.wav"
                mask = v2.speech_mask(read_float(root / owner_rel)[0])
                y, sr = read_float(w)
                self.assertEqual(sr, SR)
                self.assertAlmostEqual(float(v2.speech_rms_db(y, mask)), v2.TARGET_DB,
                                       delta=0.1, msg=w.name)


if __name__ == "__main__":
    unittest.main()
