# Dàn ý slide và kịch bản demo (T013, T017, Việt)

Bản slide thật 12 trang đặt tại `slides/D18CNPM1_Nhom18_De2_Slide.pptx`; file này là dàn ý, phân công thời lượng và kịch bản demo của cả nhóm. Trình bày 10 phút, vấn đáp 5–10 phút (theo đề). Mọi số lấy từ `results/tables/` (tên bảng trong ngoặc vuông), hình từ `results/figures/`. Hình ghi theo tên tệp; số hình (Hình 4.x) lấy theo danh mục hình ở `docs/BAOCAO_DINH_DANG.md` khi ghép báo cáo.

Trạng thái (07/12/2026): đã sửa theo góp ý của Phi (slide 9 chuyển cho Phi, Huấn nói ca kiểm thử ở slide 12, demo sao lưu bảng bằng đổi tên thư mục, câu vấn đáp về PCA ghi là nhận định chưa kiểm).

Cập nhật 13/12/2026: T009 xong, đã điền tên tệp hình cho slide 7, 9, 10 và ý về bảng ca kiểm thử ở slide 12 và mục 4.

Cập nhật 17/12/2026 (T017, bản đầu): đã tạo slide thật 12 trang tại `slides/D18CNPM1_Nhom18_De2_Slide.pptx` (961 KB, < 1 MB), chèn thêm `c_13_luat_ket_hop_support_confidence.png` vào slide 6, và chạy đo lại `python run_all.py` từ dữ liệu gốc (168,6 giây). Chờ Phi góp ý và cả nhóm tập chạy giờ 10 phút.

Cập nhật 20/12/2026 (T017): sửa slide 2, 6, 8, 10, 11, 12 theo góp ý của Phi; sửa số bảng `run_all.py` sinh ra thành 37. Slide 8, 11, 12 đổi "do lịch đổi" thành "trùng với giai đoạn lịch đổi" (Phi chốt).

## 1. Phân công nói và thời lượng

| Người | Slide | Thời lượng | Phần sẽ bị hỏi sâu khi vấn đáp |
|---|---|---|---|
| Phi | 1, 2, 3, 7, 8, 9 | khoảng 4 phút 20 giây | dữ liệu, rò rỉ, chia tập, mô hình phân lớp, phân tích lỗi, hồi quy |
| Huấn | 4, 5, phần ca kiểm thử của 12 | khoảng 2 phút | biểu đồ, từ điển dữ liệu, ca kiểm thử |
| Việt | 6, 10, 11, phần demo của 12 | khoảng 3 phút 10 giây | luật kết hợp, giảm chiều, phân cụm, kết luận, demo |

Tổng khoảng 9 phút 35 giây. Bản đầu dài khoảng 10 phút 25 giây, nên slide 12 rút còn 1 phút; ngày 20/12/2026 rút thêm slide 7 còn 50 giây và slide 9 còn 45 giây.

Mỗi người nói phần mình viết mã, để khi vấn đáp trả lời được phần của mình (mã chấm 7.3). Phần chung (câu hỏi phân tích, chia tập theo thời gian, lịch đổi theo giai đoạn) cả ba phải nói được.

## 2. Dàn ý từng slide

**Slide 1. Tiêu đề** (Phi, 15 giây)
- Phân loại chế độ phụ tải của khách hàng công nghiệp; Đề 2, nhóm 18, lớp D18CNPM1; ba thành viên và vai trò.

**Slide 2. Bài toán và câu hỏi phân tích** (Phi, 40 giây)
- Bối cảnh: điện lực cần biết khi nào khách hàng lớn ở chế độ cực đại; nhà máy thép, mỗi 15 phút một bản ghi, cả năm 2018.
- Ba câu hỏi: (1) chế độ phụ tải theo khung giờ, ngày; (2) mô hình nhận biết chính xác đến đâu; (3) thuộc tính nào ảnh hưởng nhiều nhất đến điện năng.
- Quy trình CRISP-DM (Hình 3.1 của báo cáo).

