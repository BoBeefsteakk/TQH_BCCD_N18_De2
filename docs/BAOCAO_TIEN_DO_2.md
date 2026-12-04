# Báo cáo tiến độ 2 — Nhóm 18, lớp D18CNPM1, Đề 2

Đề tài: phân loại chế độ phụ tải khách hàng công nghiệp (UCI Steel Industry Energy Consumption).
Phạm vi: khối E, F, G (mã chấm 4.2 đến 5.3). Mốc nội bộ: 18/12/2026. Số liệu lấy từ `results/tables/` (tên bảng trong ngoặc vuông) do `python run_all.py` sinh ra.

> Bản chuẩn bị trước, số liệu tính đến **04/12/2026**. Phần đánh dấu **[chờ …]** điền khi task tương ứng xong. Trước khi dùng: cập nhật mục 1, điền các phần chờ, xóa khung này.

## 1. Tình trạng theo mã chấm

| Mã | Nội dung | Người chính | Trạng thái 04/12 | Minh chứng |
|---|---|---|---|---|
| 4.2 | Phân lớp ít nhất 3 mô hình, hồi quy, kiểm định chéo | Phi | Xong | e_01, e_02, g_01, g_03, g_04 (T007) |
| 4.2 | So sánh có và không giảm chiều | Việt | Chưa làm (hạn 11/12) | T010 |
| 4.3 | Phân cụm k-means, chọn k, đối chiếu với `Load_Type` | Việt | Chưa làm (hạn 11/12) | T008 |
| 4.4 | Chia tập theo thời gian, tránh rò rỉ, chỉnh tham số | Phi | Xong | b_03, e_03, g_13 |
| 3.3 | Hình kết quả mô hình (ma trận nhầm lẫn, độ quan trọng, cụm) | Huấn | Chưa làm (hạn 18/12) | T009 |
| 5.1 | Bảng ca kiểm thử (Phụ lục D) | Huấn | Chưa làm (hạn 18/12) | T009 |
| 5.2 | Độ đo và bảng so sánh mô hình | Phi | Xong | g_01, g_03, g_04 |
| 5.3 | Phân tích lỗi, thử điều chỉnh, trả lời câu hỏi | Phi | Xong | g_02, g_05, g_09 đến g_13 |

## 2. Khối E: phân lớp và hồi quy

**Chia tập và chọn tham số.** Tập huấn luyện là 28.032 dòng đầu (đến 19/10/2018), tập kiểm tra là 7.008 dòng cuối. Tham số chọn bằng tìm kiếm lưới, kiểm định chéo 5 lần trên tập huấn luyện, độ đo chính là F1 macro (phân lớp) và RMSE (hồi quy) [e_01, e_02, e_03].

**Phân lớp `Load_Type`** (tập kiểm tra) [g_01, e_01]:

| Mô hình | Tham số chọn | F1 macro kiểm định chéo | Accuracy | F1 macro | F1 Light | F1 Medium | F1 Maximum |
|---|---|---|---|---|---|---|---|
| Cây quyết định | độ sâu 10 | 0,867 | 0,746 | 0,657 | 0,963 | 0,559 | 0,450 |
| k láng giềng | 11 láng giềng | 0,809 | 0,732 | 0,647 | 0,935 | 0,546 | 0,459 |
| Hồi quy logistic | C = 0,1 | 0,728 | 0,684 | 0,602 | 0,904 | 0,474 | 0,427 |

Mốc đoán lớp đa số có accuracy 0,529. Cây quyết định tốt nhất ở mọi độ đo tổng.

**Hồi quy `Usage_kWh`** (tập kiểm tra, kWh) [g_03, g_04]:

| Đầu vào | Mô hình | MAE | RMSE | R² |
|---|---|---|---|---|
| Đủ cột | Cây hồi quy | 0,46 | 1,04 | 0,999 |
| Đủ cột | Hồi quy tuyến tính | 6,88 | 9,33 | 0,912 |
| Bỏ 4 cột công suất phản kháng và hệ số công suất | Cây hồi quy | 10,48 | 18,17 | 0,665 |
| Bỏ 4 cột đó | Hồi quy tuyến tính | 23,78 | 29,37 | 0,123 |

Bản đủ cột đạt R² gần 1 vì `Usage_kWh` trùng một công thức của công suất phản kháng và hệ số công suất. Năng lực dự báo thật là bản bỏ cột: cây hồi quy giảm RMSE từ 31,49 kWh (đoán bằng trung bình) xuống 18,17 kWh. Khi đó `NSM` (0,77) và loại ngày (0,21) là thuộc tính quan trọng nhất [g_08].

**So sánh có và không giảm chiều** [chờ T010, Việt]: huấn luyện lại các mô hình trên 9 thành phần PCA (giữ 97,5% phương sai [b_04]), cùng tập chia và độ đo.

## 3. Khối F: phân cụm

