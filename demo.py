"""Dữ liệu, phép tính 2D và đánh giá dùng chung cho các ví dụ."""
from itertools import groupby
from math import dist
from pathlib import Path
from random import Random
import csv

OUTPUT = Path(__file__).resolve().parent / "output"
BUDGET = 18  # Số quan sát có thể kiểm tra, đặt trước khi xem nhãn.


def dataset():
    rng = Random(42)
    rows = []
    for n, cx, cy, sx, slope, sy in [(120, -2, -1, .55, .65, .30),
                                       (100, 2, 1, 1.05, -.45, .50)]:
        for _ in range(n):
            dx = rng.gauss(0, sx)
            rows.append(((cx + dx, cy + slope * dx + rng.gauss(0, sy)), 0))
    rows.extend(((rng.uniform(-6, 6), rng.uniform(-5, 5)), 1) for _ in range(16))
    rows.extend(((rng.gauss(0, .22), rng.gauss(3.7, .22)), 1) for _ in range(6))
    rng.shuffle(rows)
    points, labels = zip(*rows)
    return list(points), list(labels)


def gaussian(points, weights=None):
    """Trung bình và ba phần tử riêng của ma trận hiệp phương sai 2x2."""
    if weights is None:
        weights = [1] * len(points)
    total = sum(weights)
    mx, my = (sum(w * p[j] for p, w in zip(points, weights)) / total for j in range(2))
    xx = yy = 1e-6  # Điều chuẩn trên đường chéo.
    xy = 0.
    for (x, y), w in zip(points, weights):
        dx, dy = x - mx, y - my
        xx += w / total * dx * dx
        xy += w / total * dx * dy
        yy += w / total * dy * dy
    return (mx, my), (xx, xy, yy)


def mahal2(point, model):
    (mx, my), (xx, xy, yy) = model
    dx, dy = point[0] - mx, point[1] - my
    return (yy * dx**2 - 2 * xy * dx * dy + xx * dy**2) / (xx * yy - xy**2)


def neighbors(points):
    return [sorted((dist(p, q), j) for j, q in enumerate(points) if j != i)
            for i, p in enumerate(points)]


def roc(scores, labels):
    order = sorted(range(len(scores)), key=scores.__getitem__, reverse=True)
    positives = sum(labels)
    negatives = len(labels) - positives
    curve = [(0., 0.)]
    tp = fp = 0
    for _, group in groupby(order, key=scores.__getitem__):
        for i in group:
            tp += labels[i]
            fp += 1 - labels[i]
        curve.append((fp / negatives, tp / positives))
    auc = sum((x2 - x1) * (y1 + y2) / 2
              for (x1, y1), (x2, y2) in zip(curve, curve[1:]))
    return curve, auc


def run(filename, title, detector, *, top_only=False):
    from chart import render
    points, labels = dataset()
    result = detector(points)
    if top_only:
        selected = set(result)
        curve, auc = [], None
    else:
        selected = set(sorted(range(len(points)), key=result.__getitem__, reverse=True)[:BUDGET])
        curve, auc = roc(result, labels)
    tp = sum(labels[i] for i in selected)
    fp = len(selected) - tp
    fn = sum(labels) - tp
    tn = len(points) - tp - fp - fn
    metrics = dict(TP=tp, FP=fp, FN=fn, TN=tn, precision=tp / len(selected),
                   recall=tp / sum(labels), F1=2 * tp / (2 * tp + fp + fn))
    if auc is not None:
        metrics["ROC-AUC"] = auc
    stem = Path(filename).stem
    OUTPUT.mkdir(exist_ok=True)
    with (OUTPUT / f"{stem}.csv").open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out)
        writer.writerow(["id", "x1", "x2", "label", "score", "flag"])
        for i, ((x, y), label) in enumerate(zip(points, labels)):
            score = result.get(i, "") if top_only else result[i]
            writer.writerow([i, x, y, label, score, int(i in selected)])
    render(OUTPUT / f"{stem}.svg", title, points, labels, selected, metrics, curve)
    print(stem, " ".join(f"{k}={v:.3f}" if isinstance(v, float) else f"{k}={v}"
                         for k, v in metrics.items()))
