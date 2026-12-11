"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0
MIN_BOXES = 15
# L-XY by search: the common (dx, dy) that puts the most LiDAR points inside a class's boxes.
# The raw centroid offset is biased toward the sensor (only the near face is seen), so the
# search compares the box with the point cloud instead. A clean lot peaks at (0, 0).
SHIFT_CLASSES = ("Car", "Cyclist")
SHIFT_COARSE = np.round(np.arange(-0.6, 0.6001, 0.1), 3)
SHIFT_FINE = np.round(np.arange(-0.1, 0.1001, 0.025), 3)
SHIFT_MIN_M = 0.25      # shift worth a lot-level fix (rubric tolerance is 0.15 m)
SHIFT_MIN_GAIN = 1.30   # mean points per box must rise by 30 % at the best shift


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def shift_search(boxes, ctx):
    """Grid-search one (dx, dy) for every box of a class; return the shift and the gain in points.

    Moving each box by (dx, dy) is scored by the mean number of points that fall in its footprint
    (z band unchanged). Coarse 0.1 m grid over +-0.6 m, then 0.025 m around the best cell.
    """
    local = []
    for b in boxes:
        pts = ctx.points(b["frame"])
        reach = math.hypot(b["l"], b["w"]) / 2 + 0.9
        near = pts[(np.abs(pts[:, 0] - b["x"]) <= reach) & (np.abs(pts[:, 1] - b["y"]) <= reach)
                   & (np.abs(pts[:, 2] - b["z"]) <= b["h"] / 2)]
        local.append((near[:, 0] - b["x"], near[:, 1] - b["y"],
                      math.cos(b["yaw"]), math.sin(b["yaw"]), b["l"] / 2, b["w"] / 2))
    if not local:
        return None

    def score(dx, dy):
        total = 0
        for px, py, c, s, half_l, half_w in local:
            qx, qy = px - dx, py - dy
            total += np.count_nonzero((np.abs(c * qx + s * qy) <= half_l) & (np.abs(-s * qx + c * qy) <= half_w))
        return total / len(local)

    start = score(0.0, 0.0)
    best = max(((score(dx, dy), dx, dy) for dx in SHIFT_COARSE for dy in SHIFT_COARSE),
               key=lambda item: (item[0], -math.hypot(item[1], item[2])))
    _, cx, cy = best
    best = max(((score(cx + fx, cy + fy), cx + fx, cy + fy) for fx in SHIFT_FINE for fy in SHIFT_FINE),
               key=lambda item: (item[0], -math.hypot(item[1], item[2])))
    points, dx, dy = best
    return {"shift_dx": round(float(dx), 3), "shift_dy": round(float(dy), 3),
            "shift_m": round(math.hypot(dx, dy), 3), "shift_points_before": round(start, 1),
            "shift_points_after": round(points, 1), "shift_gain": round(points / start, 3) if start else None}


def measure(lot, ctx):
    """Compute once per lot; only observed points/valid neighbors enter denominators."""
    result = {}
    for cls in SIZES:
        boxes = [b for b in lot if b["label"] == cls]
        if not boxes:
            continue
        row = {"n": len(boxes), "base": statistics.median(map(base, boxes))}
        row.update({k: statistics.median(b[k] for b in boxes) for k in "lwh"})
        row["inside"] = sum(all(lo <= b[k] <= hi for k, (lo, hi) in zip("lwh", SIZES[cls])) for b in boxes) / len(boxes)
        ground, offsets, yaw, counts = [], [], [], []
        codes = {code: 0 for code in ("E2", "E3", "E6")}
        for b in boxes:
            g = ctx.ground_z(b)
            if g is not None:
                ground.append(base(b) - g)
            pts = ctx.points_in(b)
            counts.append(len(pts))
            if len(pts) >= 5:
                dx, dy = np.median(pts[:, :2], axis=0) - [b["x"], b["y"]]
                r = math.hypot(b["x"], b["y"])
                offsets.append((float(dx), float(dy), float((dx*b["x"]+dy*b["y"])/r) if r else 0.0,
                                float((-dx*b["y"]+dy*b["x"])/r) if r else 0.0))
            cars = [o for o in ctx.neighbors(b, 8) if o["label"] == "Car"]
            if cars:
                near = min(cars, key=lambda o: math.hypot(o["x"]-b["x"], o["y"]-b["y"]))
                yaw.append(abs((b["yaw"]-near["yaw"]+math.pi) % math.tau-math.pi) > 3*math.pi/4)
            codes["E2"] += g is not None and abs(base(b)-g) > 0.3
            codes["E3"] += bool(rule_size(b, ctx))
            codes["E6"] += len(pts) < 5
        row.update(ground_n=len(ground), xy_n=len(offsets), yaw_n=len(yaw),
                   points=statistics.median(counts), **{code: n/len(boxes) for code, n in codes.items()})
        if ground:
            row["ground"] = statistics.median(ground)
        if offsets:
            for i, key in enumerate(("x", "y", "radial", "tangent")):
                row["offset_"+key] = statistics.median(v[i] for v in offsets)
                row["positive_"+key] = sum(v[i] > 0 for v in offsets)/len(offsets)
                row["negative_"+key] = sum(v[i] < 0 for v in offsets)/len(offsets)
        if yaw:
            row["yaw_rate"] = sum(yaw)/len(yaw)
        if cls in SHIFT_CLASSES and len(boxes) >= MIN_BOXES:
            found = shift_search(boxes, ctx)
            if found:
                row.update(found)
        result[cls] = row
    return result


