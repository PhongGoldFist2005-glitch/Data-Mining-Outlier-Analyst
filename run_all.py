"""Chạy lần lượt các file với cùng trình thông dịch và cùng dữ liệu."""
import runpy
from pathlib import Path

ALGORITHMS = (
    "zscore", "mahalanobis", "depth", "gmm", "kmeans", "cluster_mahalanobis",
    "knn", "knn_sample", "knn_early_stop", "lof", "local_mahalanobis",
    "histogram", "kde", "codebook",
)

if __name__ == "__main__":
    for name in ALGORITHMS:
        runpy.run_path(str(Path(__file__).with_name(name + ".py")), run_name="__main__")
