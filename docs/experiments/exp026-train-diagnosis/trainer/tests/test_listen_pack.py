"""盲听包：每对恰好 3 个文件 · 文件名不带模型名或片段名 · 答案表不许放进听测目录。"""
import hashlib
import json
import zlib

import numpy as np
import pytest
import soundfile as sf

import listen_pack as lpk

CLIPS = ["c1", "c2"]
MODELS = ["orig", "a_s1"]


def _sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _sha_of_bytes(b):
    return hashlib.sha256(b).hexdigest()


def _src(tmp_path):
    """level_probe 的输出目录布局：input/<片段>.wav 与 <模型>/<片段>.wav，每个文件内容不同。"""
    src = tmp_path / "probe"
    for clip in CLIPS:
        for sub in [*MODELS, "input"]:
            d = src / sub
            d.mkdir(parents=True, exist_ok=True)
            x = (0.01 if sub == "input" else 0.1) * np.random.default_rng(
                zlib.crc32(f"{sub}/{clip}".encode()) % 1000).standard_normal(1600)
            sf.write(d / f"{clip}.wav", x.astype(np.float32), 16_000, subtype="PCM_16")
    return src


def test_three_files_per_pair_and_no_names(tmp_path):
    src = _src(tmp_path)
    listen, key = tmp_path / "listen", tmp_path / "key.json"
    out = lpk.run(src, CLIPS, MODELS, seed=1, listen_dir=listen, key=key)
    names = sorted(p.name for p in listen.iterdir())
    assert names == sorted(f"pair{i}-{s}.wav" for i in (1, 2) for s in ("input", "X", "Y"))
    for n in names:
        assert "orig" not in n and "a_s1" not in n
        assert "c1" not in n and "c2" not in n
    assert out["pairs"][0]["x"] in MODELS


def test_key_maps_x_and_y_by_sha(tmp_path):
    src = _src(tmp_path)
    listen, keyp = tmp_path / "listen", tmp_path / "key.json"
    lpk.run(src, CLIPS, MODELS, seed=7, listen_dir=listen, key=keyp)
    key = json.loads(keyp.read_text())
    assert key["seed"] == 7
    assert key["clips"] == CLIPS
    for row in key["pairs"]:
        i, clip = row["pair"], row["clip"]
        for side, m in (("x", row["x"]), ("y", row["y"])):
            assert _sha(listen / f"pair{i}-{side.upper()}.wav") == _sha(src / m / f"{clip}.wav")
        assert _sha(listen / f"pair{i}-input.wav") == _sha(src / "input" / f"{clip}.wav")
        assert row["files"][f"pair{i}-X.wav"] == _sha(listen / f"pair{i}-X.wav")
    assert {r["x"] for r in key["pairs"]} | {r["y"] for r in key["pairs"]} <= set(MODELS)


def test_order_is_reproducible_and_differs_by_seed(tmp_path):
    src = _src(tmp_path)
    # 每次跑一个**新**目录：同一个目录再跑会被拒绝（绝不覆盖）
    a = lpk.run(src, CLIPS, MODELS, seed=1, listen_dir=tmp_path / "la", key=tmp_path / "ka.json")
    b = lpk.run(src, CLIPS, MODELS, seed=1, listen_dir=tmp_path / "lb", key=tmp_path / "kb.json")
    assert [r["x"] for r in a["pairs"]] == [r["x"] for r in b["pairs"]]
    xs = {tuple(r["x"] for r in lpk.run(src, CLIPS, MODELS, seed=s, listen_dir=tmp_path / f"l{s}",
                                       key=tmp_path / f"k{s}.json")["pairs"]) for s in range(8)}
    assert len(xs) > 1                    # 不总是同一个顺序（种子确实决定了抽取）


def test_refuses_key_inside_listen_dir(tmp_path):
    src = _src(tmp_path)
    listen = tmp_path / "listen"
    with pytest.raises(ValueError, match="听测目录"):
        lpk.run(src, CLIPS, MODELS, seed=1, listen_dir=listen, key=listen / "key.json")
    with pytest.raises(ValueError, match="听测目录"):
        lpk.run(src, CLIPS, MODELS, seed=1, listen_dir=listen, key=listen / "sub" / "key.json")


