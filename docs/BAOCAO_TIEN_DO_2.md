# Báo cáo tiến độ 2 — Nhóm 18, lớp D18CNPM1, Đề 2

Đề tài: phân loại chế độ phụ tải khách hàng công nghiệp (UCI Steel Industry Energy Consumption).
Phạm vi: khối E, F, G (mã chấm 4.2 đến 5.3). Mốc nội bộ: 18/12/2026. Số liệu lấy từ `results/tables/` (tên bảng trong ngoặc vuông) do `python run_all.py` sinh ra.

Tình trạng tính đến **16/12/2026**: 16 trong 18 task của nhóm đã xong; còn làm slide thật và ghép báo cáo (mục 7). Các phần báo cáo đã có bản nháp riêng, chưa ghép thành một tài liệu.

## 1. Tình trạng theo mã chấm

| Mã | Nội dung | Người chính | Trạng thái 16/12 | Minh chứng |
|---|---|---|---|---|
| 4.2 | Phân lớp ít nhất 3 mô hình, hồi quy, kiểm định chéo | Phi | Xong | e_01, e_02, g_01, g_03, g_04 (T007) |
| 4.2 | So sánh có và không giảm chiều | Việt | Xong | e_04 (T010) |
| 4.3 | Phân cụm k-means, chọn k, đối chiếu với `Load_Type` | Việt | Xong | f_01 đến f_06 (T008) |
| 4.4 | Chia tập theo thời gian, tránh rò rỉ, chỉnh tham số | Phi | Xong | b_03, e_03, g_13 |
| 3.3 | Hình kết quả mô hình (ma trận nhầm lẫn, độ quan trọng, cụm) | Huấn | Xong (có hình chọn số cụm) | c_07 đến c_12 (T009, T008) |
| 5.1 | Bảng ca kiểm thử (Phụ lục D) | Huấn | Xong | `docs/TESTCASES.md` (T009) |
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

**So sánh có và không giảm chiều** (T010) [e_04, b_04]. Huấn luyện lại các mô hình trên 9 thành phần PCA (giữ 97,5% phương sai, thay cho 14 cột), cùng tập chia, lưới tham số và độ đo; PCA khớp chỉ trên tập huấn luyện. Kết quả trên tập kiểm tra:

| Bài toán | Mô hình | Độ đo | 14 cột | 9 thành phần PCA |
|---|---|---|---|---|
| Phân lớp | Cây quyết định | F1 macro | 0,657 | 0,618 |
| Phân lớp | k láng giềng | F1 macro | 0,647 | 0,647 |
| Phân lớp | Hồi quy logistic | F1 macro | 0,602 | 0,586 |
| Hồi quy | Cây hồi quy | RMSE (kWh) | 1,04 | 4,92 |
| Hồi quy | Hồi quy tuyến tính | RMSE (kWh) | 9,33 | 8,96 |

Giảm chiều không cải thiện kết quả ở mô hình nào trừ hồi quy tuyến tính (RMSE giảm 0,37 kWh, R² tăng từ 0,912 lên 0,918); cây quyết định và cây hồi quy kém đi rõ nhất, k láng giềng không đổi. Nhóm giữ bản không giảm chiều. Giới hạn: PCA được khớp một lần trên toàn bộ tập huấn luyện trước khi chia fold, nên điểm kiểm định chéo của bản PCA hơi lạc quan (k láng giềng tăng từ 0,809 lên 0,823); kết luận dựa vào tập kiểm tra, không bị ảnh hưởng.

## 3. Khối F: phân cụm

**Phân cụm các mốc 15 phút** (T008) [f_01 đến f_03]. K-means (khởi tạo ngẫu nhiên cố định, 10 lần) trên 5 cột số đã chuẩn hóa bằng thống kê của tập huấn luyện, thử k từ 2 đến 10. Quy tắc chọn k: silhouette lớn nhất, đạt ở k = 5 (0,544; k = 3 và k = 4 là 0,533 và 0,524). Quán tính giảm mạnh đến k = 3 rồi chậm lại, nên khuỷu tay ở khoảng k = 3; nhóm dùng silhouette vì điểm gãy phải nhìn bằng mắt.

