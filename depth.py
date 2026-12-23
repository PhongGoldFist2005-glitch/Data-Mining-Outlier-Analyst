from demo import run


def half_hull(ordered):
    hull = []
    for x, y in ordered:
        while len(hull) >= 2:
            (a, b), (c, d) = hull[-2:]
            if (c-a)*(y-b) - (d-b)*(x-a) > 0:
                break
            hull.pop()
        hull.append((x, y))
    return hull


def scores(points):
    remaining = set(points)
    depth = {}
    layer = 1
    while remaining:
        ordered = sorted(remaining)
        vertices = set(half_hull(ordered) + half_hull(reversed(ordered)))
        for p in vertices:
            depth[p] = layer
        remaining -= vertices
        layer += 1
    return [1 / depth[p] for p in points]


if __name__ == "__main__":
    run(__file__, "8.2 · FindDepthOutliers — bóc các lớp bao lồi", scores)