def test_requires_exactly_two_models(tmp_path):
    src = _src(tmp_path)
    with pytest.raises(ValueError, match="两个"):
        lpk.run(src, CLIPS, ["orig"], seed=1, listen_dir=tmp_path / "l", key=tmp_path / "k.json")


# ---------- 绝不覆盖：听测目录或答案表已存在就拒绝，且一个字都不写（CLAUDE.md 五.1） ----------

def _tree(d):
    return {p.name: _sha(p) for p in sorted(d.rglob("*")) if p.is_file()}


def test_refuses_existing_listen_dir_and_keeps_files(tmp_path):
    """同一个听测目录跑第二次：拒绝，第一次的 wav 逐个 sha256 不变。"""
    src = _src(tmp_path)
    listen, key = tmp_path / "listen", tmp_path / "key.json"
    lpk.run(src, CLIPS, MODELS, seed=1, listen_dir=listen, key=key)
    before = _tree(listen)
    with pytest.raises(FileExistsError, match="听测目录"):
        lpk.run(src, CLIPS, MODELS, seed=2, listen_dir=listen, key=tmp_path / "key2.json")
    assert _tree(listen) == before
    assert not (tmp_path / "key2.json").exists()


def test_refuses_even_empty_listen_dir(tmp_path):
    """已有的空目录也算占用：不许往里写（人可能已经打开着这个目录）。"""
    src = _src(tmp_path)
    listen = tmp_path / "listen"
    listen.mkdir()
    with pytest.raises(FileExistsError, match="听测目录"):
        lpk.run(src, CLIPS, MODELS, seed=1, listen_dir=listen, key=tmp_path / "key.json")
    assert list(listen.iterdir()) == []
    assert not (tmp_path / "key.json").exists()


def test_refuses_existing_key_file(tmp_path):
    """答案表已存在（旧 build 的答案）：拒绝，不覆盖，也不留半个听测目录。"""
    src = _src(tmp_path)
    key = tmp_path / "key.json"
    key.write_text("{\"old\": 1}")
    with pytest.raises(FileExistsError, match="答案表"):
        lpk.run(src, CLIPS, MODELS, seed=1, listen_dir=tmp_path / "listen", key=key)
    assert key.read_text() == "{\"old\": 1}"
    assert not (tmp_path / "listen").exists()


def test_key_created_between_check_and_write_is_not_overwritten(tmp_path, monkeypatch):
    """查过之后、写之前别的进程写出答案表：必须失败，旧答案表一字不改，本次听测目录也不留。

    用唯一的写入（`open(path, "x")`）挡；不能在检查后再 `write_text`（那会覆盖）。
    """
    src = _src(tmp_path)
    key = tmp_path / "key.json"
    old = '{"old": 1}'
    real_sha = lpk.sha256_file

    def sha_and_sneak(p):
        h = real_sha(p)
        if not key.exists():                 # 模拟另一个进程抢先写出答案表
            key.write_text(old)
        return h

    monkeypatch.setattr(lpk, "sha256_file", sha_and_sneak)
    listen = tmp_path / "listen"
    with pytest.raises(FileExistsError, match="答案表"):
        lpk.run(src, CLIPS, MODELS, seed=1, listen_dir=listen, key=key)
    assert _sha(key) == _sha_of_bytes(old.encode())
    assert key.read_text() == old
    assert not listen.exists()


def test_refuses_missing_source_before_writing_anything(tmp_path):
    """缺一个源 wav：先查完全部源文件，再决定写不写——听测目录和答案表都不留。"""
    src = _src(tmp_path)
    (src / "a_s1" / "c2.wav").unlink()
    with pytest.raises(FileNotFoundError, match="缺文件"):
        lpk.run(src, CLIPS, MODELS, seed=1, listen_dir=tmp_path / "listen", key=tmp_path / "key.json")
    assert not (tmp_path / "listen").exists()
    assert not (tmp_path / "key.json").exists()
