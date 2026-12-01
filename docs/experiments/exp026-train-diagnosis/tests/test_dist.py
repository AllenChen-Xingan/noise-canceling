"""exp026 · dist.py / sides.py / report.py 的测试（unittest；不读真音频，用临时合成样本）。

跑：cd docs/experiments/exp026-train-diagnosis && python3 -m unittest discover -s tests -t .
"""
import json
import math
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import dist  # noqa: E402
import mix  # noqa: E402  exp025 的混音正本（冻结，只读）
import report as R  # noqa: E402
import sides  # noqa: E402


class TestQuantiles(unittest.TestCase):
    def test_matches_numpy_percentile(self):
        x = list(np.arange(101.0))
        s = R.summarize(x)
        self.assertEqual(s["n"], 101)
        self.assertAlmostEqual(s["median"], 50.0, places=6)
        self.assertAlmostEqual(s["p10"], 10.0, places=6)
        self.assertAlmostEqual(s["p90"], 90.0, places=6)
        self.assertAlmostEqual(s["min"], 0.0, places=6)
        self.assertAlmostEqual(s["max"], 100.0, places=6)
        self.assertAlmostEqual(s["mean"], 50.0, places=6)

    def test_none_dropped_and_n_counts_kept(self):
        s = R.summarize([1.0, None, 3.0, float("nan")])
        self.assertEqual(s["n"], 2)  # None 与 NaN 都不算
        self.assertAlmostEqual(s["median"], 2.0)

    def test_empty(self):
        self.assertEqual(R.summarize([]), {"n": 0})
        self.assertEqual(R.summarize([None, None]), {"n": 0})

    def test_share_outside(self):
        s = R.share_outside([0, 1, 2, 3, 4], 1, 3)
        self.assertEqual(s["n"], 5)
        self.assertEqual(s["outside"], 2)  # 0 与 4
        self.assertAlmostEqual(s["share"], 0.4)
        self.assertEqual(R.share_outside([], 0, 1), {"n": 0, "outside": 0, "share": None})

    def test_share_table(self):
        t = R.share_table([2, 2, 3])
        self.assertEqual(t["2"], {"n": 2, "share": 0.667})  # 份额统一保留 3 位
        self.assertEqual(t["3"]["n"], 1)


class TestSnrDefinition(unittest.TestCase):
    """测 2：我的 SNR 定义必须等于 mix.render 里「按 SNR 设噪声增益」的那个定义。"""

    def knobs(self):
        K = json.loads(sides.RECIPE.read_text())["knobs"]
        K = json.loads(json.dumps(K))
        K["clip"]["on"] = False  # 削波会让 noisy 不再是线性相加；相加性另有用例
        return K

    def test_render_snr_matches_measurement(self):
        K = self.knobs()
        n = 16000  # 1 秒足够
        rng_f = np.random.default_rng(7)
        speech = 0.2 * np.sin(2 * np.pi * 180 * np.arange(n) / 16000)
        noise = rng_f.normal(0, 1, n)
        for i, want_snr in enumerate((-5.0, 0.0, 10.0)):
            rng = np.random.default_rng([11, i])
            K["snr"] = dict(K["snr"], on=True, dist="uniform", lo_db=want_snr, hi_db=want_snr)
            pl = mix.plan(rng, speech, [(noise, False, "synthetic")], None, K, n)  # ir=None → 不加混响
            noisy, clean, _meta = mix.render(pl, n)
            # ir=None 时 clean 就是（均衡后的）混响人声本身，与 owner.wav 同义
            got = sides.levels_from_stems({"mix": noisy.astype(float), "owner": clean.astype(float),
                                           "noise": noisy.astype(float) - clean.astype(float),
                                           "interf": np.zeros(n)})
            self.assertAlmostEqual(pl.snr_db, want_snr, places=6)
            self.assertTrue(got["additive"])
            self.assertLess(abs(got["snr_db"] - want_snr), 0.5, f"SNR {want_snr} 量成 {got['snr_db']:.2f}")
            self.assertLess(abs(got["speech_level_db"] - pl.level_dbfs), 0.5)

    def test_speech_level_is_the_gated_level(self):
        """render 把混响人声的电平设到 level_dbfs（表 1 的「人声电平」就是这一列）。"""
        K = self.knobs()
        n = 16000
        rng_f = np.random.default_rng(3)
        speech = 0.1 * rng_f.normal(0, 1, n)
        noise = rng_f.normal(0, 1, n)
        rng = np.random.default_rng([5, 5])
        pl = mix.plan(rng, speech, [(noise, False, "synthetic")], None, K, n)
        pl.level_dbfs = -28.0  # 固定，免得撞上下限后判不了
        noisy, clean, _ = mix.render(pl, n)
        got = sides.levels_from_stems({"mix": noisy.astype(float), "owner": clean.astype(float),
                                       "noise": noisy.astype(float) - clean.astype(float),
                                       "interf": np.zeros(n)})
        self.assertLess(abs(got["speech_level_db"] - (-28.0)), 0.5)


