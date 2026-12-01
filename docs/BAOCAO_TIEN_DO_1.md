# Báo cáo tiến độ 1 — Nhóm 18, lớp D18CNPM1, Đề 2

Đề tài: phân loại chế độ phụ tải khách hàng công nghiệp (UCI Steel Industry Energy Consumption).
Phạm vi báo cáo: khối B, C, D (mã chấm 2.1 đến 4.1). Mốc nội bộ: 04/12/2026.

> Bản nháp, số liệu tính đến **01/12/2026**. Trước khi nộp: cập nhật cột trạng thái ở mục 1 và các mục 3, 4; xóa khung này.

## 1. Tình trạng theo mã chấm

| Mã | Nội dung | Người chính | Trạng thái 01/12 | Minh chứng |
|---|---|---|---|---|
| 2.1 | Từ điển dữ liệu, thống kê mô tả | Huấn | Chưa có trên kho mã (hạn nội bộ 27/11) | `docs/DATA_DICTIONARY.md` mới có khung |
| 2.2 | Làm sạch, kiểm rò rỉ | Phi | Xong | Bảng b_01, b_02, b_03 |
| 2.3 | Mã hóa, chuẩn hóa, giảm chiều, lưu dữ liệu sạch | Phi, Việt | Xong | `src/data_prep.py`, `src/reduce.py`; bảng b_04, b_05 |
| 3.1 | Biểu đồ phân bố, so sánh nhóm, theo thời gian | Huấn | Chưa có (hạn nội bộ 04/12) | `results/figures/` trống |
| 3.2 | Biểu đồ quan hệ, tương quan, trực quan luật | Huấn, Việt | Chưa có hình | |
| 4.1 | Luật kết hợp, diễn giải ít nhất 5 luật | Việt | Đang soát: đã có mã và diễn giải, chờ bổ sung trước khi gộp | Yêu cầu gộp số 7 trên kho mã |

## 2. Khối B: dữ liệu và tiền xử lý

Dữ liệu có 35.040 bản ghi cách nhau 15 phút trong năm 2018.

**Chất lượng dữ liệu** [b_01, b_02]. Không có giá trị thiếu, dòng trùng lặp hay giá trị vô lý, nên không dòng nào bị loại. Ngoại lai theo quy tắc 1,5 lần khoảng tứ phân vị tập trung ở hệ số công suất sớm (8.327 giá trị) và công suất phản kháng sớm (7.759). Ngoại lai chỉ được đánh dấu, không xóa, vì phụ tải lớn là chế độ cực đại có thật.

**Kiểm rò rỉ thông tin** [b_03].

| Kiểm tra | Kết quả | Quyết định |
|---|---|---|
| Tương quan `Usage_kWh` và CO2 | 0,988 | Loại CO2 khỏi đặc trưng |
| Đoán `Load_Type` chỉ từ `Usage_kWh` (tập kiểm tra) | accuracy 0,648 | Không suy ra trực tiếp; phân lớp vẫn không dùng `Usage_kWh` |
| `Usage_kWh` so với công thức từ công suất phản kháng và hệ số công suất trễ | tương quan 0,9999994 | Hồi quy báo thêm bản bỏ các cột công suất phản kháng và hệ số công suất |

**Đặc trưng.** Tách giờ và tháng; mã hóa one-hot loại ngày và thứ trong tuần; được 14 cột đầu vào. Chuẩn hóa nằm trong mô hình, chỉ khớp trên tập huấn luyện. Chia tập theo thời gian: 28.032 dòng đầu để huấn luyện, 7.008 dòng cuối để kiểm tra. Dữ liệu sạch lưu ở tệp riêng.

**Giảm chiều và xếp hạng thuộc tính.** PCA khớp trên tập huấn luyện giữ 9 thành phần, giải thích 97,5% phương sai [b_04]. Theo thông tin tương hỗ [b_05], ba thuộc tính đứng đầu với `Load_Type` là `NSM`, hệ số công suất trễ và công suất phản kháng trễ; với `Usage_kWh` là hệ số công suất trễ, công suất phản kháng trễ và `NSM`.

**Tỉ lệ chế độ phụ tải theo khung giờ** (cả năm) [b_06]:

| Khung giờ | Light | Medium | Maximum |
|---|---|---|---|
| 00–06h | 100,0% | 0,0% | 0,0% |
| 06–12h | 62,0% | 13,8% | 24,2% |
| 12–18h | 17,0% | 38,3% | 44,7% |
| 18–24h | 27,4% | 58,5% | 14,1% |

Tỉ lệ trung bình cả năm che một khác biệt theo giai đoạn [b_08]: từ tháng 3 đến tháng 10, chế độ cực đại chiếm 52,6% đến 66,3% buổi chiều và không xuất hiện buổi tối; từ tháng 11 đến tháng 2, nó chiếm 36,8% đến 48,8% buổi tối và chỉ 11,3% đến 15,0% buổi chiều. Khối B và D cần lưu ý điều này vì tập kiểm tra rơi chủ yếu vào tháng 11 và 12.

## 3. Khối C: trực quan hóa

Chưa có hình. Kế hoạch (task T004): phân bố `Usage_kWh` theo `Load_Type`; heatmap giờ × thứ; tán xạ công suất phản kháng và điện năng; ma trận tương quan. Mỗi hình có tiêu đề, nhãn trục, đơn vị và một nhận xét.

## 4. Khối D: luật kết hợp và tương quan

Đã cài đặt phần rời rạc hóa (khung giờ, mức tiêu thụ, mức hệ số công suất trễ, loại ngày), Apriori lọc luật có vế phải là `Load_Type`, và bảng tương quan Pearson, Spearman. Phần này đang được soát trước khi gộp vào nhánh chính. Số liệu luật sẽ đưa vào báo cáo sau khi mã sinh ra bảng trong `results/tables/`.

## 5. Phần đã làm trước kế hoạch (khối E, G)

Đã huấn luyện ba mô hình phân lớp và hai mô hình hồi quy, có kiểm định chéo và chỉnh tham số. Trên tập kiểm tra, mô hình phân lớp tốt nhất (cây quyết định) đạt accuracy 0,746 và F1 macro 0,657, so với mốc đoán lớp đa số 0,529 (accuracy). Phân tích lỗi cho thấy nhầm lẫn giữa Medium và Maximum gắn với việc lịch phụ tải đổi theo giai đoạn. Chi tiết trình bày ở báo cáo tiến độ 2.

## 6. Khó khăn và rủi ro

| Vấn đề | Ảnh hưởng | Cách xử lý |
|---|---|---|
| Khối C và từ điển dữ liệu chưa có | Thiếu mã chấm 2.1, 3.1, 3.2 trong tiến độ 1 | [Điền sau khi thống nhất với người phụ trách] |
| Lịch phụ tải đổi theo giai đoạn | Luật và mô hình học từ phần đầu năm yếu đi ở cuối năm | Nêu rõ trong báo cáo, đánh giá theo từng giai đoạn |
| Ngày giao đề và hạn nộp chính thức chưa rõ | Lịch đang do nhóm tự đặt | Hỏi giảng viên |

## 7. Kế hoạch đến 11/12/2026

| Việc | Người |
|---|---|
| Hoàn tất khối C và từ điển dữ liệu | Huấn |
| Gộp khối D, phân cụm k-means, so sánh có và không giảm chiều | Việt |
| Chốt mục 4.4, sinh bảng khối D từ `run_all.py` | Phi |
| Làm notebook kèm báo cáo tiến độ (**chưa có**) | [Chưa phân công] |
