# Báo cáo tiến độ 1 — Nhóm 18, lớp D18CNPM1, Đề 2

Đề tài: phân loại chế độ phụ tải khách hàng công nghiệp (UCI Steel Industry Energy Consumption).
Phạm vi: khối B, C, D (mã chấm 2.1 đến 4.1). Mốc nội bộ: 04/12/2026. Số liệu tính đến 04/12/2026, lấy từ `results/tables/` (tên bảng trong ngoặc vuông) do `python run_all.py` sinh ra.

## 1. Tình trạng theo mã chấm

| Mã | Nội dung | Người chính | Trạng thái 04/12 | Minh chứng |
|---|---|---|---|---|
| 2.1 | Từ điển dữ liệu, thống kê mô tả, phân loại thuộc tính | Huấn | Xong | `docs/DATA_DICTIONARY.md` (T003) |
| 2.2 | Làm sạch, kiểm rò rỉ | Phi | Xong | b_01, b_02, b_03 (T002) |
| 2.3 | Mã hóa, chuẩn hóa, giảm chiều, lưu dữ liệu sạch | Phi, Việt | Xong | `data/clean/steel_clean.csv`; b_04, b_05 (T002, T006) |
| 3.1 | Biểu đồ phân bố, so sánh nhóm, theo thời gian | Huấn | **Đang làm, trễ hạn** | T004, chưa có hình trong `results/figures/` |
| 3.2 | Biểu đồ quan hệ, tương quan, trực quan luật | Huấn, Việt | **Đang làm, trễ hạn** | T004; số liệu tương quan và luật đã có (d_01 đến d_03) |
| 4.1 | Luật kết hợp, diễn giải ít nhất 5 luật, tương quan | Việt | Xong | `src/assoc.py`; d_01, d_02, d_03 (T005) |
| 1.1 | Quy trình CRISP-DM và thiết kế sơ bộ (Chương 3) | Việt | Xong (bản nháp) | `docs/BAOCAO_NHAP_VIET.md` (T011) |

Tổng: 7 trên 14 task đã xong. Có 63 kiểm thử tự động, tất cả đạt.

## 2. Khối B: dữ liệu và tiền xử lý

**Từ điển và thống kê mô tả** (T003). Dữ liệu có 35.040 bản ghi 15 phút của năm 2018, 11 cột: 1 cột thời gian, 7 cột số, 3 cột phân loại. Điện năng `Usage_kWh` lệch phải mạnh: trung bình 27,39 kWh nhưng trung vị chỉ 4,57 kWh, nghĩa là phần lớn thời gian nhà máy chạy tải nền thấp. Công suất phản kháng sớm bằng 0 ở 67,4% số bản ghi. Ba lớp `Load_Type`: Light 51,6%, Medium 27,7%, Maximum 20,8%.

**Chất lượng dữ liệu** [b_01, b_02]. Không có giá trị thiếu, dòng trùng lặp hay giá trị vô lý, nên không dòng nào bị loại. 27,2% số dòng có ít nhất một cột ngoại lai theo quy tắc 1,5 lần khoảng tứ phân vị, tập trung ở hệ số công suất sớm (8.327 giá trị) và công suất phản kháng sớm (7.759). Ngoại lai chỉ được đánh dấu, không xóa, vì phụ tải lớn là chế độ cực đại có thật.

**Kiểm rò rỉ thông tin** [b_03].

| Kiểm tra | Kết quả | Quyết định |
|---|---|---|
| Tương quan `Usage_kWh` và CO2 | 0,988 | Loại CO2 khỏi đặc trưng |
| Đoán `Load_Type` chỉ từ `Usage_kWh` (tập kiểm tra) | accuracy 0,648 | Không suy ra trực tiếp; phân lớp vẫn không dùng `Usage_kWh` |
| `Usage_kWh` so với công thức từ công suất phản kháng và hệ số công suất trễ | tương quan 0,9999994 | Hồi quy báo thêm bản bỏ các cột công suất phản kháng và hệ số công suất |

**Đặc trưng.** Tách giờ và tháng từ chuỗi ngày (chỉ dùng cho mô tả và luật, không đưa vào mô hình); mã hóa one-hot loại ngày và thứ trong tuần; được 14 cột đầu vào. Chuẩn hóa nằm trong mô hình, chỉ khớp trên tập huấn luyện. Chia tập theo thời gian: 28.032 dòng đầu (đến 19/10/2018) để huấn luyện, 7.008 dòng cuối để kiểm tra.

**Giảm chiều và xếp hạng thuộc tính** (T006). PCA khớp trên tập huấn luyện giữ 9 thành phần, giải thích 97,5% phương sai [b_04]. Theo thông tin tương hỗ [b_05], ba thuộc tính đứng đầu với `Load_Type` là `NSM`, hệ số công suất trễ và công suất phản kháng trễ.

**Tỉ lệ chế độ phụ tải theo khung giờ** (cả năm) [b_06]:

| Khung giờ | Light | Medium | Maximum |
|---|---|---|---|
| 00–06h | 100,0% | 0,0% | 0,0% |
| 06–12h | 62,0% | 13,8% | 24,2% |
| 12–18h | 17,0% | 38,3% | 44,7% |
| 18–24h | 27,4% | 58,5% | 14,1% |

