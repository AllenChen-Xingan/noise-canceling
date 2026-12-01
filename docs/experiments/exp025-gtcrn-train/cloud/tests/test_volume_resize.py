"""扩网络盘：要 --yes、只能变大、不超过上限、过花费检查；账本按扩盘时刻换单价。假接口，不连网。"""

import datetime as dt
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)

import config as C  # noqa: E402
import ledger as L  # noqa: E402
from test_cloud import Base  # noqa: E402


class TestVolumeResize(Base):
    def setUp(self):
        super().setUp()
        self.run_cli("volume-create", "--yes")
        self.vid = next(iter(self.fake.volumes))

    def test_needs_yes(self):
        with self.assertRaises(SystemExit):
            self.run_cli("volume-resize", "--size", "200")
        self.assertEqual(self.fake.volumes[self.vid]["size"], C.VOLUME_SIZE_GB)

    def test_grows_and_logs_new_rate(self):
        out, _ = self.run_cli("volume-resize", "--size", "200", "--yes")
        self.assertIn("200 GB", out)
        self.assertEqual(self.fake.volumes[self.vid]["size"], 200)
        row = L.read_rows(self.ledger)[-1]
        self.assertEqual((row["action"], row["resource_id"]), ("volume_resize", self.vid))
        self.assertAlmostEqual(float(row["usd_per_hr"]), L.volume_hourly(200), places=6)
        self.assertAlmostEqual(L.volume_reserve(L.read_rows(self.ledger)), L.volume_hourly(200) * C.VOLUME_RESERVE_HOURS,
                               places=2)  # 预留按新大小

    def test_refuses_shrink_same_or_over_cap(self):
        for size in (C.VOLUME_SIZE_GB - 10, C.VOLUME_SIZE_GB, C.VOLUME_MAX_GB + 1):
            with self.subTest(size), self.assertRaises(SystemExit):
                self.run_cli("volume-resize", "--size", str(size), "--yes")
        self.assertFalse([c for c in self.fake.calls if c[0] == "PATCH"])

    def test_cap_is_250_per_d125(self):
        # D125（2026-12-01）：盘到平台配额后写入变 0 字节，上限从 200 改到 250 GB
        self.assertEqual(C.VOLUME_MAX_GB, 250)
        self.run_cli("volume-resize", "--size", "250", "--yes")
        self.assertEqual(self.fake.volumes[self.vid]["size"], 250)
        row = L.read_rows(self.ledger)[-1]
        self.assertEqual((row["action"], row["resource_id"]), ("volume_resize", self.vid))
        patches = [c for c in self.fake.calls if c[0] == "PATCH"]
        with self.assertRaises(SystemExit):
            self.run_cli("volume-resize", "--size", "251", "--yes")
        self.assertEqual([c for c in self.fake.calls if c[0] == "PATCH"], patches)  # 被拒时不多发 PATCH
        self.assertEqual(self.fake.volumes[self.vid]["size"], 250)

    def test_over_budget_never_patches(self):
        # 账上已花到上限减 5 美元：盘费预留（150 GB 一个月 10.5 + 多出 50 GB 一个月 3.5）一加就过上限
        L.append_row({"action": "pod_delete", "resource_id": "old", "est_usd": str(C.SPEND_CAP_USD - 5.0),
                      "usd_per_hr": "1"}, self.ledger)
        with self.assertRaises(SystemExit):
            self.run_cli("volume-resize", "--size", "200", "--yes")
        self.assertFalse([c for c in self.fake.calls if c[0] == "PATCH"])

    def test_spend_switches_rate_at_resize_time(self):
        t0 = dt.datetime(2026, 11, 1, tzinfo=dt.timezone.utc)
        rows = [{"action": "volume_create", "resource_id": "v", "usd_per_hr": "0.01", "started_utc": L.iso(t0)},
                {"action": "volume_resize", "resource_id": "v", "usd_per_hr": "0.02",
                 "started_utc": L.iso(t0 + dt.timedelta(hours=10))}]
        self.assertAlmostEqual(L.volume_spent(rows, t0 + dt.timedelta(hours=30)), 10 * 0.01 + 20 * 0.02)


if __name__ == "__main__":
    import unittest
    unittest.main()
