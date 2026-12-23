from math import sqrt
from demo import gaussian, mahal2, run
from kmeans import fit_clusters


def scores(points):
    _, groups = fit_clusters(points)
    models = {j: gaussian([p for p, g in zip(points, groups) if g == j]) for j in set(groups)}
    return [sqrt(mahal2(p, models[g])) for p, g in zip(points, groups)]


if __name__ == "__main__":
    run(__file__, "8.4 · Mahalanobis theo cụm K-means", scores)
