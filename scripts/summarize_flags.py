"""P2: export box flags by lot, class and range for P3; no CVAT review implied."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.batch_checks import find_lots, read_lot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("flags", type=Path)
    parser.add_argument("--fixed", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    from math import hypot
    groups = defaultdict(lambda: {"boxes": set(), "flagged": set(), "E2": set(), "E3": set(), "E6": set()})
    lookup = {}
    for lot, (_, path) in find_lots(args.data, args.fixed).items():
        for box in read_lot(path):
            distance = hypot(box["x"], box["y"])
            band = "<15 m" if distance < 15 else "15–30 m" if distance < 30 else "30–50 m"
            key = (lot, box["label"], band)
            ref = (lot, box["frame"], box["box_id"])
            lookup[ref] = key
            groups[key]["boxes"].add(ref)
    with args.flags.open(encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            ref = (row["lot"], row["frame"], row["box_id"])
            key = lookup[ref]
            groups[key][row["code"]].add(ref)
            groups[key]["flagged"].add(ref)
    lines = ["# Thống kê cờ script · DaiHa · P2", "",
             "Cờ tự động, chưa xác nhận bằng CVAT. Mỗi box được đếm một lần trong từng cột; một box có thể mang nhiều mã.", "",
             "| Lô | Class | Khoảng cách | Tổng box | Box có cờ | E2 | E3 | E6 |",
             "|---|---|---|---:|---:|---:|---:|---:|"]
    for key, counts in sorted(groups.items()):
        lines.append("| " + " | ".join([*key, *(str(len(counts[k])) for k in ("boxes", "flagged", "E2", "E3", "E6"))]) + " |")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(lines)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
