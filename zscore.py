from statistics import mean, pstdev
from demo import run


def scores(points):
    # Áp dụng Z-score đơn biến cho từng trục, lấy độ lệch lớn hơn.
    axes = [(mean(axis), pstdev(axis)) for axis in zip(*points)]
    return [max(abs(value - mu) / sd if sd else 0 for value, (mu, sd) in zip(p, axes))
            for p in points]


if __name__ == "__main__":
    run(__file__, "8.2 · Z-score theo từng thuộc tính", scores)
