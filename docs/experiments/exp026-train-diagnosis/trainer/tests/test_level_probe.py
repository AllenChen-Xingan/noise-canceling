"""压噪量读数（假设 3）：20 ms 帧分类 · 噪内压低 · 人声不被压低。合成信号，不用真评测数据。"""
import numpy as np
import pytest

import level_probe as lp

N = 6400  # 0.4 s = 20 个 20 ms 帧，人声正好在后半段（半段 = 10 帧，都是 320 的整数倍，没有跨界的帧）


def _signals(noise_gain=0.1):
    """owner = 后半段的 440 Hz 正弦；mix = owner + 噪声；out = owner + 噪声 × noise_gain。"""
    half = N // 2
    t = np.arange(N) / 16_000.0
    owner = np.zeros(N, dtype=np.float64)
    owner[half:] = 0.5 * np.sin(2 * np.pi * 440.0 * t[half:])
    rng = np.random.default_rng(0)
    noise = 0.05 * rng.standard_normal(N)
    return owner, owner + noise, owner + noise * noise_gain


def test_frame_counts():
    owner, mix, out = _signals()
    r = lp.frame_metrics(owner, mix, out)
    assert r["n_frames"] == 20
    assert r["speech_frames"] == 10   # 后半段有人声（约 −3 dB）
    assert r["noise_frames"] == 10    # 前半段 owner 全零
    assert r["unused_frames"] == 0


def test_suppression_and_speech_delta():
    owner, mix, out = _signals()
    r = lp.frame_metrics(owner, mix, out)
    assert r["suppression_db"] == pytest.approx(20.0, abs=0.5)   # 噪内被压 10 倍
    assert r["speech_delta_db"] == pytest.approx(0.0, abs=0.5)   # 人声段输出≈owner
    assert r["speech_mix_delta_db"] == pytest.approx(0.0, abs=0.5)  # 人声盖过噪声


def test_no_suppression_means_zero():
    """输出 = mix（什么都没做）：压低量 0 dB。"""
    owner, mix, _ = _signals()
    r = lp.frame_metrics(owner, mix, mix)
    assert r["suppression_db"] == pytest.approx(0.0, abs=1e-6)
    assert r["speech_delta_db"] == pytest.approx(0.0, abs=0.5)  # 人声段 mix≈owner（噪声小得多）


# ---------- 人声失真：SI-SNR 与对数谱距离（只看人声帧） ----------

