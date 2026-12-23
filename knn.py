from demo import neighbors, run

K = 12


def scores(points, k=K):
    return [row[k-1][0] for row in neighbors(points)]


if __name__ == "__main__":
    run(__file__, "8.5 · Khoảng cách đến láng giềng thứ 12", scores)