| Cụm | Số mốc | Lớp chiếm nhiều nhất | Tỉ lệ |
|---|---|---|---|
| 1 (ban đêm, NSM trung bình khoảng 4 giờ sáng) | 9.352 | Light | 100,0% |
| 4 (khoảng 23 giờ) | 1.570 | Light | 58,2% |
| 3 (ban ngày, công suất phản kháng trễ trung bình 40,2 kVarh) | 6.331 | Maximum | 51,7% |
| 2 | 5.379 | Medium | 51,1% |
| 0 | 5.400 | Medium | 48,2% |

Cụm ban đêm tách riêng được Light, nhưng Medium và Maximum không tách được: các cụm còn lại đều không thuần (cụm 2 lẫn Light và Medium, Maximum chỉ 201 mốc; cụm 4 nghiêng Light). Chỗ không tách được này trùng với chỗ mô hình phân lớp nhầm nhiều nhất [g_02].

**Phân cụm theo ngày** [f_04 đến f_06]. Mỗi ngày thường của tập huấn luyện (210 ngày) là một hồ sơ 96 giá trị `Usage_kWh`; bỏ cuối tuần vì khác biệt ngày thường và cuối tuần đã rõ [b_07]. Silhouette thấp (cao nhất 0,287 ở k = 3) nên cấu trúc cụm yếu. Ba cụm gồm 127, 69 và 14 ngày. Cụm 69 ngày có tiêu thụ cao hơn: gồm 32 trong 43 ngày thường của tháng 1 và 2, nhưng cũng có 37 ngày từ tháng 3 đến tháng 10. Cụm 127 ngày chủ yếu là tháng 3 đến tháng 10; cụm 14 ngày tiêu thụ rất thấp (có thể là ngày nghỉ hoặc dừng máy, chưa kiểm tra). Hai cụm lớn có cùng hình dạng theo giờ (đỉnh quanh 9 đến 11 giờ và 14 đến 16 giờ), chỉ khác mức, rõ nhất ban đêm: 0 giờ trung bình 18,3 kWh ở cụm cao so với 4,5 kWh ở cụm còn lại.

Vì vậy phân cụm theo điện năng không tách được hai kiểu lịch ở mục 4: giờ cao điểm của điện năng không dời sang buổi tối, trong khi nhãn Maximum thì dời [b_08]. Cách gán nhãn `Load_Type` không được mô tả nên nguyên nhân của chỗ lệch này là **UNKNOWN**.

## 4. Khối G: đánh giá và phân tích lỗi

**Cặp lớp nhầm nhiều nhất** (cây quyết định) [g_02]: 775 mẫu Medium bị đoán thành Maximum (41,0% lớp Medium) và 733 mẫu Maximum bị đoán thành Medium (51,8% lớp Maximum). Lớp Light hầu như không bị nhầm.

**Lỗi theo thời gian** [g_05, g_06, g_10]. Từ 0h đến 11h gần như không sai; lỗi tập trung từ 13h đến 19h (độ chính xác 24% đến 46%). Ngày thường 72,5%, cuối tuần 79,5%. Trên tập kiểm tra, 12 ngày cuối tháng 10 đúng 98,7%, nhưng tháng 11 và 12 chỉ 69% đến 71%.

**Lỗi trùng với giai đoạn lịch phụ tải đổi** [b_08, g_11, g_12, g_13]. Từ tháng 3 đến tháng 10, chế độ cực đại rơi vào buổi chiều; từ tháng 11 đến tháng 2, nó chuyển sang buổi tối. Tập huấn luyện chủ yếu là kiểu thứ nhất, tập kiểm tra chủ yếu là kiểu thứ hai. Ba kết quả cùng cho thấy điều này; nhóm chưa kiểm trực tiếp nguyên nhân:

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

Không điều chỉnh nào cải thiện trên tập kiểm tra, lỗi vẫn tập trung ở các khung giờ đổi lịch. Hướng đề xuất chưa thử: đặc trưng cho biết giai đoạn trong năm, Random Forest, đánh giá trên nhiều đoạn thời gian.

