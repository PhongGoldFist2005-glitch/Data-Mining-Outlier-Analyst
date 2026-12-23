"""Xuất hình SVG độc lập bằng thư viện chuẩn."""
from xml.sax.saxutils import escape


def render(path, title, points, labels, selected, metrics, curve):
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="465" viewBox="0 0 1060 465">',
             '<rect width="100%" height="100%" fill="white"/>',
             '<g font-family="Arial,sans-serif" fill="#172d42">']

    def text(x, y, value, size=14):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}">{escape(str(value))}</text>')

    def line(x1, y1, x2, y2, color="#cfdae3"):
        parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}"/>')

    text(25, 35, title, 23)
    for left, name, flags in [(45, "Nhãn sinh dữ liệu", labels),
                              (395, "Dự đoán", [i in selected for i in range(len(points))])]:
        text(left, 75, name, 18)
        for x in range(-6, 7, 2):
            px = left + (x + 7) * 21
            line(px, 100, px, 352)
            text(px - 6, 372, x, 12)
        for y in range(-4, 5, 2):
            py = 226 - y * 21
            line(left, py, left + 294, py)
            text(left - 20, py + 4, y, 12)
        text(left + 285, 390, "x₁")
        text(left - 20, 102, "x₂")
        for (x, y), flag in sorted(zip(points, flags), key=lambda item: item[1]):
            color = "#ce482b" if flag else "#39779d"
            radius = 4.2 if flag else 2.9
            parts.append(f'<circle cx="{left + (x+7)*21:.2f}" cy="{226-y*21:.2f}" r="{radius}" fill="{color}" opacity=".85"/>')
    text(745, 75, "Đánh giá", 18)
    if curve:
        x, y, w, h = 795, 225, 200, 118
        line(x, y, x+w, y)
        line(x, y, x, y-h)
        line(x, y, x+w, y-h)
        coords = " ".join(f"{x+a*w:.2f},{y-b*h:.2f}" for a, b in curve)
        parts.append(f'<polyline points="{coords}" fill="none" stroke="#12645a" stroke-width="2"/>')
        text(x-45, y-h+5, "TPR 1", 12)
        text(x-12, y+12, "0", 12)
        text(x+w-36, y+18, "FPR 1", 12)
    else:
        text(745, 145, "Cắt tỉa chỉ trả về top-r.")
    text(745, 275, f"TP {metrics['TP']}     FP {metrics['FP']}     FN {metrics['FN']}     TN {metrics['TN']}")
    for j, (key, val) in enumerate(list(metrics.items())[4:]):
        text(745, 305 + j * 22, f"{key}   {val:.3f}")
    text(45, 430, f"Xanh: bình thường     •     Cam: ngoại lai     |     {len(points)} quan sát, {len(selected)} điểm được gắn cờ")
    path.write_text("\n".join(parts + ["</g></svg>"]), encoding="utf-8")
