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


class _PassThrough:
    """把整段波形当频谱交回去：只为把 enhance 的流程走通（保留批维，与真模型的返回同形）。"""

    def __init__(self, wav):
        self.wav = wav

    def eval(self):
        return self

    def __call__(self, spec, cond=None):
        import losses
        return losses.stft(self.wav[None, :])
