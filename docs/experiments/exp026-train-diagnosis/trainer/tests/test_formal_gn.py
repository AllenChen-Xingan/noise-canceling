"""读正式运行的 metrics.jsonl（假设 1）：梯度范数分布 · 裁剪占比 · 裁剪后的等效学习率。"""
import json

import pytest

import formal_gn as fg


def _write(root, name, rows):
    d = root / name
    d.mkdir(parents=True)
    (d / "metrics.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    return d


ROWS = [
    {"step": 20, "lr": 1e-4, "grad_norm": 1.0},
    {"step": 40, "lr": 1e-4, "grad_norm": 2.0},
    {"step": 60, "lr": 1e-4, "grad_norm": 3.0},
    {"step": 80, "lr": 1e-4, "dev": {"hybrid": 1.0}},        # 开发行：没有 grad_norm，不算
    {"step": 500, "lr": 1e-4, "dev": {"hybrid": 0.9}},
    {"step": 520, "lr": 1e-4, "grad_norm": 4.0},
    {"step": 540, "lr": 1e-4, "grad_norm": 10.0},
]


def test_counts_percentiles_and_above_fraction(tmp_path):
    r = fg.run_stats(_write(tmp_path, "exp025-formal-A-s0", ROWS))
    assert r["name"] == "exp025-formal-A-s0"
    assert r["n_train_rows"] == 5
    assert r["n_dev_rows"] == 2
    assert r["grad_norm"]["p10"] == pytest.approx(1.4)
    assert r["grad_norm"]["p50"] == pytest.approx(3.0)
    assert r["grad_norm"]["p90"] == pytest.approx(7.6)
    assert r["grad_norm"]["max"] == pytest.approx(10.0)
    assert r["n_above_clip"] == 2                 # 4.0 与 10.0；3.0 本身不算「高于」
    assert r["frac_above_clip"] == pytest.approx(2 / 5)


def test_effective_lr_after_warmup_only(tmp_path):
    r = fg.run_stats(_write(tmp_path, "exp025-formal-B-s1", ROWS))
    assert r["warmup_step"] == 500
    assert r["n_after_warmup"] == 2
    assert r["median_lr_eff_after_warmup"] == pytest.approx((1e-4 * 3.0 / 4.0 + 1e-4 * 3.0 / 10.0) / 2)


def test_scan_skips_dirs_without_metrics(tmp_path):
    _write(tmp_path, "exp025-formal-A-s0", ROWS)
    (tmp_path / "exp025-formal-A-s1").mkdir()
    (tmp_path / "notes.txt").write_text("x")
    out = fg.scan(tmp_path)
    assert list(out["runs"]) == ["exp025-formal-A-s0"]


def test_clip_and_warmup_come_from_run_json(tmp_path):
    """运行记录里有配置就按它的裁剪阈值与 warmup 判（这是正本）；没有就用默认 3.0 / 500。"""
    d = _write(tmp_path, "exp025-formal-A-s2", ROWS)
    (d / "run.json").write_text(json.dumps({"config": {"optim": {"grad_clip": 1.0, "warmup_steps": 45}}}))
    r = fg.run_stats(d)
    assert r["clip"] == pytest.approx(1.0)
    assert r["warmup_step"] == 45
    assert r["n_above_clip"] == 4                 # 2 · 3 · 4 · 10 大于 1.0（1.0 本身不算）
    assert r["n_after_warmup"] == 3               # 第 60 · 520 · 540 步（第 20 · 40 步在 warmup 里）


def test_empty_run_does_not_crash(tmp_path):
    r = fg.run_stats(_write(tmp_path, "exp025-formal-B-s2", [{"step": 20, "lr": 1e-4, "dev": {"a": 1}}]))
    assert r["n_train_rows"] == 0
    assert r["grad_norm"] is None
    assert r["frac_above_clip"] is None
    assert r["median_lr_eff_after_warmup"] is None


def test_main_writes_json(tmp_path, capsys):
    runs = tmp_path / "runs"
    _write(runs, "exp025-formal-A-s0", ROWS)
    out = tmp_path / "gn.json"
    assert fg.main([str(runs), "--out", str(out)]) == 0
    d = json.loads(out.read_text())
    assert set(d["runs"]) == {"exp025-formal-A-s0"}