[chờ T008, Việt]: k-means trên đặc trưng số đã chuẩn hóa; chọn k bằng khuỷu tay và silhouette, thử k từ 2 đến 10; đối chiếu cụm với `Load_Type`. Nên kiểm thêm xem cụm có tách được hai kiểu lịch phụ tải theo mùa ở mục 4 hay không.

## 4. Khối G: đánh giá và phân tích lỗi

**Cặp lớp nhầm nhiều nhất** (cây quyết định) [g_02]: 775 mẫu Medium bị đoán thành Maximum (41,0% lớp Medium) và 733 mẫu Maximum bị đoán thành Medium (51,8% lớp Maximum). Lớp Light hầu như không bị nhầm.

**Lỗi theo thời gian** [g_05, g_06, g_10]. Từ 0h đến 11h gần như không sai; lỗi tập trung từ 13h đến 19h (độ chính xác 24% đến 46%). Ngày thường 72,5%, cuối tuần 79,5%. Trên tập kiểm tra, 12 ngày cuối tháng 10 đúng 98,7%, nhưng tháng 11 và 12 chỉ 69% đến 71%.

**Nguyên nhân: lịch phụ tải đổi theo giai đoạn** [b_08, g_11, g_12, g_13]. Từ tháng 3 đến tháng 10, chế độ cực đại rơi vào buổi chiều; từ tháng 11 đến tháng 2, nó chuyển sang buổi tối. Tập huấn luyện chủ yếu là kiểu thứ nhất, tập kiểm tra chủ yếu là kiểu thứ hai. Ba kết quả cùng chỉ về nguyên nhân này:

| Bằng chứng | Kết quả |
|---|---|
| Điểm từng fold kiểm định chéo | Fold chứa tháng 1, 2: F1 macro 0,593; bốn fold còn lại 0,914 đến 0,950 |
| Khung 18–24h, tập kiểm tra | Maximum thật 36,4%, mô hình chỉ đoán 0,7% |
| Vị trí lỗi trên tập kiểm tra | 771 trong 775 lỗi Medium → Maximum ở 12–18h; 598 trong 733 lỗi Maximum → Medium ở 18–24h |

Luật kết hợp cho cùng kết luận: các luật dẫn tới Maximum và Medium tìm trên tập huấn luyện đều yếu đi trên tập kiểm tra [d_03].

**Điều chỉnh đã thử** (cây quyết định) [g_09]:

| Biến thể | F1 macro kiểm định chéo | F1 macro kiểm tra | Accuracy kiểm tra |
|---|---|---|---|
| Gốc | 0,867 | 0,657 | 0,746 |
| Trọng số lớp cân bằng | 0,883 | 0,644 | 0,728 |
| Đặc trưng trễ (1 giờ gần nhất) | 0,862 | 0,656 | 0,748 |
| Cả hai | 0,889 | 0,653 | 0,741 |

Không điều chỉnh nào cải thiện trên tập kiểm tra, phù hợp với nguyên nhân đổi lịch theo giai đoạn. Hướng đề xuất chưa thử: đặc trưng cho biết giai đoạn trong năm, Random Forest, đánh giá trên nhiều đoạn thời gian.

**Bảng ca kiểm thử (Phụ lục D)** [chờ T009, Huấn].

## 5. Trả lời các câu hỏi phân tích (bản sơ bộ)

1. **Chế độ phụ tải theo khung giờ và ngày:** 0h đến 6h luôn là chế độ nhẹ; chế độ cực đại tập trung buổi chiều từ tháng 3 đến tháng 10 và buổi tối từ tháng 11 đến tháng 2; Chủ nhật 80,9% là chế độ nhẹ [b_06, b_07, b_08].
2. **Mô hình nhận biết chính xác đến đâu:** cây quyết định đạt accuracy 0,746, F1 macro 0,657 trên cuối năm; nhận biết tốt chế độ nhẹ (F1 0,963), kém ở trung bình và cực đại do lịch đổi theo giai đoạn.
3. **Thuộc tính ảnh hưởng nhiều nhất đến điện năng:** khi có đủ cột là công suất phản kháng và hệ số công suất (quan hệ vật lý); khi bỏ hai đại lượng đó là thời điểm trong ngày `NSM` và loại ngày [g_08, b_05].

## 6. Khó khăn và rủi ro

| Vấn đề | Ảnh hưởng | Cách xử lý |
|---|---|---|
| Lịch phụ tải đổi theo giai đoạn | Điểm tập kiểm tra thấp hơn kiểm định chéo nhiều | Đã phân tích và nêu rõ; đề xuất hướng cải thiện |
| [chờ: tiến độ T008, T009, T010] | | |

## 7. Kế hoạch đến hết tháng 12

| Việc | Người | Hạn |
|---|---|---|
| Chương 6 kết luận (T012) | Việt | 23/12 |
| Dàn ý slide và kịch bản demo (T013) | Việt | 30/12 |
| Danh mục hình, bảng, tài liệu tham khảo, định dạng (T014) | Huấn | 31/12 |
| Ghép bản nháp toàn báo cáo; mọi người viết xong phần mình | Cả nhóm | 28/12 |