**Slide 3. Dữ liệu, tiền xử lý, rò rỉ** (Phi, 50 giây)
- 35.040 dòng, 11 cột, không thiếu; ngoại lai 1,5×IQR chỉ đánh dấu, không xóa [b_01, b_02].
- CO2 tương quan 0,988 với `Usage_kWh` nên bị loại; cây chỉ dùng `Usage_kWh` đoán `Load_Type` chỉ đúng 0,648 nên `Load_Type` không suy ra trực tiếp từ điện năng [b_03].
- Chia theo thời gian: 80% đầu năm huấn luyện, 20% cuối năm (20/10 đến 31/12) kiểm tra; mọi phép khớp chỉ trên tập huấn luyện.

**Slide 4. Chế độ phụ tải theo giờ và ngày** (Huấn, 50 giây)
- Hình: `c_03_heatmap_gio_thu.png`, `c_01_phan_bo_usage_kwh_theo_load_type.png`.
- 0h–6h: 100% `Light_Load`; 12–18h nhiều cực đại nhất (44,7%) [b_06]. Chủ nhật 80,9% nhẹ [b_07].

**Slide 5. Quan hệ giữa các thuộc tính** (Huấn, 45 giây)
- Hình: `c_04_tan_xa_phan_khang_tre_dien_nang.png`, `c_06_ma_tran_tuong_quan.png`.
- Công suất phản kháng trễ tăng theo điện năng; cặp công suất phản kháng sớm và hệ số công suất sớm tương quan cao, nhóm thử bỏ từng cột và giữ cả hai [d_02, g_14].

**Slide 6. Luật kết hợp** (Việt, 50 giây)
- Hình: `c_13_luat_ket_hop_support_confidence.png`.
- Rời rạc hóa: khung giờ, mức tiêu thụ, mức hệ số công suất (tam phân vị của tập huấn luyện); Apriori, vế phải là `Load_Type`; 52 luật qua ngưỡng [d_01].
- "0h–6h → `Light_Load`": đúng 100% trên cả hai tập. Luật dẫn tới `Maximum_Load` có confidence 0,74–0,79 trên tập huấn luyện nhưng chỉ 0,28–0,29 trên tập kiểm tra [d_03]: dấu hiệu đầu tiên của việc lịch đổi theo giai đoạn.

**Slide 7. Phân lớp `Load_Type`** (Phi, 50 giây)
- Bảng: ba mô hình, F1 macro kiểm định chéo và trên tập kiểm tra [e_01, g_01]. Cây quyết định tốt nhất: accuracy 0,746, F1 macro 0,657; đoán lớp nhiều nhất chỉ 0,529 (tính từ số mẫu ở g_01).
- F1 từng lớp: nhẹ 0,963, trung bình 0,559, cực đại 0,450; trung bình và cực đại nhầm lẫn nhau (775 và 733 mốc) [g_02].
- Hình: ma trận nhầm lẫn của cây (`c_07_ma_tran_nham_lan_decision_tree.png`).

**Slide 8. Điểm kiểm tra thấp trùng với giai đoạn lịch đổi** (Phi, 60 giây)
- Bảng gọn từ b_08: tháng 3–10, cực đại vào 12–18h; tháng 11–2, cực đại chuyển sang 18–24h.
- Ba bằng chứng: fold chứa tháng 1, 2 chỉ 0,593 [g_13]; tháng 11, 12 chỉ đúng 69,0% và 70,8% còn cuối tháng 10 đúng 98,7% [g_10]; 18–24h có 36,4% cực đại thật nhưng mô hình chỉ đoán 0,7% [g_11].
- Đã thử trọng số lớp và đặc trưng trễ: không tăng điểm kiểm tra [g_09]; lỗi tập trung đúng các khung giờ bị đổi lịch [g_11]. Vì sao lịch đổi: **UNKNOWN** (các tài liệu nhóm đang có không mô tả cách gán nhãn).

**Slide 9. Hồi quy điện năng và thuộc tính quan trọng** (Phi, 45 giây)
- Đủ cột: cây hồi quy R² 0,999 vì `Usage_kWh` gần như tính được từ công suất phản kháng và hệ số công suất [g_03].
- Bỏ 4 cột đó: RMSE 18,17 kWh, R² 0,665; quan trọng nhất là `NSM` (0,77) và ngày thường hay cuối tuần (0,21) [g_04, g_08].
- Hình: độ quan trọng thuộc tính của cây hồi quy bản bỏ 4 cột (`c_11_do_quan_trong_hoi_quy_bo_cot_vat_ly.png`).

