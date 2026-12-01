"""每步真实步长（假设 1）：合成数据 3 步 · 更新范数 = 参数实际变化量 · 不裁剪时裁剪占比为 0。"""
import json

import pytest
import torch

import config as cfgmod
import step_probe as sp
import train


def _cfg(tmp_path, **over):
    d = {"run": {"out_dir": str(tmp_path), "name": "p", "seed": 0},
         "model": {"variant": "A"},
         "data": {"kind": "synthetic", "seg_s": 1.0, "batch": 2, "num_workers": 0, "dev_n": 2,
                  "dev_batches": 1, "calib_batches": 1, "dev_seed": 1},
         "optim": {"lr": 1e-3, "warmup_steps": 2},
         "schedule": {"max_steps": 3, "log_every": 1, "ckpt_every": 3, "eval_every": 3},
         "limits": {"max_hours": 1.0, "max_usd": 1.0},
         "device": "cpu"}
    for k, v in over.items():
        a, b = k.split(".")
        d.setdefault(a, {})[b] = v
    return cfgmod.from_dict(d)


@pytest.fixture(scope="module")
def setup(tmp_path_factory):
    """建一次模型与损失（加载官方起点权重要几秒），三条测试共用；每个测试自己造优化器。"""
    tmp = tmp_path_factory.mktemp("sp")
    cfg = _cfg(tmp)
    device = torch.device("cpu")
    model = sp.make_model(cfg, device)
    batches = sp.take_batches(cfg, 3)
    crit, cal = sp.crit_for(cfg, model, batches[:1], device)
    return cfg, device, model, batches, crit, cal


def _opt_sched(cfg, model):
    opt = torch.optim.Adam([p for p in model.parameters() if p.requires_grad], lr=cfg.optim.lr,
                           betas=tuple(cfg.optim.betas))
    sched = torch.optim.lr_scheduler.LambdaLR(opt, train._lr_lambda(0))
    return opt, sched


def test_update_equals_actual_parameter_change(setup):
    cfg, device, model, batches, crit, _ = setup
    opt, sched = _opt_sched(cfg, model)
    before = sp.flat_params(model)
    r = sp.step_once(model, crit, batches[0], opt, sched, clip=None)
    after = sp.flat_params(model)
    expect = float(torch.linalg.vector_norm(after - before) / torch.linalg.vector_norm(before))
    assert r["update"] == pytest.approx(expect, rel=1e-6)
    assert r["update"] > 0
    assert r["clipped"] is False            # 没裁剪
    assert r["grad_norm"] > 0


def test_flat_params_only_trainable(setup):
    _, _, model, _, _, _ = setup
    v = sp.flat_params(model)
    n = sum(p.numel() for p in model.parameters() if p.requires_grad)
    assert v.numel() == n
    assert n < sum(p.numel() for p in model.parameters())   # ERB 滤波器组是固定的，不进更新范数


def test_grad_norm_matches_torch_clip_return(setup):
    cfg, device, model, batches, crit, _ = setup
    opt, _ = _opt_sched(cfg, model)
    batch = batches[1]
    loss, _ = train.forward_loss(model, crit, batch, device)
    opt.zero_grad(set_to_none=True)
    loss.backward()
    gn_mine = sp.grad_norm(model)
    gn_torch = float(torch.nn.utils.clip_grad_norm_(model.parameters(), 1e9))
    assert gn_mine == pytest.approx(gn_torch, rel=1e-6)
    opt.zero_grad(set_to_none=True)


def test_probe_json_keys_and_noclip_fraction(tmp_path, setup):
    cfg, device, _, batches, _, cal = setup
    specs = [{"name": "a_clip", "lr": 1e-4, "clip": 3.0},
             {"name": "b_noclip", "lr": 1e-4, "clip": None}]
    out = sp.probe(cfg, steps=3, specs=specs, warmup=0, seed=0, batch_list=batches, calib=(batches, cal))
    assert out["steps"] == 3
    assert out["warmup"] == 0
    assert set(out["configs"]) == {"a_clip", "b_noclip"}
    for row in out["configs"].values():
        for k in ("name", "lr", "clip", "steps", "clip_frac", "clip_frac_warm", "grad_norm", "update",
                  "update_all", "drift", "lr_last"):
            assert k in row, k
        for k in ("p10", "p50", "p90", "max"):
            assert k in row["grad_norm"]
        for k in ("p10", "p50", "p90"):
            assert k in row["update"]
        assert row["update"]["p50"] > 0
        assert row["drift"] > 0
    assert out["configs"]["b_noclip"]["clip"] is None
    assert out["configs"]["b_noclip"]["clip_frac"] == 0.0
    assert out["configs"]["b_noclip"]["clip_frac_warm"] == 0.0
    p = tmp_path / "probe.json"
    p.write_text(json.dumps(out))
    assert json.loads(p.read_text())["configs"]["a_clip"]["clip"] == 3.0


def test_warmup_slice_never_falls_back_to_all_rows(tmp_path, setup):
    """warmup 后面的切片：有几步就只用几步（不退回全部步）。"""
    cfg, device, _, batches, _, cal = setup
    specs = [{"name": "w", "lr": 1e-4, "clip": 3.0}]
    row = sp.probe(cfg, steps=3, specs=specs, warmup=1, seed=0,
                   batch_list=batches, calib=(batches, cal))["configs"]["w"]
    assert row["steps"] == 3 and row["warm_rows"] == 2
    assert row["clip_frac_warm"] is not None


def test_warmup_beyond_steps_writes_null(tmp_path, setup):
    """steps=3、warmup=5：切片是空的 → 那些统计写 null，不许拿全部步充数。"""
    cfg, device, _, batches, _, cal = setup
    specs = [{"name": "w", "lr": 1e-4, "clip": 3.0}]
    row = sp.probe(cfg, steps=3, specs=specs, warmup=5, seed=0,
                   batch_list=batches, calib=(batches, cal))["configs"]["w"]
    assert row["steps"] == 3 and row["warmup"] == 5 and row["warm_rows"] == 0
    assert row["clip_frac_warm"] is None
    assert row["update"] == {"p10": None, "p50": None, "p90": None}
    # 全部步的统计仍然有（它们不用 warmup 切片）
    assert row["clip_frac"] is not None
    assert row["update_all"]["p50"] is not None


def test_same_batches_for_every_config(setup):
    """两种配置跑的是同一批数据：梯度范数第一步完全相同（模型起点也相同）。"""
    cfg, device, _, batches, _, cal = setup
    specs = [{"name": "x", "lr": 1e-4, "clip": None}, {"name": "y", "lr": 1e-4, "clip": None}]
    out = sp.probe(cfg, steps=2, specs=specs, warmup=0, seed=0, batch_list=batches, calib=(batches, cal))
    assert out["configs"]["x"]["grad_norm_first"] == pytest.approx(out["configs"]["y"]["grad_norm_first"])


def test_parse_specs():
    assert sp.parse_specs(["a:1e-4:none", "b:1e-3:3.0"]) == [
        {"name": "a", "lr": 1e-4, "clip": None}, {"name": "b", "lr": 1e-3, "clip": 3.0}]
    assert len(sp.DEFAULT_CONFIGS) == 3
    assert [c["clip"] for c in sp.DEFAULT_CONFIGS] == [3.0, None, 3.0]
