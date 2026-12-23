from heapq import heapify, heapreplace
from math import dist
from demo import BUDGET, run
from knn import K
from knn_sample import best, sample_bounds


def detect(points, k=K, r=BUDGET):
    columns, exact, bounds = sample_bounds(points, k, r)
    top = best(exact, r)
    scan_order = sorted(bounds, key=bounds.__getitem__)
    for i in reversed(scan_order):
        threshold = min(top.values())
        if bounds[i] < threshold:
            break
        nearest = [-d for d in sorted(col[i] for col in columns.values())[:k]]
        heapify(nearest)
        for j in scan_order:
            if i == j:
                continue
            d = dist(points[i], points[j])
            if d < -nearest[0]:
                heapreplace(nearest, -d)
            if -nearest[0] < threshold:
                break
        else:
            top[i] = -nearest[0]
            top = best(top, r)
    return top


if __name__ == "__main__":
    run(__file__, "8.5 · k-NN — cắt tỉa và dừng sớm", detect, top_only=True)