def _broadband_owner():
    """后半段是宽带噪声（当「人声」）的白噪：频谱铺满，谱距离才可比（单音只有一根谱线）。

    帧分类只看帧电平，不看音色，所以用宽带信号也能走到人声帧。
    """
    n = 6400
    owner = np.zeros(n)
    owner[n // 2:] = 0.5 * np.random.default_rng(5).standard_normal(n // 2)
    return owner


def test_si_snr_large_and_lsd_zero_for_identity():
    owner = _broadband_owner()
    r = lp.frame_metrics(owner, owner, owner)
    assert r["speech_frames"] == 10
    assert r["si_snr_db"] > 40
    assert r["speech_lsd_db"] == pytest.approx(0.0, abs=1e-6)


def test_si_snr_unchanged_but_lsd_shows_half_level():
    """×0.5：SI-SNR 不变（尺度无关），对数谱距离直接读出 6.02 dB（不归一化）。"""
    owner = _broadband_owner()
    half = lp.frame_metrics(owner, owner, owner * 0.5)
    assert half["si_snr_db"] > 40
    assert half["speech_lsd_db"] == pytest.approx(20 * np.log10(2.0), abs=0.1)
    # 尺度无关用「有残差」的输出验：完全相等的输出残差为 0，读数被 1e-20 的下限撑着，那种情况不能拿来比
    noisy = owner + 0.05 * np.random.default_rng(7).standard_normal(len(owner))
    base = lp.frame_metrics(owner, owner, noisy)["si_snr_db"]
    scaled = lp.frame_metrics(owner, owner, noisy * 0.5)["si_snr_db"]
    assert scaled == pytest.approx(base, abs=1e-6)


def test_lsd_positive_for_added_noise():
    owner = _broadband_owner()
    noise = 0.5 * 10 ** (-10 / 20) * np.random.default_rng(6).standard_normal(len(owner))
    r = lp.frame_metrics(owner, owner, owner + noise)   # 噪声比人声低 10 dB
    assert r["speech_lsd_db"] > 0.2


# ---------- 人声电平按投影读：残留噪声不许把「人声变小」这个读数抬高 ----------

def _proj_case(gain=0.5, noise_rel_db=-6.0, seed=11, n=64_000):
    """out = gain·owner + 与 owner 不相关的噪声（噪声功率 = 后半段人声 × 10^(rel/10)）。

    2 秒（后半段 1 秒）才造：投影系数的抽样误差 ≈ 0.05 dB，±0.3 dB 的允差才稳。
    """
    half = n // 2
    owner = np.zeros(n)
    owner[half:] = 0.5 * np.random.default_rng(5).standard_normal(n - half)
    ps = float(np.mean(owner[half:] ** 2))
    noise = np.zeros(n)
    noise[half:] = np.random.default_rng(seed).standard_normal(n - half)
    noise[half:] *= np.sqrt(ps * 10 ** (noise_rel_db / 10)) / float(np.std(noise[half:]))
    return owner, owner + noise, gain * owner + noise


def test_speech_proj_delta_reads_half_scale_while_total_power_is_higher():
    """×0.5 再加 -6 dB 的噪声：投影读 −6.02 dB；旧的总功率读数被残留噪声抬到约 −3 dB。"""
    owner, mix, out = _proj_case()
    r = lp.frame_metrics(owner, mix, out)
    assert r["speech_proj_delta_db"] == pytest.approx(-6.02, abs=0.3)
    assert r["speech_delta_db"] > r["speech_proj_delta_db"] + 2.0   # 旧读数明显偏高
    assert r["residual_speech_frames_db"] == pytest.approx(-6.0, abs=1.0)  # 残留相对人声


def test_speech_proj_identity_is_zero_and_residual_very_low():
    owner = _broadband_owner()
    r = lp.frame_metrics(owner, owner, owner)
    assert r["speech_proj_delta_db"] == pytest.approx(0.0, abs=1e-9)
    assert r["residual_speech_frames_db"] < -40.0


def test_speech_proj_null_without_speech_frames():
    owner = np.zeros(6400)
    r = lp.frame_metrics(owner, owner, owner)
    assert r["speech_frames"] == 0
    assert r["speech_proj_delta_db"] is None
    assert r["residual_speech_frames_db"] is None


def test_lsd_null_without_speech_frames():
    owner = np.zeros(6400)
    r = lp.frame_metrics(owner, owner, owner)
    assert r["speech_frames"] == 0
    assert r["speech_lsd_db"] is None
    assert r["si_snr_db"] is None  # 两边都是 0：没有可比的信号


def test_middle_frames_unused():
    """owner 有一半帧是中间电平（落在 max−50 与 max−30 dB 之间）：那些帧不计入任一类。"""
    owner = np.zeros(N)
    owner[N // 2:] = 0.5                             # 满电平人声帧 → 约 0 dB
    owner[: N // 2] = 0.5 * 10 ** (-40 / 20)         # −40 dB 的帧：两类都不算
    r = lp.frame_metrics(owner, owner, owner)
    assert r["n_frames"] == 20
    assert r["speech_frames"] == 10
    assert r["noise_frames"] == 0
    assert r["unused_frames"] == 10


def test_wav_round_trip(tmp_path):
    _, mix, _ = _signals()
    p = tmp_path / "a.wav"
    lp.write_wav(p, mix)
    back = lp.read_wav(p)
    assert back.shape == mix.shape
    assert back.dtype == np.float32
    assert np.max(np.abs(back - mix)) < 1e-3   # PCM_16 量化


def test_enhance_clamps_and_keeps_length():
    """模型输出可以超出 [-1, 1]：写盘前夹住，长度不变（用假的直通模型，不建 GTCRN）。"""
    import torch
    _, mix, _ = _signals()
    loud = torch.as_tensor((mix * 5.0).astype(np.float32))
    model = _PassThrough(loud)

    y = lp.enhance(model, mix, torch.device("cpu"))
    assert y.shape == mix.shape
    assert np.max(np.abs(y)) <= 1.0
    assert np.max(np.abs(lp.clamp_audio(y))) <= 1.0


# ---------- 背景泵动（研究 036 第 8 节 V1）：人声旁边放开、停顿里压低 ----------

SPEECH_FRAMES = np.arange(30, 40)  # 60 帧里第 30–39 帧有人声


def _pump_signals():
    """owner 只在第 30–39 帧有人声；gain 在人声 200 ms 内 = 1.0，其余 = 0.1；噪声平稳。"""
    n = 60 * lp.FRAME
    owner = np.zeros(n)
    owner[SPEECH_FRAMES[0] * lp.FRAME:(SPEECH_FRAMES[-1] + 1) * lp.FRAME] = 0.5
    noise = 0.02 * np.random.default_rng(1).standard_normal(n)
    mix = owner + noise
    dist = np.abs(np.arange(60)[:, None] - SPEECH_FRAMES[None, :]).min(axis=1)
    gain = np.where(dist <= 10, 1.0, 0.1)
    return owner, mix, mix * np.repeat(gain, lp.FRAME)


def test_pump_db_positive_when_gain_tracks_speech_distance():
    owner, mix, out = _pump_signals()
    r = lp.frame_metrics(owner, mix, out)
    assert r["near_frames"] >= 5 and r["far_frames"] >= 5
    assert r["pump_db"] == pytest.approx(20.0, abs=1.0)
    assert r["gain_env_corr"] > 0


def test_pump_db_zero_for_uniform_gain():
    owner, mix, _ = _pump_signals()
    r = lp.frame_metrics(owner, mix, mix * 0.1)
    assert r["pump_db"] == pytest.approx(0.0, abs=0.5)
    assert r["gain_env_corr"] is None  # 增益恒定：没有可相关的起伏


def test_pump_null_when_too_few_near_or_far_frames():
    """全部噪声帧都紧贴人声（没有远处弧）：不写一个大数字，写 null。"""
    n = 16 * lp.FRAME
    owner = np.zeros(n)
    owner[: lp.FRAME] = 0.5  # 只有第 0 帧是人声，其余都紧贴（距离 ≤ 15）
    mix = owner + 0.02 * np.random.default_rng(3).standard_normal(n)
    r = lp.frame_metrics(owner, mix, mix * 0.5)
    assert r["far_frames"] < 5
    assert r["pump_db"] is None


# ---------- 纯噪输入（V1b）：输出起伏比输入大多少 ----------

def _noise_frames(n_frames):
    return 0.02 * np.random.default_rng(2).standard_normal(n_frames * lp.FRAME)


def test_std_ratio_zero_for_constant_gain():
    x = _noise_frames(100)
    r = lp.std_metrics(x, x * 0.5)
    assert r["in_std_db"] == pytest.approx(r["out_std_db"], abs=1e-9)
    assert r["std_ratio_db"] == pytest.approx(0.0, abs=1e-6)


def test_std_ratio_positive_for_alternating_gain():
    x = _noise_frames(100)
    gain = np.where((np.arange(100) // 25) % 2 == 0, 1.0, 0.1)  # 每 0.5 s 跳一次
    r = lp.std_metrics(x, x * np.repeat(gain, lp.FRAME))
    assert r["std_ratio_db"] > 3.0


def test_std_ignores_quiet_input_frames():
    x = _noise_frames(100)
    x[: 25 * lp.FRAME] = 0.0  # 前 0.5 s 是静音：低于 最大 − 60 dB，不进标准差
    r = lp.std_metrics(x, x)
    assert r["frames_used"] == 75
    assert r["std_ratio_db"] == pytest.approx(0.0, abs=1e-6)


# ---------- run() 的纯噪接线 ----------

class _Atten:
    """固定衰减 0.1 的假模型（频谱域）：只为把 run() 的纯噪流程走通，不建 GTCRN。"""

    def eval(self):
        return self

    def __call__(self, spec, cond=None):
        return spec * 0.1


def test_run_noise_only_writes_wav_rows_and_means(tmp_path, monkeypatch):
    monkeypatch.setattr(lp, "load_model", lambda spec, device: _Atten())
    owner, mix, _ = _pump_signals()
    audio = {"mix": mix, "owner": owner, "noise": _noise_frames(100)}
    eval_dir = tmp_path / "eval"
    for clip, files in (("mixc", ("mix", "owner")), ("n1", ("noise",))):
        (eval_dir / clip).mkdir(parents=True)
        for f in files:
            lp.write_wav(eval_dir / clip / f"{f}.wav", audio[f])
    out = lp.run(eval_dir, ["mixc"], ["m=x"], tmp_path / "o", device="cpu", noise_only_clips=["n1"])
    assert (tmp_path / "o" / "m" / "n1-noiseonly.wav").exists()
    by_clip = {r["clip"]: r for r in out["rows"]}
    assert by_clip["n1"]["noise_only"] is True
    assert by_clip["n1"]["std_ratio_db"] == pytest.approx(0.0, abs=1e-3)  # 恒定衰减
    assert by_clip["mixc"]["noise_only"] is False
    assert set(by_clip["mixc"]) >= {"pump_db", "gain_env_corr", "near_frames", "far_frames"}
    m = out["means"]["m"]
    assert m["clips"] == 1 and m["noise_only_clips"] == 1
    assert m["std_ratio_db"] == pytest.approx(0.0, abs=1e-3)
    assert m["pump_db"] is not None
    # 投影读数也要进每模型均值（codex P1 #3）
    for k in ("speech_proj_delta_db", "residual_speech_frames_db"):
        assert k in m and f"{k}_n" in m


class _PassThrough:
    """把整段波形当频谱交回去：只为把 enhance 的流程走通（保留批维，与真模型的返回同形）。"""

    def __init__(self, wav):        self.wav = wav

    def eval(self):
        return self

    def __call__(self, spec, cond=None):
        import losses
        return losses.stft(self.wav[None, :])