class TestAdditivity(unittest.TestCase):
    """测 4：相加性判据（临时 wav 夹具，不读真音频）。"""

    def write_clip(self, root, mix_lin, owner, noise, interf, floor, clip=False):
        d = Path(root) / "c1"
        d.mkdir(parents=True, exist_ok=True)
        mixv = np.clip(mix_lin, -0.2, 0.2) if clip else mix_lin
        audio = {}
        for name, x in (("mix", mixv), ("owner", owner), ("noise", noise), ("interf", interf), ("floor", floor)):
            p = d / f"{name}.wav"
            sf.write(str(p), x.astype(np.float32), 16000, subtype="FLOAT")
            audio[name] = str(p.relative_to(root))
        return {"id": "c1", "scene": "canteen", "device": "mba-builtin", "tier": "common", "lang": "en",
                "mic_mode": "unknown", "audio": audio, "sounds": [],
                "targets": [{"src": {"kind": "librispeech", "rir": {"dataset": "mit", "file": "x.wav", "kind": "rir"}}}],
                "measured": {"snr_db": None, "snr_all_db": None, "sir_db": None, "owner_level_dbfs": 0.0,
                             "t60_s": 0.3, "drr_db": 10.0},
                "nominal": {"snr_db": 0.0, "sir_db": None},
                "chain": {"vpio_db": 0.0, "clip_drive_db": None, "floor_clamped": False}}

    def test_additive_and_floor_not_double_counted(self):
        n = 16000
        rng = np.random.default_rng(0)
        owner = 0.1 * rng.normal(0, 1, n)
        noise = 0.02 * rng.normal(0, 1, n)
        interf = np.zeros(n)
        floor = 1e-3 * rng.normal(0, 1, n)
        with tempfile.TemporaryDirectory() as tmp:
            rec = self.write_clip(tmp, owner + noise + interf + floor, owner, noise + floor, interf, floor)
            m = sides.measure_clip(rec, Path(tmp))
        self.assertTrue(m["additive"])
        self.assertLess(m["resid_max"], 1e-6)
        # noise.wav 已含 floor：不重复计时残差为 0；再把 floor 减一次就会多出 −floor（量级 = floor 本身）
        self.assertAlmostEqual(m["resid_if_plus_floor_max"], float(np.max(np.abs(floor))), places=5)
        self.assertGreater(m["resid_if_plus_floor_max"], m["resid_max"] * 100)
        self.assertAlmostEqual(m["floor_level_db"], mix.power_db(floor), places=4)
        # SNR = 人声电平 − 非主人声功率，与手算一致
        want = sides.gated_level_db(owner) - mix.power_db(owner + noise + floor - owner)
        self.assertAlmostEqual(m["snr_db"], want, places=4)

    def test_clipped_clip_is_not_additive(self):
        n = 16000
        rng = np.random.default_rng(1)
        owner = 0.2 * rng.normal(0, 1, n)
        noise = 0.1 * rng.normal(0, 1, n)
        interf = np.zeros(n)
        floor = np.zeros(n)
        with tempfile.TemporaryDirectory() as tmp:
            rec = self.write_clip(tmp, owner + noise, owner, noise, interf, floor, clip=True)
            m = sides.measure_clip(rec, Path(tmp))
        self.assertFalse(m["additive"])
        self.assertGreater(m["resid_max"], 1e-2)

    def test_noise_plus_interf_is_used_when_not_additive(self):
        """不相加的段用 noise + interf，不用 mix − owner。"""
        a = {"mix": np.array([1.0, 1.0]), "owner": np.array([1.0, 1.0]),
             "noise": np.array([0.5, 0.5]), "interf": np.array([0.5, 0.5])}
        got = sides.levels_from_stems(a)
        self.assertFalse(got["additive"])
        self.assertAlmostEqual(got["nonowner_level_db"], mix.power_db(np.array([1.0, 1.0])), places=6)


