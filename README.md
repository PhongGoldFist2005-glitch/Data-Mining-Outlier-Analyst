# Phát hiện điểm ngoại lai trên dữ liệu 2D

Phần thực hành gồm 14 chương trình minh họa sáu họ phương pháp phát hiện ngoại lai ở mục 8.2–8.7 của [báo cáo AIT3003_1](Outlier_Analysis_AIT3003_1_BaoCao.pdf). Mỗi chương trình chạy trên cùng một tập điểm 2D để có thể đối chiếu vị trí các điểm được gắn cờ.

## Chạy chương trình

Dùng Python 3.8 trở lên. Toàn bộ mã sử dụng thư viện chuẩn Python. Mở PowerShell tại thư mục chứa README này và chạy thử mô hình hỗn hợp Gaussian (GMM).

```powershell
py gmm.py
Start-Process .\output\gmm.svg
```

Để chạy tất cả thuật toán, dùng lệnh sau. Trên Linux hoặc macOS, thay `py` bằng `python3`.

```powershell
py run_all.py
```

Có thể chạy riêng từng file trong bảng dưới đây, ví dụ `py lof.py`. Mỗi lần chạy, chương trình in kết quả đánh giá ra terminal và ghi một ảnh SVG cùng một bảng CSV vào [output/](output/).

## Các thuật toán theo mục của báo cáo

| Mục | Mã nguồn | Cách chấm điểm hoặc chọn ngoại lai |
| --- | --- | --- |
| 8.2 · Cực trị | [zscore.py](zscore.py) | Chuẩn hóa từng thuộc tính rồi lấy trị tuyệt đối Z-score lớn nhất trong hai trục. |
| 8.2 | [mahalanobis.py](mahalanobis.py) | Đo khoảng cách tới tâm toàn bộ dữ liệu, có xét tương quan giữa hai thuộc tính. |
| 8.2 | [depth.py](depth.py) | FindDepthOutliers bóc từng lớp đỉnh bao lồi. Điểm ở lớp ngoài nhận điểm số cao hơn. |
| 8.3 · Xác suất | [gmm.py](gmm.py) | Khớp hỗn hợp hai Gaussian bằng EM. Điểm có mật độ ước lượng thấp nhận điểm số cao. |
| 8.4 · Phân cụm | [kmeans.py](kmeans.py) | Chia dữ liệu thành hai cụm và đo khoảng cách Euclid từ mỗi điểm tới tâm cụm của nó. |
| 8.4 | [cluster_mahalanobis.py](cluster_mahalanobis.py) | Tính khoảng cách Mahalanobis bằng tâm và hiệp phương sai của từng cụm K-means. |
| 8.5 · Khoảng cách | [knn.py](knn.py) | Dùng khoảng cách đến láng giềng gần thứ 12 làm điểm bất thường. |
| 8.5 | [knn_sample.py](knn_sample.py) | Dùng mẫu để tính cận trên và loại các ứng viên chắc chắn nằm ngoài nhóm đầu của k-NN. |
| 8.5 | [knn_early_stop.py](knn_early_stop.py) | Bổ sung bước dừng sớm khi cận trên giảm xuống dưới ngưỡng trong lúc duyệt láng giềng. |
| 8.5 | [lof.py](lof.py) | Local Outlier Factor so sánh mật độ cục bộ của điểm với mật độ của các láng giềng. |
| 8.5 | [local_mahalanobis.py](local_mahalanobis.py) | Tạo lân cận 20 điểm bằng liên kết đơn rồi tính khoảng cách Mahalanobis theo lân cận đó. |
| 8.6 · Mật độ | [histogram.py](histogram.py) | Chia mặt phẳng thành ô vuông cạnh 1. Ô càng ít điểm, điểm số càng cao. |
| 8.6 | [kde.py](kde.py) | Ước lượng mật độ bằng nhân Gaussian với băng thông 0,5. Khi chấm một điểm, chỉ dùng các điểm còn lại. |
| 8.7 · Lý thuyết thông tin | [codebook.py](codebook.py) | Dùng một bảng mã cho mỗi trục với sai số tối đa 0,45. Điểm số là mức giảm tổng số đại diện cần dùng sau khi bỏ điểm đang xét. |

## Dữ liệu và quy tắc đánh giá

Hàm `dataset()` sinh **242 điểm**. Trong đó, 220 điểm bình thường thuộc hai cụm Gaussian có hướng và độ phân tán khác nhau. Trong 22 ngoại lai, 16 điểm được lấy mẫu đều trên một vùng rộng và 6 điểm tạo thành một cụm nhỏ quanh (0, 3.7). Một số ngoại lai lấy mẫu đều có thể rơi vào vùng của cụm bình thường. Bộ sinh dùng seed 42 để tái tạo cùng tập dữ liệu cho mọi thuật toán.

Mỗi thuật toán nhận hai tọa độ của từng điểm. Chương trình gắn cờ **18 điểm có điểm số cao nhất**, ưu tiên điểm có `id` nhỏ hơn khi đồng hạng. Nhãn thật chỉ dùng ở bước đánh giá. Có thể đổi số điểm được gắn cờ bằng hằng số `BUDGET` trong [demo.py](demo.py).

## Đọc ảnh và bảng kết quả

- **Ảnh SVG** đặt nhãn thật ở bên trái và dự đoán ở giữa. Màu cam biểu thị ngoại lai, màu xanh biểu thị điểm bình thường. Bên phải là các chỉ số đánh giá và đường ROC khi có đủ điểm số. Mã vẽ ảnh nằm trong [chart.py](chart.py).
- **Bảng CSV** lưu mỗi điểm trên một dòng. Dùng `id` để tìm cùng một điểm giữa các thuật toán. Hai cột `x1`, `x2` là tọa độ, `label` là nhãn thật, `score` là điểm bất thường và `flag` là dự đoán. Với `label` và `flag`, giá trị 1 biểu thị ngoại lai.
- **Hai biến thể k-NN cắt tỉa** trả về cùng nhóm 18 điểm như k-NN đầy đủ. Cột `score` để trống ở các điểm ngoài nhóm được trả về. Hai biến thể này chỉ báo cáo kết quả tại ngưỡng đã chọn nên ảnh không có đường ROC.

**Ví dụ với GMM.** Trên tập dữ liệu mặc định, GMM phát hiện đúng 17 ngoại lai (TP), gắn cờ nhầm 1 điểm bình thường (FP), bỏ sót 5 ngoại lai (FN) và nhận diện đúng 219 điểm bình thường (TN). Precision là 17/18 ≈ 0,944, cho biết tỷ lệ ngoại lai thật trong số điểm được gắn cờ. Recall là 17/22 ≈ 0,773, cho biết tỷ lệ ngoại lai đã tìm được. F1 là trung bình điều hòa của hai tỷ lệ này, bằng 0,850. ROC-AUC bằng 0,957, đo khả năng xếp ngoại lai cao hơn điểm bình thường khi xét toàn bộ thứ hạng. [Xem ảnh GMM](output/gmm.svg) · [Xem dự đoán từng điểm](output/gmm.csv)