**Slide 10. Giảm chiều và phân cụm** (Việt, 60 giây)
- PCA: 14 cột còn 9 thành phần (97,5% phương sai [b_04]); không cải thiện phân lớp, cây quyết định giảm từ 0,657 xuống 0,618, nên giữ cột gốc để còn giải thích được [e_04].
- k-means trên 5 cột số đã chuẩn hóa: chọn k = 5 theo silhouette (0,544) [f_01]; một cụm 100% nhẹ; các cụm ban ngày không thuần (lớp nhiều nhất 48–52%), trung bình và cực đại không tách được [f_02].
- Phân cụm điện năng theo ngày không tách được hai kiểu lịch: giờ cao điểm điện năng không dời sang tối [f_06], trong khi nhãn cực đại thì dời [b_08].
- Hình: khuỷu tay và silhouette theo mốc 15 phút (`c_12_chon_k_phan_cum.png`, vẽ từ f_01).

**Slide 11. Kết luận và hạn chế** (Việt, 50 giây)
- Trả lời ngắn ba câu hỏi (theo mục 6.1 của báo cáo).
- k-means chỉ tách được phụ tải nhẹ ban đêm, không tách được trung bình và cực đại [f_02].
- Hạn chế: một nhà máy một năm, tập kiểm tra cuối năm; các tài liệu nhóm đang có không mô tả cách gán nhãn (**UNKNOWN**); hồi quy có quan hệ vật lý.
- Hướng phát triển (đề xuất): đặc trưng giai đoạn trong năm, đánh giá nhiều đoạn thời gian, Random Forest.

**Slide 12. Demo và kiểm thử** (1 phút)
- Việt, 30 giây: chạy lại từ dữ liệu gốc bằng một lệnh; kịch bản ở mục 3.
- Huấn, 30 giây: bảng ca kiểm thử (Phụ lục D, `docs/TESTCASES.md`): 12 ca, 9 đạt, 3 chưa đạt (KT05–KT07, đều trùng với giai đoạn lịch đổi).

## 3. Kịch bản demo

Mục tiêu: chứng minh mọi số trong slide do mã của nhóm sinh ra từ dữ liệu gốc (mã chấm 7.2).

**Chuẩn bị trước buổi thi** (máy trình bày, đã clone repo và tải dữ liệu theo `README.md`):
1. `.\.venv\Scripts\Activate.ps1`, `$env:PYTHONUTF8=1`, `python scripts\doctor.py` không có lỗi về thư viện hay dữ liệu.
2. Chạy trọn `python run_all.py` một lần trước để chắc chạy được, ghi lại thời gian chạy.
3. Mở sẵn: một cửa sổ PowerShell ở thư mục repo; thư mục `results\tables` trong Explorer; tệp `results\tables\g_01_phan_lop_tung_lop.csv`.

**Thời gian chạy:**
- Đo lần 1 (07/12/2026, máy Việt): **176 giây** (~2 phút 56 giây).
- Đo lần 2 (17/12/2026, sau khi nối đủ `c_01`–`c_13` trên `main`): **168,6 giây** (~2 phút 49 giây), thoát mã 0, sinh đủ 37 bảng trong `results/tables/` và 13 hình trong `results/figures/`. Phần lâu nhất vẫn là phân cụm (tính silhouette). Quá dài để chạy và chờ giữa bài nói 10 phút, nên khởi động từ đầu buổi (trước Slide 1).

**Trên lớp:**
1. Trước slide 1: ở cửa sổ PowerShell, **đổi tên** thư mục bảng cũ (không xóa) để giữ bản sao lưu và thấy bảng được sinh lại: `Rename-Item results\tables tables_truoc_demo`. Rồi chạy `python run_all.py` (nó tự tạo lại `results\tables`). Để cửa sổ chạy trong khi trình bày slide 1 đến 11.
2. Slide 12 (lúc đó đã chạy xong): chuyển sang cửa sổ PowerShell, chỉ dòng `Xong. Bảng ở ...`; mở thư mục `results\tables` thấy các bảng vừa sinh (giờ sửa đổi là hôm nay).
3. Mở `g_01_phan_lop_tung_lop.csv`: dòng `macro_avg` của `decision_tree` là 0,657, đúng số trên slide 7.
4. Nếu còn thời gian: `python -m pytest` (khoảng 20 giây) để thấy toàn bộ test xanh.

