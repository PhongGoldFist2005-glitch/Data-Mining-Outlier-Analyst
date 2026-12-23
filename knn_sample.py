from heapq import nlargest
from math import dist
from random import Random
from demo import BUDGET, run
from knn import K


def sample_bounds(points, k, r):
    sample = sorted(Random(17).sample(range(len(points)), min(len(points), max(48, k, r))))
    columns = {j: [dist(points[j], p) for p in points] for j in sample}
    exact = {j: sorted(d for i, d in enumerate(columns[j]) if i != j)[k-1] for j in sample}
    remaining = [i for i in range(len(points)) if i not in columns]
    bounds = {i: sorted(columns[j][i] for j in sample)[k-1] for i in remaining}
    return columns, exact, bounds


def best(exact, r):
    return dict(nlargest(r, exact.items(), key=lambda item: (item[1], -item[0])))


def detect(points, k=K, r=BUDGET):
    columns, exact, bounds = sample_bounds(points, k, r)
    top = best(exact, r)
    for i, upper in bounds.items():
        if upper < min(top.values()):
            continue
        distances = [column[i] for column in columns.values()]
        distances.extend(dist(points[i], points[j]) for j in bounds if j != i)
        top[i] = sorted(distances)[k-1]
        top = best(top, r)
    return top


if __name__ == "__main__":
    run(__file__, "8.5 · k-NN — cắt tỉa bằng mẫu", detect, top_only=True)
