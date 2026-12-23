from math import dist
from statistics import mean
from demo import run


def fit_clusters(points):
    # Hai tâm khởi tạo theo tứ phân vị trên trục x₁.
    ordered = sorted(points)
    centers = [ordered[len(points)//4], ordered[3*len(points)//4]]
    for _ in range(100):
        groups = [min(range(2), key=lambda j: dist(p, centers[j])) for p in points]
        updated = []
        for j in range(2):
            members = [p for p, g in zip(points, groups) if g == j]
            updated.append(tuple(map(mean, zip(*members))) if members else centers[j])
        if updated == centers:
            break
        centers = updated
    groups = [min(range(2), key=lambda j: dist(p, centers[j])) for p in points]
    return centers, groups


def scores(points):
    centers, groups = fit_clusters(points)
    return [dist(p, centers[g]) for p, g in zip(points, groups)]


if __name__ == "__main__":
    run(__file__, "8.4 · K-means — khoảng cách tới tâm cụm", scores)
