from statistics import mean
from demo import neighbors, run
from knn import K


def scores(points, k=K):
    rows = neighbors(points)
    kth = [row[k-1][0] for row in rows]
    local = [[(d, j) for d, j in row if d <= limit] for row, limit in zip(rows, kth)]
    # AR là trung bình khoảng cách tiếp cận. LOF dùng tỷ số AR_i / AR_j.
    ar = [max(1e-12, mean(max(d, kth[j]) for d, j in group)) for group in local]
    return [mean(ar[i] / ar[j] for _, j in group) for i, group in enumerate(local)]


if __name__ == "__main__":
    run(__file__, "8.5 · Local Outlier Factor (LOF)", scores)
