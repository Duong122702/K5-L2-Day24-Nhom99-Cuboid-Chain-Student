"""Flag cuboids for review using a local VF point cloud and a snapshot CSV."""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Guideline v1 · Đơn A: phạm vi 30 m (v0: 50 m), dung sai kích thước siết theo lớp (v0: ±15%).
RANGE_M = 30
SIZE_TOL = {"Car": 0.05, "Truck": 0.05, "Bus": 0.05, "Pedestrian": 0.10, "Cyclist": 0.10}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        # Guideline v1 (Đơn A, ĐX-05): ±5% cho Car/Truck/Bus, ±10% cho Pedestrian/Cyclist (v0: ±15%).
        tol = SIZE_TOL[cls]
        return tuple((low * (1 - tol), high * (1 + tol)) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# ---- Luật bổ sung của Nhom99 (căn cứ guideline_v0: R-99-02, R-99-03, R-99-05, R-99-06, R-99-07) ----

VEHICLES = {"Car", "Truck", "Bus"}


def _box_frame(points, box):
    """Toạ độ điểm trong hệ hộp: u dọc trục dài, v ngang."""
    dx, dy = points[:, 0] - box["x"], points[:, 1] - box["y"]
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    return c * dx + s * dy, -s * dx + c * dy


def _yaw_gap(a, b):
    d = abs(a - b) % math.tau
    return min(d, math.tau - d)


def _bev_corners(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    return [(box["x"] + c * u - s * v, box["y"] + s * u + c * v)
            for u, v in ((box["l"] / 2, box["w"] / 2), (-box["l"] / 2, box["w"] / 2),
                         (-box["l"] / 2, -box["w"] / 2), (box["l"] / 2, -box["w"] / 2))]


def rule_occ(box, ctx):
    """R-99-02: vật gần hơn cắt tia nhìn tới giữa thân hộp trên ≥ 40% bề ngang góc nhìn
    (chia 24 ô, ô có ≥ 3 điểm che) mà occluded vẫn tắt -> E8.
    Ngưỡng 40% (không phải 20% như guideline) chọn trên vòng 1: 20% gắn cờ quá nửa số hộp."""
    if box["occluded"]:
        return []
    corners = _bev_corners(box)
    az = [math.atan2(y, x) for x, y in corners]
    center = math.atan2(box["y"], box["x"])
    rel = [((a - center + math.pi) % math.tau) - math.pi for a in az]
    lo, hi = min(rel), max(rel)
    near = min(math.hypot(x, y) for x, y in corners)
    if hi - lo < 1e-3 or near < 2:
        return []
    p = ctx.points
    rng = np.hypot(p[:, 0], p[:, 1])
    paz = ((np.arctan2(p[:, 1], p[:, 0]) - center + math.pi) % math.tau) - math.pi
    ray = box["z"] * rng / near  # độ cao tia từ cảm biến tới giữa thân hộp, tại khoảng cách rng
    blockers = p[(rng < near - 0.5) & (rng > 1.0) & (paz >= lo) & (paz <= hi) & (p[:, 2] > ray)]
    if len(blockers) < 3:
        return []
    bins = 24
    baz = ((np.arctan2(blockers[:, 1], blockers[:, 0]) - center + math.pi) % math.tau) - math.pi
    counts = np.bincount(np.clip(((baz - lo) / (hi - lo) * bins).astype(int), 0, bins - 1), minlength=bins)
    return ["E8"] if (counts >= 3).mean() >= 0.4 else []


def rule_huong(box, ctx):
    """R-99-03: xe ngược chiều (> 150°) với ≥ 2 xe cùng làn, và số xe ngược chiều nhiều hơn số xe
    cùng chiều với nó trong làn (biểu quyết đa số) -> E1.
    "Cùng làn": lệch ngang < 1,75 m đo theo hướng của cả hai xe (xe đỗ chéo không bị tính nhầm)."""
    if box["cls"] not in VEHICLES:
        return []

    def lateral(ref, other):
        c, s = math.cos(ref["yaw"]), math.sin(ref["yaw"])
        return abs(-s * (other["x"] - ref["x"]) + c * (other["y"] - ref["y"]))

    lane = [o for o in ctx.neighbors(box, 25)
            if o["cls"] in VEHICLES and lateral(o, box) < 1.75 and lateral(box, o) < 1.75]
    opposite = [o for o in lane if _yaw_gap(o["yaw"], box["yaw"]) > math.radians(150)]
    same = [o for o in lane if _yaw_gap(o["yaw"], box["yaw"]) < math.radians(30)]
    return ["E1"] if len(opposite) >= 2 and len(opposite) > len(same) else []


def rule_lop(box, ctx):
    """R-99-05 / R-99-07: kích thước trái với ranh giới lớp -> E4."""
    cls, l, h = box["cls"], box["l"], box["h"]
    wrong = ((cls == "Car" and (l > 5.3 or h > 2.1))
             or (cls == "Truck" and l < 4.6 and h < 1.9)
             or (cls == "Pedestrian" and l > 1.3)
             or (cls == "Cyclist" and l < 1.1))
    return ["E4"] if wrong else []


def rule_tam(box, ctx):
    """R-99-06: cụm điểm tràn > 0,3 m ra một phía hộp trong khi phía đối diện trống > 0,3 m -> E7."""
    p = ctx.points
    bottom, top = box["z"] - box["h"] / 2, box["z"] + box["h"] / 2
    p = p[(p[:, 2] > bottom + 0.2) & (p[:, 2] < top)]
    u, v = _box_frame(p, box)
    near = p[(np.abs(u) <= box["l"] / 2 + 0.6) & (np.abs(v) <= box["w"] / 2 + 0.4)]
    if len(near) < 15:
        return []
    u, v = _box_frame(near, box)
    for vals, half in ((u, box["l"] / 2), (v, box["w"] / 2)):
        lo, hi = np.percentile(vals, 2), np.percentile(vals, 98)
        if (hi > half + 0.3 and lo > -half + 0.3) or (lo < -half - 0.3 and hi < half - 0.3):
            return ["E7"]
    return []


def rule_trung(box, ctx):
    """R-99-01: hai hộp chồng nhau (tâm cách < 1/3 bề ngang nhỏ hơn) -> E6 trên hộp có ID lớn hơn."""
    for other in ctx.neighbors(box, 3):
        gap = math.hypot(other["x"] - box["x"], other["y"] - box["y"])
        order = lambda b: (len(str(b["id"])), str(b["id"]))  # noqa: E731  so ID số đúng thứ tự
        if gap < min(box["w"], other["w"]) / 3 and order(other) < order(box):
            return ["E6"]
    return []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= RANGE_M:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