**Bảng ca kiểm thử (Phụ lục D)** (T009) [`docs/TESTCASES.md`]. Có 12 ca (KT01 đến KT12), mỗi ca ghi mục tiêu, dữ liệu, kết quả mong đợi, kết quả thực tế lấy từ `results/tables/` và nhận xét. Chín ca đạt; ba ca chưa đạt (KT05 nhận diện lớp Maximum, KT06 độ ổn định theo giai đoạn, KT07 thử điều chỉnh) đều trùng với giai đoạn lịch phụ tải đổi ở trên. Một số ngưỡng mong đợi nằm sát kết quả (KT03 đặt F1 macro từ 0,60, hồi quy logistic đạt 0,602).

**Hình kết quả mô hình** (T009) [g_15, g_07, g_08]. Ma trận nhầm lẫn của ba mô hình (c_07 đến c_09) và độ quan trọng thuộc tính của cây phân lớp, cây hồi quy bỏ cột vật lý (c_10, c_11). Hình c_12 (do Phi thêm) vẽ đường khuỷu tay và silhouette của phân cụm mốc 15 phút từ f_01. Cùng với sáu hình khám phá c_01 đến c_06 và hình c_13 trực quan 52 luật kết hợp [d_01], khối C có 13 hình.

## 5. Trả lời các câu hỏi phân tích (bản sơ bộ)

1. **Chế độ phụ tải theo khung giờ và ngày:** 0h đến 6h luôn là chế độ nhẹ; chế độ cực đại tập trung buổi chiều từ tháng 3 đến tháng 10 và buổi tối từ tháng 11 đến tháng 2; Chủ nhật 80,9% là chế độ nhẹ [b_06, b_07, b_08].
2. **Mô hình nhận biết chính xác đến đâu:** cây quyết định đạt accuracy 0,746, F1 macro 0,657 trên cuối năm; nhận biết tốt chế độ nhẹ (F1 0,963), kém ở trung bình và cực đại, lỗi trùng với giai đoạn lịch đổi.
3. **Thuộc tính ảnh hưởng nhiều nhất đến điện năng:** khi có đủ cột là công suất phản kháng và hệ số công suất (quan hệ vật lý); khi bỏ hai đại lượng đó là thời điểm trong ngày `NSM` và loại ngày [g_08, b_05].

## 6. Khó khăn và rủi ro

| Vấn đề | Ảnh hưởng | Cách xử lý |
|---|---|---|
| Lịch phụ tải đổi theo giai đoạn | Điểm tập kiểm tra thấp hơn kiểm định chéo nhiều | Đã phân tích và nêu rõ; đề xuất hướng cải thiện |
| Phân cụm theo ngày có cấu trúc yếu (silhouette 0,287) | Không dùng cụm để chứng minh hai kiểu lịch theo mùa | Chỉ nêu là không tách được, không suy diễn thêm |
| Bản nháp toàn báo cáo chưa ghép (mốc M4, 18/12) | Chưa biết số trang thật; ước tính có thể vượt giới hạn 20–30 trang | Ghép thử sớm (T018), đếm trang từng chương rồi cắt |
| Ngưỡng mong đợi của một số ca kiểm thử đặt sát kết quả | Dễ bị hỏi khi vấn đáp | Chuẩn bị trả lời: ngưỡng lấy từ mục tiêu thực tế của điều độ, ca chưa đạt vẫn ghi rõ |

## 7. Kế hoạch còn lại

| Việc | Người | Hạn |
|---|---|---|
| Làm slide thật 10–12 trang và tập demo (T017) | Việt | 23/12 (có thể lùi đến 30/12) |
| Ghép báo cáo hoàn chỉnh, đếm trang, đối chiếu số liệu (T018) | Huấn | 28/12 (có thể lùi đến 31/12) |
| Phụ lục, bảng tự đánh giá đóng góp, duyệt báo cáo | Phi, cả nhóm xác nhận | 04/01/2027 |
| Chạy lại từ dữ liệu gốc và nộp tệp nén (hạn nội bộ) | Phi | 05/01/2027 |
