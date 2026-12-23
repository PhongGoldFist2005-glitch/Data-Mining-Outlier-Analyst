from math import exp, log, pi
from demo import run


def scores(points, bandwidth=.5):
    normalizer = log((len(points) - 1) * 2 * pi * bandwidth**2)
    result = []
    for i, (x, y) in enumerate(points):
        terms = [-((x-a)**2 + (y-b)**2) / (2 * bandwidth**2)
                 for j, (a, b) in enumerate(points) if i != j]
        peak = max(terms)
        result.append(normalizer - peak - log(sum(exp(t - peak) for t in terms)))
    return result


if __name__ == "__main__":
    run(__file__, "8.6 · KDE Gaussian — mật độ leave-one-out", scores)
