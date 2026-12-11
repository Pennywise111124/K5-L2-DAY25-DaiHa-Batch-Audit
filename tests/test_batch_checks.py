"""DaiHa P2 thresholds, peer comparison and sparse evidence (synthetic only)."""
import copy
import math
from types import SimpleNamespace
import unittest

from src import batch_checks as b
from scripts.fix_lot import fix


class BatchRules(unittest.TestCase):
    def ctx(self, **changes):
        row = dict(n=20, base=-1.74, ground=0.0, ground_n=20,
                   l=4.4, w=1.8, h=1.5, inside=1.0, xy_n=20,
                   offset_x=-0.3, offset_y=0.0, yaw_n=20, yaw_rate=0.0,
                   positive_x=0.0, negative_x=1.0, positive_y=0.0, negative_y=0.0)
        peers = {f"lo{i}": {"Car": copy.deepcopy(row)} for i in range(1, 7)}
        peers["lo1"]["Car"].update(changes)
        return SimpleNamespace(name="lo1", stats=peers["lo1"], all_stats=peers)

    def test_clean_and_common_bias_do_not_flag(self):
        ctx = self.ctx()
        for kind in ("base", "ground", "size", "xy", "yaw"):
            self.assertFalse(b.assess(ctx, kind)["flag"], kind)
        for stats in ctx.all_stats.values():
            stats["Car"]["base"] += 0.6
        self.assertFalse(b.assess(ctx, "base")["flag"])

    def test_each_anomaly_and_minimum_sample(self):
        cases = [("base", {"base": -1.14}), ("ground", {"ground": 0.6}),
                 ("size", {"l": 5.0}),
                 ("xy", {"offset_y": 0.5, "positive_y": 0.8}),
                 ("yaw", {"yaw_rate": 0.8})]
        for kind, changes in cases:
            with self.subTest(kind=kind):
                self.assertTrue(b.assess(self.ctx(**changes), kind)["flag"])
                self.assertFalse(b.assess(self.ctx(n=14, **changes), kind)["flag"])

    def test_sparse_lidar_and_inconsistent_xy_do_not_flag(self):
        for kind, changes in (("ground", dict(ground=0.6, ground_n=14)),
                              ("xy", dict(offset_y=0.5, positive_y=0.8, xy_n=14)),
                              ("yaw", dict(yaw_rate=0.8, yaw_n=14)),
                              ("xy", dict(offset_y=0.5, positive_y=0.6))):
            self.assertFalse(b.assess(self.ctx(**changes), kind)["flag"])

    def test_missing_peers_cannot_supply_baseline(self):
        ctx = self.ctx(base=-1.14)
        ctx.all_stats = {"lo1": ctx.stats}
        self.assertFalse(b.assess(ctx, "base")["flag"])

    def test_ground_detects_cyclist_with_its_own_valid_sample(self):
        ctx = self.ctx()
        for stats in ctx.all_stats.values():
            stats["Cyclist"] = dict(stats["Car"], base=-1.56, ground=0.06)
        ctx.stats["Cyclist"].update(base=-0.89, ground=0.55)
        result = b.assess(ctx, "ground")
        self.assertEqual(result["evidence"]["flagged_classes"], ["Cyclist"])
        ctx.stats["Cyclist"]["ground_n"] = 14
        self.assertFalse(b.assess(ctx, "ground")["flag"])

    def test_yaw_wrap_and_class_specific_denominator(self):
        import numpy as np
        car = dict(frame="s01f00", label="Car", x=10, y=0, z=-0.99,
                   l=4.4, w=1.8, h=1.5, yaw=math.radians(359))
        cyclist = dict(car, label="Cyclist", x=12, yaw=math.radians(1))
        ctx = SimpleNamespace(ground_z=lambda box: None,
                              points_in=lambda box: np.zeros((0, 4)),
                              neighbors=lambda box, r: [car] if box is cyclist else [cyclist])
        rows = b.measure([car, cyclist], ctx)
        self.assertEqual(rows["Cyclist"]["yaw_rate"], 0)
        self.assertEqual(rows["Car"]["yaw_n"], 0)
        self.assertEqual(rows["Car"]["xy_n"], 0)

    def test_fix_preserves_base_and_metadata_without_mutating_input(self):
        args = SimpleNamespace(only=None, drop=None, cls="Car", dx=0, dy=0, dz=0,
                               dyaw=math.pi, scale_l=1.15, scale_w=1.15, scale_h=1.15,
                               keep_base=True)
        box = dict(label="Car", x=10, y=0, z=-0.99, length=4, width=1.8,
                   height=1.5, yaw=0, pp_id="keep-me")
        doc = dict(meta={"lot": "test"}, frames={"s01f00": [box]})
        out, changed, dropped = fix(doc, args)
        result = out["frames"]["s01f00"][0]
        self.assertAlmostEqual(result["z"]-result["height"]/2, -1.74)
        self.assertEqual(result["pp_id"], "keep-me")
        self.assertEqual((changed, dropped), (1, 0))
        self.assertEqual(box["length"], 4)
        args.dz = float("nan")
        with self.assertRaises(ValueError):
            fix(doc, args)


if __name__ == "__main__":
    unittest.main()


class ShiftRule(unittest.TestCase):
    """L-XY by grid search: one lot shifted, peers centred (synthetic statistics)."""

    def ctx(self, **changes):
        row = dict(n=40, base=-1.74, ground=0.05, ground_n=40, l=4.0, w=1.75, h=1.5, inside=0.6,
                   xy_n=40, yaw_n=0, shift_dx=0.0, shift_dy=0.025, shift_m=0.025, shift_gain=1.0)
        peers = {f"lo{i}": {"Car": dict(row)} for i in range(1, 7)}
        peers["lo1"]["Car"].update(changes)
        return SimpleNamespace(name="lo1", stats=peers["lo1"], all_stats=peers)

    def test_clean_lot_does_not_flag(self):
        self.assertFalse(b.assess(self.ctx(), "xy_shift")["flag"])

    def test_shifted_lot_flags_with_fix(self):
        result = b.assess(self.ctx(shift_dx=-0.375, shift_dy=0.325, shift_m=0.496, shift_gain=1.45), "xy_shift")
        self.assertTrue(result["flag"])
        self.assertEqual(result["type"], "L-XY")
        fix = result["evidence"]["car"]["comparison"]["suggested_fix"]
        self.assertEqual((fix["dx"], fix["dy"]), (-0.375, 0.325))

    def test_small_gain_does_not_flag(self):
        # Shrunk boxes (lo4) also move toward dense points, but gain only ~1.2.
        self.assertFalse(b.assess(self.ctx(shift_dx=-0.375, shift_dy=-0.1, shift_m=0.388, shift_gain=1.21),
                                  "xy_shift")["flag"])

    def test_too_few_boxes_do_not_flag(self):
        self.assertFalse(b.assess(self.ctx(n=14, shift_m=0.5, shift_gain=1.6), "xy_shift")["flag"])