class TestTrainSampler(unittest.TestCase):
    """测 3：训练侧抽样必须落在配方给的范围内，场景份额等于 target_scene.frac。"""

    @classmethod
    def setUpClass(cls):
        cls.ts = sides.TrainSide()
        cls.n = 2000
        cls.samples = cls.ts.samples(cls.n, seed=0)
        cls.K = cls.ts.recipe["knobs"]

    def test_member_counts_match_build_json(self):
        """人声与噪声来源逐条相等（RIR 差的是分片时被丢的，这里只查噪声与人声）。"""
        for name, rec in self.ts.count_check().items():
            if name == "openslr28-rir":
                self.assertGreaterEqual(rec["reproduced"], rec["build_json"])
                continue
            self.assertEqual(rec["reproduced"], rec["build_json"], name)

    def test_snr_within_recipe_range(self):
        lo, hi = self.K["snr"]["lo_db"], self.K["snr"]["hi_db"]
        wind_lo = self.K["snr"]["wind_lo_db"]
        snrs = [s["snr_db"] for s in self.samples]
        self.assertIsNotNone(min(snrs))
        self.assertLessEqual(max(snrs), hi + 1e-9)
        for s in self.samples:
            self.assertGreaterEqual(s["snr_db"], wind_lo if s["wind"] else lo, s["i"])
            if s["wind"]:
                self.assertLessEqual(s["snr_db"], hi + 1e-9)

    def test_level_within_recipe_range(self):
        lv = self.K["level"]
        for s in self.samples:
            self.assertGreaterEqual(s["level_dbfs"], lv["lo_dbfs"] - 1e-9)
            self.assertLessEqual(s["level_dbfs"], lv["hi_dbfs"] + 1e-9)

    def test_scene_share_matches_target_frac(self):
        targets = {self.ts.same.get(t, t) for t in self.K["target_scene"]["scene"]}
        share = sum(1 for s in self.samples if s["scene"] in targets) / self.n
        self.assertAlmostEqual(share, self.K["target_scene"]["frac"], delta=0.02)
        self.assertAlmostEqual(1 - share, self.K["replay"]["frac"], delta=0.02)

    def test_scene_draws_are_uniform_inside_each_part(self):
        """目标场景之间、回放场景之间都是等权；open-office 与 cowork 是同一组，只记在 cowork 上。"""
        targets = sorted({self.ts.same.get(t, t) for t in self.K["target_scene"]["scene"]})
        cnt = {}
        for s in self.samples:
            cnt[s["scene"]] = cnt.get(s["scene"], 0) + 1
        self.assertNotIn("open-office", cnt)  # 组名取字母序第一个
        for t in targets:
            self.assertAlmostEqual(cnt.get(t, 0) / self.n, self.K["target_scene"]["frac"] / len(targets), delta=0.025)

    def test_knob_shares_follow_recipe(self):
        K = self.K
        clip = sum(1 for s in self.samples if s["clip_u"] > 0) / self.n
        self.assertAlmostEqual(clip, K["clip"]["prob"], delta=0.03)
        eqs = sum(1 for s in self.samples if s["eq_speech"]) / self.n
        self.assertAlmostEqual(eqs, K["eq"]["prob"], delta=0.03)
        self.assertEqual(sum(1 for s in self.samples if s["clean_input"]), 0)  # high_snr 关
        self.assertEqual(sum(1 for s in self.samples if s["near_silent"]), 0)  # near_silent 关

    def test_n_noises_is_2_or_3(self):
        ks = {s["n_noises"] for s in self.samples}
        self.assertTrue(ks <= {2, 3}, ks)
        s2 = sum(1 for s in self.samples if s["n_noises"] == 2) / self.n
        # 抽样误差在 n=2000 时约 1.1 %；种子 0 的前 2000 段偏高（54 %，见 20000 段时为 50.05 %），故放到 ±5 %
        self.assertAlmostEqual(s2, self.K["n_noises"]["p"]["2"], delta=0.05)

    def test_noise_level_is_level_minus_snr(self):
        for s in self.samples[:200]:
            self.assertAlmostEqual(s["noise_level_db"], s["level_dbfs"] - s["snr_db"], places=6)

    def test_wind_share_matches_pool_estimate(self):
        """风噪样本占比 ≈ street-outdoor 份额 × [1 − (1 − w)^k]（k = 2 / 3 各半）。"""
        w = self.ts.pool_wind("street-outdoor")
        others = [s for s in self.ts.scenes if s not in {self.ts.same.get(t, t) for t in self.K["target_scene"]["scene"]}]
        share_scene = self.K["replay"]["frac"] / len(others)
        p_wind = 0.5 * (1 - (1 - w["share"]) ** 2) + 0.5 * (1 - (1 - w["share"]) ** 3)
        got = sum(1 for s in self.samples if s["wind"]) / self.n
        self.assertLess(abs(got - share_scene * p_wind), 0.02)

    def test_deterministic(self):
        a = self.ts.samples(20, seed=0)
        b = self.ts.samples(20, seed=0)
        self.assertEqual([x["snr_db"] for x in a], [x["snr_db"] for x in b])
        self.assertEqual([x["scene"] for x in a], [x["scene"] for x in b])
        c = self.ts.samples(20, seed=1)
        self.assertNotEqual([x["snr_db"] for x in a], [x["snr_db"] for x in c])


