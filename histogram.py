from collections import Counter
from math import floor
from demo import run


def scores(points, width=1.):
    cells = [(floor(x / width), floor(y / width)) for x, y in points]
    counts = Counter(cells)
    return [1 / counts[cell] for cell in cells]


if __name__ == "__main__":
    run(__file__, "8.6 · Mật độ trên lưới histogram 2D", scores)