Tỉ lệ cả năm che một khác biệt theo giai đoạn [b_08]: từ tháng 3 đến tháng 10, chế độ cực đại chiếm 52,6% đến 66,3% buổi chiều và không xuất hiện buổi tối; từ tháng 11 đến tháng 2, nó chiếm 36,8% đến 48,8% buổi tối và chỉ 11,3% đến 15,0% buổi chiều.

## 3. Khối D: luật kết hợp và tương quan

**Cách làm** (T005). Mỗi mốc 15 phút là một giao dịch gồm khung giờ (4 mức), mức tiêu thụ và mức hệ số công suất trễ (3 mức theo tam phân vị của tập huấn luyện), loại ngày và nhãn `Load_Type`. Chạy Apriori trên tập huấn luyện, chỉ giữ luật có vế phải là `Load_Type`, với support ít nhất 0,05, confidence ít nhất 0,6, lift ít nhất 1. Được 52 luật [d_01]: 34 luật dẫn tới Light, 12 tới Medium, 6 tới Maximum.

**Luật tiêu biểu**, kèm kiểm lại trên tập kiểm tra bằng ngưỡng của tập huấn luyện [d_03]:

| Luật | Confidence (huấn luyện → kiểm tra) | Lift (huấn luyện → kiểm tra) |
|---|---|---|
| 00–06h → Light | 1,000 → 1,000 | 1,95 → 1,89 |
| 12–18h và tiêu thụ cao → Maximum | 0,746 → 0,279 | 3,57 → 1,38 |
| 12–18h và hệ số công suất trễ trung bình → Maximum | 0,779 → 0,290 | 3,73 → 1,44 |
| 18–24h → Medium | 0,646 → 0,344 | 2,32 → 1,28 |
| Hệ số công suất trễ cao, tiêu thụ vừa, ngày thường → Medium | 0,860 → 0,658 | 3,09 → 2,44 |
| Cuối tuần → Light | 0,680 → 0,735 | 1,33 → 1,39 |

Nhận xét. Ban đêm nhà máy luôn ở chế độ nhẹ, đúng ở cả hai tập. Các luật về chế độ cực đại và trung bình đúng mạnh trên giai đoạn huấn luyện nhưng yếu đi ở cuối năm: cả 6 luật dẫn tới Maximum và 10 trong 12 luật dẫn tới Medium có confidence dưới 0,6 trên tập kiểm tra, còn 34 luật dẫn tới Light đều giữ được. Nguyên nhân là lịch cực đại đổi theo mùa như ở mục 2. Cuối tuần nghiêng về chế độ nhẹ, nhưng yếu hơn tác động của khung giờ (lift 1,33).

**Tương quan** [d_02]. Ba cặp tương quan mạnh nhất: `NSM` và giờ (0,999; đã bỏ giờ khỏi mô hình), `Usage_kWh` và CO2 (0,987; đã loại CO2), công suất phản kháng sớm và hệ số công suất sớm (−0,939). Cặp thứ ba đang được cân nhắc giữ hay bỏ một cột.

## 4. Khối C: trực quan hóa

Chưa có hình. T004 (hạn nội bộ 04/12) đang trễ. Bốn hình cần có: phân bố `Usage_kWh` theo `Load_Type`; heatmap giờ × thứ; tán xạ công suất phản kháng và điện năng; ma trận tương quan. Mỗi hình có tiêu đề, nhãn trục, đơn vị và một nhận xét. Số liệu cho các hình đã có sẵn trong các bảng ở mục 2 và 3. Hạn mới: [Phi điền sau khi thống nhất với người phụ trách].

## 5. Phần đã làm trước kế hoạch (khối E, G)

Đã huấn luyện ba mô hình phân lớp và hai mô hình hồi quy, có kiểm định chéo và chỉnh tham số. Trên tập kiểm tra, mô hình phân lớp tốt nhất (cây quyết định) đạt accuracy 0,746 và F1 macro 0,657, so với mốc đoán lớp đa số có accuracy 0,529. Phân tích lỗi cho thấy nhầm lẫn giữa Medium và Maximum gắn với việc lịch phụ tải đổi theo giai đoạn. Chi tiết trình bày ở báo cáo tiến độ 2.

## 6. Khó khăn và rủi ro

| Vấn đề | Ảnh hưởng | Cách xử lý |
|---|---|---|
| Khối C chưa có hình | Thiếu mã chấm 3.1, 3.2 trong tiến độ 1; chậm T014 | Đặt hạn mới, theo dõi hằng ngày |
| Lịch phụ tải đổi theo giai đoạn | Luật và mô hình học từ phần đầu năm yếu đi ở cuối năm | Nêu rõ trong báo cáo, đánh giá theo từng giai đoạn |
| Ngày giao đề và hạn nộp chính thức chưa rõ | Lịch đang do nhóm tự đặt | Hỏi giảng viên |

## 7. Kế hoạch đến 11/12/2026

| Việc | Người |
|---|---|
| Hoàn tất khối C (T004) | Huấn |
| Phân cụm k-means (T008); so sánh có và không giảm chiều (T010) | Việt |
| Chốt mục 4.4; nối bảng T010 vào `run_all.py`; bảng thống kê mô tả `b_09` | Phi |
| Notebook kèm báo cáo tiến độ: **chưa có** | [Phi phân công] |
