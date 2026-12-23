from math import dist, inf, sqrt
from demo import gaussian, mahal2, run


def scores(points, size=20):
    distances = [[dist(p, q) for q in points] for p in points]
    result = []
    for i, p in enumerate(points):
        group = [i]
        closest = distances[i].copy()
        closest[i] = inf
        while len(group) < min(size, len(points)):
            j = min(range(len(points)), key=closest.__getitem__)
            group.append(j)
            closest[j] = inf
            # Single linkage: khoảng cách nhỏ nhất đến toàn bộ nhóm đã chọn.
            for h, d in enumerate(distances[j]):
                if closest[h] != inf:
                    closest[h] = min(closest[h], d)
        model = gaussian([points[h] for h in group])
        result.append(sqrt(mahal2(p, model)))
    return result


if __name__ == "__main__":
    run(__file__, "8.5 · Mahalanobis cục bộ theo lân cận liên kết đơn", scores)
