from demo import run


def size(values, epsilon):
    """Số đại diện tối thiểu trên một trục, sai số tuyệt đối ≤ epsilon."""
    right = float("-inf")
    count = 0
    for value in sorted(values):
        if value > right:
            # Đại diện value + epsilon phủ đoạn [value, value + 2*epsilon].
            right = value + 2 * epsilon
            count += 1
    return count


def cost(points, epsilon):
    # Mô hình 2D dùng hai bảng mã độc lập. Chi phí là tổng số đại diện.
    return sum(size(axis, epsilon) for axis in zip(*points))


def scores(points, epsilon=.45):
    full = cost(points, epsilon)
    return [full - cost(points[:i] + points[i+1:], epsilon) for i in range(len(points))]


if __name__ == "__main__":
    run(__file__, "8.7 · Ảnh hưởng lên kích thước codebook", scores)