class TestSvg(unittest.TestCase):
    """测 5：手写 SVG 必须是合法 XML，退化输入也不能崩。"""

    def rows(self):
        return [{"label": "训练侧", "n": 20000, "median": 4.2, "p10": -3.3, "p90": 13.0, "min": -10.0, "max": 15.0},
                {"label": "评测·a<b>&c", "n": 480, "median": 5.2, "p10": -2.7, "p90": 18.4, "min": -5.0, "max": 27.0}]

    def test_strip_svg_is_valid_xml(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "fig.svg"
            R.strip_svg(p, "标题 <&> 测试", self.rows(), xlabel="dB")
            root = ET.parse(p).getroot()
            self.assertTrue(root.tag.endswith("svg"))
            self.assertEqual(root.get("viewBox").split()[2:], [root.get("width"), root.get("height")])
            self.assertIsNotNone(root.find("{http://www.w3.org/2000/svg}title"))
            text = p.read_text()
            self.assertIn("&lt;", text)  # 标签里的 < 被转义，XML 才合法
            self.assertNotIn("<a<b>", text)

    def test_strip_svg_degenerate(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "fig.svg"
            flat = [{"label": "flat", "n": 5, "median": 1.0, "p10": 1.0, "p90": 1.0, "min": 1.0, "max": 1.0}]
            self.assertIsNotNone(R.strip_svg(p, "全相等", flat))
            ET.parse(p)
            self.assertIsNone(R.strip_svg(Path(tmp) / "none.svg", "空", []))  # 没有行就不写文件
            self.assertFalse((Path(tmp) / "none.svg").exists())

    def test_bar_pair_svg_is_valid_xml(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "bar.svg"
            R.bar_pair_svg(p, "场景份额", [("canteen", 0.16, 0.067), ("phone-booth", None, 0.067), ("open-office", None, 0.067)])
            root = ET.parse(p).getroot()
            self.assertTrue(root.tag.endswith("svg"))
            self.assertIn("（无）", p.read_text())  # 训练侧没有的场景也要画出来看得见

    def test_report_writes_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "s.json"
            R.write_json(p, {"b": 1, "a": [1, 2], "中文": "值"})
            self.assertEqual(json.loads(p.read_text())["中文"], "值")


class TestMarkdown(unittest.TestCase):
    def test_pipe_in_cell_escaped(self):
        t = R.md_table(["场景", "池"], [["cafe", "demand-train:SCAFE|PRESTO"]])
        for line in t.splitlines():
            self.assertEqual(line.count("|") - line.count("\\|"), 3)

    def test_row1_and_fmt(self):
        r = R.row1("SNR", R.summarize([1.0, 2.0, 3.0]))
        self.assertEqual(r[0], "SNR")
        self.assertEqual(r[1], 3)
        self.assertEqual(R.ifmt(None), "—")
        self.assertEqual(R.pct(None), "—")


class TestDistHelpers(unittest.TestCase):
    def test_counts_and_med_span(self):
        c = dist.counts([2, 2, 3])
        self.assertEqual(c["2"]["n"], 2)
        self.assertAlmostEqual(c["2"]["share"], 0.6667)
        self.assertEqual(dist.med_span({"n": 0}), "—")
        self.assertEqual(dist.med_span({"n": 2, "median": -1.0, "p10": -2.0, "p90": 0.0}), "-1.0（-2.0 ~ 0.0）")

    def test_gaps_shape(self):
        train = {"snr_db": R.summarize(list(np.linspace(-5, 15, 1000))),
                 "level_dbfs": R.summarize(list(np.linspace(-60, -10, 1000))),
                 "noise_level_db": R.summarize(list(np.linspace(-75, -15, 1000)))}
        recs = [{"snr_noise_only_db": 20.0, "snr_db": 20.0, "speech_level_db": -30.0,
                 "noise_only_level_db": -50.0, "nonowner_level_db": -50.0}]
        g = dist.gaps(train, recs)
        self.assertEqual(len(g), 5)
        row = g[0]
        self.assertEqual(row["eval_n"], 1)
        self.assertEqual(row["outside_p10p90"]["outside"], 1)  # 20 dB 在训练 p90 之上
        self.assertAlmostEqual(row["delta_median"], 20.0 - row["train"]["median"], places=3)
        self.assertTrue(math.isfinite(row["delta_median"]))


if __name__ == "__main__":
    unittest.main()