Chạy lại trên máy khác có thể lệch ở chữ số thập phân cuối (khoảng 15 chữ số sau dấu phẩy) do sai số dấu phẩy động; mọi số làm tròn trên slide không đổi. Đo lại thời gian trên máy trình bày khi chuẩn bị.

**Phương án dự phòng:** quay màn hình một lần chạy đầy đủ trước buổi thi. Nếu chạy lỗi trên máy lớp: chiếu video, rồi trả lại bảng cũ để mở CSV (`Remove-Item results\tables -Recurse` nếu thư mục dở dang đã được tạo, sau đó `Rename-Item results\tables_truoc_demo tables`).

**Sau buổi thi:** xóa `results\tables_truoc_demo` nếu chạy thành công; không commit thư mục này.

## 4. Câu hỏi vấn đáp dự kiến (mỗi người chuẩn bị phần mình)

| Người | Câu hỏi | Ý trả lời và bảng |
|---|---|---|
| Phi | Vì sao chia theo thời gian, không chia ngẫu nhiên? | Mốc 15 phút liền kề gần giống nhau, chia ngẫu nhiên thì tập kiểm tra gần như đã thấy; chia theo thời gian giống cách dùng thật |
| Phi | Vì sao điểm kiểm định chéo 0,867 mà tập kiểm tra chỉ 0,657? | Điểm thấp trùng với giai đoạn lịch đổi, lỗi tập trung ở các khung giờ bị đổi lịch [b_08, g_10, g_11, g_13]; chưa có bảng kiểm trực tiếp nguyên nhân |
| Phi | Vì sao chọn F1 macro làm độ đo chính? | Ba lớp lệch nhau (nhẹ khoảng một nửa), accuracy để lớp lớn lấn át |
| Huấn | Heatmap giờ × thứ cho thấy gì? | 0h–6h luôn nhẹ, chủ nhật nhẹ, cực đại ban ngày ngày thường [b_06, b_07] |
| Phi | Vì sao hồi quy đủ cột R² gần 1 mà vẫn phải làm bản bỏ cột? | `Usage_kWh` gần như tính được từ công suất phản kháng và hệ số công suất [g_03, g_04] |
| Huấn | Bảng ca kiểm thử kiểm những gì? | 12 ca KT01–KT12 trong `docs/TESTCASES.md`: làm sạch, rò rỉ, ba mô hình phân lớp so với mốc 0,529, từng lớp, độ ổn định theo fold và tháng, thử điều chỉnh, hồi quy, PCA, cặp tương quan cao, luật và cụm, kiểm thử tự động. 9 đạt; 3 chưa đạt (KT05 recall cực đại, KT06 ổn định theo tháng, KT07 thử trọng số lớp và đặc trưng trễ) [g_01, g_09, g_10, g_13] |
| Việt | Rời rạc hóa thế nào, vì sao dùng tam phân vị của tập huấn luyện? | Ba mức theo tam phân vị train để không nhìn tập kiểm tra; khung giờ theo `HOUR_BIN_EDGES` |
| Việt | Chọn k thế nào? | Silhouette lớn nhất, k = 5; khuỷu tay ở khoảng k = 3 để đối chiếu [f_01] |
| Việt | Vì sao PCA không giúp? | Kết quả: không cải thiện phân lớp, cây quyết định giảm từ 0,657 xuống 0,618 [e_04]. Lý do là **nhận định chưa kiểm**: cây cắt theo từng trục, mà thành phần chính trộn `NSM` với cột điện nên có thể mất các ngưỡng rõ; chỉ 14 cột nên không cần giảm chiều cho tốc độ |
| Việt | Vì sao phải chuẩn hóa trước PCA và k-means? | `NSM` tới 85.500 còn hệ số công suất 0–100; không chuẩn hóa thì khoảng cách gần như chỉ đo `NSM` |