def other(ctx, cls, key, count="n"):
    values = [classes[cls][key] for name, classes in ctx.all_stats.items()
              if name != ctx.name and cls in classes and classes[cls].get(count, 0) >= MIN_BOXES
              and key in classes[cls]]
    # Need a majority of the five peer lots; rare classes cannot form a baseline.
    return statistics.median(values) if len(values) >= 3 else None


def assess(ctx, kind):
    evidence, flagged = {}, []
    for cls, row in ctx.stats.items():
        suffix = cls.lower()
        evidence["n_"+suffix] = row["n"]
        evidence[suffix] = dict(row)
        if cls not in ("Car", "Cyclist") or row["n"] < MIN_BOXES:
            continue
        hit = False
        comparisons = {}
        if (kind == "base" and cls == "Car") or kind == "ground":
            # Cyclist base varies by scene (kerb, bike lane), so Cyclist uses only base - ground.
            key = kind
            peer = other(ctx, cls, key, "ground_n" if kind == "ground" else "n")
            value = row.get(key)
            comparisons["peer_"+key] = peer
            if value is not None and peer is not None and (kind != "ground" or row["ground_n"] >= MIN_BOXES):
                ref = REF_BASE[cls] if kind == "base" else 0
                hit = abs(value-ref) > 0.25 and abs(value-peer) > 0.2
                comparisons.update(reference=ref, delta_peer=value-peer)
                evidence["median_base_"+suffix] = row["base"]
        elif kind == "size" and cls == "Car":
            for key in "lwh":
                peer = other(ctx, cls, key)
                comparisons["peer_"+key] = peer
                if peer:
                    delta = row[key]/peer-1
                    comparisons["relative_"+key] = delta
                    hit |= abs(delta) > 0.08
            peer = other(ctx, cls, "inside")
            comparisons["peer_inside"] = peer
            hit |= peer is not None and peer-row["inside"] > 0.25
        elif kind == "xy" and cls == "Car" and row["xy_n"] >= MIN_BOXES:
            for axis in ("x", "y"):
                peer = other(ctx, cls, "offset_"+axis, "xy_n")
                comparisons["peer_offset_"+axis] = peer
                if peer is not None:
                    delta = row["offset_"+axis]-peer
                    same = row[("positive_" if delta > 0 else "negative_")+axis]
                    comparisons["delta_"+axis] = delta
                    comparisons["same_direction_"+axis] = same
                    hit |= abs(delta) > 0.25 and same >= 0.7
        elif kind == "xy_shift" and row.get("shift_m") is not None:
            peer = other(ctx, cls, "shift_m")
            comparisons.update(peer_shift_m=peer, suggested_fix={"dx": row["shift_dx"], "dy": row["shift_dy"]})
            gain = row.get("shift_gain") or 0
            hit = (row["shift_m"] >= SHIFT_MIN_M and gain >= SHIFT_MIN_GAIN
                   and (peer is None or row["shift_m"] - peer >= 0.2))
        elif kind == "yaw" and row["yaw_n"] >= MIN_BOXES:
            peer = other(ctx, cls, "yaw_rate", "yaw_n")
            comparisons["peer_yaw_rate"] = peer
            hit = peer is not None and row["yaw_rate"]-peer >= 0.3
            comparisons["camera_confirmation_required"] = 2
        evidence[suffix]["comparison"] = comparisons
        if hit:
            flagged.append(cls)
    evidence["flagged_classes"] = flagged
    types = {"base": "L-Z", "ground": "L-Z", "size": "L-SIZE", "xy": "L-XY", "xy_shift": "L-XY", "yaw": "L-YAW"}
    return {"flag": bool(flagged), "type": types[kind] if flagged else "L-NONE", "evidence": evidence}


def batch_rule_base(lot, ctx):
    return assess(ctx, "base")


def batch_rule_ground(lot, ctx):
    return assess(ctx, "ground")


def batch_rule_size(lot, ctx):
    return assess(ctx, "size")


def batch_rule_xy(lot, ctx):
    return assess(ctx, "xy")


def batch_rule_xy_shift(lot, ctx):
    return assess(ctx, "xy_shift")


def batch_rule_yaw(lot, ctx):
    return assess(ctx, "yaw")


def batch_rule_box_flags(lot, ctx):
    evidence = {}
    for cls, row in ctx.stats.items():
        evidence["n_"+cls.lower()] = row["n"]
        evidence[cls.lower()] = {code: {"rate": row[code], "peer": other(ctx, cls, code)}
                                 for code in ("E2", "E3", "E6")}
    return {"flag": False, "type": "L-NONE", "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    loaded = {}
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        ctx.name = name
        ctx.stats = measure(boxes, ctx)
        loaded[name] = (boxes, ctx)
    all_stats = {name: ctx.stats for name, (_, ctx) in loaded.items()}
    for name, (boxes, ctx) in loaded.items():
        ctx.all_stats = all_stats
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            entries.append({"lot": name, "flag": result["flag"], "type": result["type"],
                            "evidence": result.get("evidence", {}), "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": {}}])
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        args.flags.parent.mkdir(parents=True, exist_ok=True)
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
