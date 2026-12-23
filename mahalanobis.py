from math import sqrt
from demo import gaussian, mahal2, run


def scores(points):
    model = gaussian(points)
    return [sqrt(mahal2(p, model)) for p in points]


if __name__ == "__main__":
    run(__file__, "8.2 · Khoảng cách Mahalanobis toàn cục", scores)
