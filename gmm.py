from math import exp, log, pi
from demo import gaussian, mahal2, run
from kmeans import fit_clusters


def expectation(points, models, weights):
    log_norm = []
    for (_, (xx, xy, yy)), weight in zip(models, weights):
        log_norm.append(log(weight / (2 * pi)) - .5 * log(xx * yy - xy**2))
    log_density, responsibilities = [], []
    for p in points:
        terms = [a - .5 * mahal2(p, model) for a, model in zip(log_norm, models)]
        peak = max(terms)
        density = peak + log(sum(exp(t - peak) for t in terms))
        log_density.append(density)
        responsibilities.append([exp(t - density) for t in terms])
    return log_density, responsibilities


def scores(points):
    _, groups = fit_clusters(points)
    members = [[p for p, g in zip(points, groups) if g == j] for j in sorted(set(groups))]
    models = [gaussian(group) for group in members]
    weights = [len(group) / len(points) for group in members]
    previous = float("-inf")
    for _ in range(150):
        log_density, responsibilities = expectation(points, models, weights)
        likelihood = sum(log_density)
        if abs(likelihood - previous) < 1e-6:
            break
        previous = likelihood
        columns = list(zip(*responsibilities))
        models = [gaussian(points, column) for column in columns]
        weights = [sum(column) / len(points) for column in columns]
    log_density, _ = expectation(points, models, weights)
    return [-value for value in log_density]


if __name__ == "__main__":
    run(__file__, "8.3 · Hỗn hợp Gaussian — ước lượng bằng EM", scores)
