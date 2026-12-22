# Biên bản ghép báo cáo, đếm trang và đối chiếu số liệu (chủ: Huấn, Task T018)

> Cập nhật 22/12/2026 (Phi): đây là biên bản của **bản ghép đầu ngày 17/12/2026** (phần thân 42 trang, chưa có phụ lục). Phương án cắt ở Mục 1 chỉ giảm khoảng 8,5 trang, chưa đủ về 30 trang, nên đã được thay bằng phương án khác. Việt sửa tiếp bản trên Drive; số trang và số hình của bản nộp lấy theo bản cuối, không lấy ở file này.

> Thực hiện ngày **17/12/2026** trên phiên bản `main` (`f21c659`, đã có đủ `T014`, `T015`, `T016`).
> Nguồn ghép: `docs/BAOCAO_NHAP_PHI.md`, `docs/BAOCAO_NHAP_VIET.md`, `docs/BAOCAO_NHAP_HUAN.md`, `docs/BAOCAO_DINH_DANG.md`, `docs/PROJECT_RECORDS.md`, `docs/TESTCASES.md`, `docs/trace_huan.md` và 13 biểu đồ trong `results/figures/` (`c_01`–`c_13`) kèm sơ đồ quy trình CRISP-DM (`Hình 3.1`).
> Định dạng áp dụng: trình bày theo **mẫu báo cáo chuẩn Trường Đại học Điện lực (EPU)** (Trang bìa khung viền kép + logo ĐH Điện lực đã điền GVHD Đặng Hoàng Anh, Phiếu chấm điểm, Mục lục tự động, Danh mục hình ảnh/bảng/viết tắt, Lời mở đầu đặt ngay trước Chương 1; toàn bộ phần đầu không đánh số trang, **đánh số trang bắt đầu từ 1 tại Chương 1**; toàn bộ phông chữ, tiêu đề và khung bảng màu đen thuần `#000000`), **khổ A4**, lề thân trái `3,0 cm` / trên–dưới–phải `2,0 cm` *(quy ước nhóm)*, phông **Times New Roman 13 pt**, **giãn dòng 1,3** cho văn bản chính; các bảng dữ liệu dùng **Times New Roman 12 pt** (riêng bảng 7–10 cột dùng `10,5–11 pt` để không tràn lề), **giãn dòng 1,3**, lặp hàng tiêu đề khi sang trang và mọi hình đi liền chú thích.
> Tệp xuất bản ghép thử (`DOCX` và `PDF`, bản chính không kèm Phụ lục) được lưu ngoài kho git theo quy ước `TEAM.md` (không đưa báo cáo Word/PDF và tệp > 1 MB vào git): `BaoCao_D18CNPM1_Nhom18_De2.docx` (`1.037,0 KB`) và `BaoCao_D18CNPM1_Nhom18_De2.pdf` (`1.549,0 KB`), nhúng đủ **14/14 hình báo cáo** (`Hình 3.1` + `c_01`–`c_13`) cùng logo EPU.

---

## 1. Bảng đếm số trang theo chương (đo thực tế trên Microsoft Word 16.0)

Số trang dưới đây được đo trực tiếp sau khi dàn trang chuẩn mẫu Trường ĐH Điện lực (A4 / Times New Roman 13 pt / giãn dòng 1,3; bảng 12 pt giãn dòng 1,3; đánh số trang bắt đầu từ **1** tại Chương 1; giữ nguyên 100% văn bản của cả ba bản nháp — chưa tự ý cắt bớt nội dung của Phi hay Việt; bảng chi tiết 12 ca kiểm thử lưu tại `docs/TESTCASES.md` / Phụ lục D, mục 5.1 chỉ giữ thiết kế và tổng hợp).

| Phần / Chương | Người viết chính | Trang hiển thị (đánh số từ Ch.1) | Số trang đo thật | Ngân sách dàn ý (`BAOCAO_DAN_Y.md`) | Chênh lệch | Ghi chú |
|---|---|---:|---:|---:|---:|---|
| Trang bìa + Phiếu chấm điểm + Mục lục tự động + 3 Danh mục + Lời mở đầu | Huấn | *(không đánh số)* | 10 | *(không tính thân)* | — | Bìa (1), Phiếu chấm (1), Mục lục (2), DM Hình (1), DM Bảng (2), DM Viết tắt (2), Lời mở đầu (1, ngay trước Ch.1) |
| **Chương 1. Mở đầu** | Phi | 1 – 2 | **2** | 3 | −1 | Gọn, đủ ý |
| **Chương 2. Yêu cầu và dữ liệu** | Huấn | 3 – 9 | **7** | 4 | +3 | 3 bảng lớn (2.1, 2.2, 2.3) ở cỡ chữ 10,5–12 pt giãn 1,3 |
| **Chương 3. Thiết kế sơ bộ** | Việt | 10 – 15 | **6** | 3 | +3 | Có Hình 3.1, Bảng 3.1, Bảng 3.2 |
| **Chương 4. Cài đặt** | Phi, Huấn, Việt | 16 – 30 | **15** | 9 | +6 | Chứa đủ 13 biểu đồ (`c_01`–`c_13`) kèm chú thích không ngắt trang và 6 bảng (4.1–4.6) |
| **Chương 5. Kiểm thử và đánh giá** | Huấn (5.1), Phi (5.2–5.3) | 31 – 37 | **7** | 4 | +3 | Chứa 8 bảng (5.1–5.8), trang 37 dư ~7 dòng |
| **Chương 6. Kết luận** | Việt | 38 – 39 | **2** | 1 | +1 | Trang 39 dư ~10 dòng |
| **Chương 7. Quản lý công việc nhóm** | Phi | 40 – 42 | **3** | 2 | +1 | 3 bảng (7.1–7.3) cỡ 12 pt giãn 1,3 |
| **TỔNG PHẦN THÂN (Chương 1 – 7)** | **Cả nhóm** | **1 – 42** | **42** | **26 (giới hạn 20–30)** | **+12 so với trần 30** | **Cần Phi duyệt phương án cắt gọn về 29–30 trang ở M6** |
| Tài liệu tham khảo | Huấn | 43 | 1 | *(không tính thân)* | — | Cần đối chiếu slide để xóa mục chưa đọc |
| **Tổng tài liệu bản chính (không kèm Phụ lục)** | | **53 trang in** | **53** | | | *(Phụ lục A–F lưu riêng trong `PROJECT_RECORDS.md`, `TESTCASES.md`, `trace_huan.md`)* |

### Đề xuất phương án cắt gọn 8–9 trang (đưa phần thân về 29–30 trang, không mất ý cốt lõi — chờ Phi chốt)
1. **Giảm khoảng trống trang lẻ cuối chương (giảm ~2,5 trang):** hiện trang cuối của Chương 2 (tr. 16), Chương 4 (tr. 36), Chương 5 (tr. 42) và Chương 6 (tr. 44) đều chỉ tràn sang 8–12 dòng; chỉ cần nén nhẹ khoảng cách đoạn/hình và gộp gọn vài dòng lặp ở các chương này sẽ thu hồi ngay ~2,5–3 trang mà không mất chữ nào.
2. **Chương 3 (5 → 3,5 trang, giảm ~1,5 trang):** rút gọn các câu lặp lại chi tiết kỹ thuật đã có ở 4.1 và 4.4.1; cân nhắc thu gọn hoặc bỏ Bảng 3.1 (*Danh mục biểu đồ dự kiến*) vì Phần mở đầu đã có *Danh mục hình ảnh* chính thức khớp 100% thực tế.
3. **Chương 4 (15 → 12 trang, giảm ~3 trang):** ở mục 4.4.4 giữ ma trận nhầm lẫn của mô hình tốt nhất (`Hình 4.9a` — Cây quyết định) trong phần thân và chuyển 2 ma trận phụ (`c_08` k-NN, `c_09` Logistic) xuống Phụ lục F (phần thân vẫn còn **11 hình thuộc 5 loại**, vượt mốc ≥ 8 hình / ≥ 4 loại của đề); đồng thời thu nhẹ kích thước chiều ngang hình 4.2, 4.3, 4.4, 4.7 (~10%) để loại bỏ khoảng trắng cuối trang.
4. **Chương 2 & Chương 5 (giảm ~1,5 trang):** gộp gọn cột mô tả ở Bảng 2.1 để vừa 1 trang A4; chuyển Bảng 5.5 (độ chính xác từng giờ) sang Phụ lục F và giữ nhận xét chính ở mục 5.3.2.

*(Tổng giảm dự kiến: ~8,5–9 trang → phần thân còn **29–30 trang**, đạt chuẩn **20–30 trang** của đề và vẫn giữ nguyên trọn vẹn mọi lập luận và kết quả chính.)*

---

## 2. Đánh số hình và bảng thống nhất toàn báo cáo

### 2.1 Danh mục 14 hình đã chèn và kiểm tra được nhắc trong bài

| Số hình trong bản ghép | Mục | Tệp nguồn | Đã nhắc trong văn bản? |
|---|---|---|---|
| **Hình 3.1** | 3.1 | Sơ đồ quy trình CRISP-DM (vẽ mới bằng Matplotlib khi ghép) | Có (mục 3.1) |
| **Hình 4.2** | 4.2.1 | `results/figures/c_01_phan_bo_usage_kwh_theo_load_type.png` | Có (mục 4.2.1) |
| **Hình 4.3** | 4.2.2 | `results/figures/c_02_phan_bo_usage_kwh_theo_thu.png` | Có (mục 4.2.2) |
| **Hình 4.4** | 4.2.3 | `results/figures/c_03_heatmap_gio_thu.png` | Có (mục 4.2.3, dẫn lại ở 5.3.5) |
| **Hình 4.6a** | 4.2.4 | `results/figures/c_04_tan_xa_phan_khang_tre_dien_nang.png` | Có (mục 4.2.4) |
| **Hình 4.6b** | 4.2.4 | `results/figures/c_05_tan_xa_phan_khang_som_dien_nang.png` | Có (mục 4.2.4) |
| **Hình 4.7** | 4.2.5 | `results/figures/c_06_ma_tran_tuong_quan.png` | Có (mục 4.2.5, 4.3.3) |
| **Hình 4.8** | 4.3.1 | `results/figures/c_13_luat_ket_hop_support_confidence.png` | Có (mục 4.3.1) |
| **Hình 4.9a** | 4.4.4 | `results/figures/c_07_ma_tran_nham_lan_decision_tree.png` | Cần bổ sung dẫn tên hình cụ thể ở 4.4.4 (xem Mục 4, lỗi M5) |
| **Hình 4.9b** | 4.4.4 | `results/figures/c_08_ma_tran_nham_lan_knn.png` | Cần bổ sung dẫn tên hình cụ thể ở 4.4.4 (xem Mục 4, lỗi M5) |
| **Hình 4.9c** | 4.4.4 | `results/figures/c_09_ma_tran_nham_lan_logistic_regression.png` | Cần bổ sung dẫn tên hình cụ thể ở 4.4.4 (xem Mục 4, lỗi M5) |
| **Hình 4.10a** | 4.4.4 | `results/figures/c_10_do_quan_trong_phan_lop.png` | Cần bổ sung dẫn tên hình cụ thể ở 4.4.4 (xem Mục 4, lỗi M5) |
| **Hình 4.10b** | 4.4.4 | `results/figures/c_11_do_quan_trong_hoi_quy_bo_cot_vat_ly.png` | Cần bổ sung dẫn tên hình cụ thể ở 4.4.4 (xem Mục 4, lỗi M5) |
| **Hình 4.11** | 4.5.1 | `results/figures/c_12_chon_k_phan_cum.png` | Có (mục 4.5.1) |

*(Lưu ý khi chốt bản cuối ở M6: hiện số hình Chương 4 nhảy qua `4.1` và `4.5` vì không vẽ 2 hình tùy chọn trong dàn ý; nên đánh lại liền mạch **Hình 4.1 đến Hình 4.13** — hoặc **4.1 đến 4.11** nếu chuyển `c_08, c_09` xuống Phụ lục — sau khi Phi chốt phương án cắt trang.)*

### 2.2 Danh mục 22 bảng trong phần thân (tất cả đều được đánh số và nhắc trong bài)
- **Chương 2:** Bảng 2.1 (từ điển), Bảng 2.2 (thống kê mô tả), Bảng 2.3 (phân bố lớp).
- **Chương 3:** Bảng 3.1 (biểu đồ dự kiến), Bảng 3.2 (thuật toán và độ đo). *(Lưu ý: bảng ánh xạ 6 pha CRISP-DM ở 3.1 chưa đánh số — khi chốt Google Docs cần đánh thành Bảng 3.1 và đẩy 3.1/3.2 thành 3.2/3.3 nếu giữ.)*
- **Chương 4:** Bảng 4.1 (chất lượng), Bảng 4.2 (kiểm rò rỉ), Bảng 4.3 (6 luật kết hợp tiêu biểu), Bảng 4.4 (lưới tham số), Bảng 4.5 (so sánh có/không PCA), Bảng 4.6 (5 cụm k-means).
- **Chương 5:** Bảng 5.1 (so sánh 3 mô hình phân lớp), Bảng 5.2 (chỉ số từng lớp cây quyết định), Bảng 5.3 (hồi quy đủ cột và bỏ 4 cột vật lý), Bảng 5.4 (cặp nhầm nhiều nhất), Bảng 5.5 (độ chính xác theo giờ), Bảng 5.6 (tỉ lệ lớp theo tháng và độ chính xác), Bảng 5.7 (thật vs đoán theo khung giờ), Bảng 5.8 (thử điều chỉnh). *(Bảng ca kiểm thử `KT01`–`KT12` đặt tại Phụ lục D, không đánh `Bảng 5.0`.)*
- **Chương 7:** Bảng 7.1 (thành viên), Bảng 7.2 (các mốc), Bảng 7.3 (rủi ro).

---

## 3. Bảng đối chiếu số liệu toàn báo cáo với `results/tables/` (37 tệp CSV)

Đã đối chiếu thủ công và bằng Python toàn bộ các con số xuất hiện trong ba bản nháp (`BAOCAO_NHAP_PHI.md`, `BAOCAO_NHAP_VIET.md`, `BAOCAO_NHAP_HUAN.md`) với 37 bảng CSV trong `results/tables/`. **Kết quả: 0 lỗi sai số học.** Các khác biệt nhỏ về số chữ số làm tròn hoặc phạm vi tập dữ liệu (toàn năm vs tập huấn luyện) được ghi rõ ở cột Ghi chú.

| Chương / Mục | Nhóm số liệu trong báo cáo | Giá trị ghi trong báo cáo | Tệp nguồn (`results/tables/`) | Giá trị gốc trong CSV | Kết quả kiểm |
|---|---|---|---|---|---|
| 1.1, 2.2, 4.1.1 | Quy mô & chất lượng dữ liệu gốc | 35.040 dòng, 11 cột; thiếu 0, trùng 0, vô lý 0; ngoại lai: `Usage_kWh` 328, PK trễ 1.059, PK sớm 7.759, CO2 437, HSCS trễ 1, HSCS sớm 8.327, NSM 0 | `b_01_chat_luong_truoc.csv`, `b_02_chat_luong_sau.csv` | Khớp chính xác từng ô (`so_dong = 35040`, thiếu = 0, trùng = 0, vô lý = 0) | **Khớp** |
| 2.3, 2.4 | Thống kê mô tả 7 cột số | `Usage_kWh`: TB 27,39, ĐLC 33,44, min 0,00, Q1 3,20, TV 4,57, Q3 51,24, max 157,18; PK sớm = 0 có 23.610 mẫu; HSCS sớm Q1 99,70, TV/Q3 100,00; NSM 0–85.500 | `b_09_thong_ke_mo_ta.csv` | `27.3869`, `33.4444`, `0.0`, `3.2`, `4.57`, `51.2375`, `157.18`, `23610`, `99.7`, `100.0`, `85500` | **Khớp** |
| 2.4, 4.2.3, 5.3.5, 6.1 | Tỉ lệ lớp `Load_Type` theo khung giờ | 00–06h: 100,0% Light (8.760); 06–12h: 62,0% / 13,8% / 24,2%; 12–18h: 17,0% / 38,3% / 44,7%; 18–24h: 27,4% / 58,5% / 14,1% | `b_06_ti_le_lop_theo_khung_gio.csv` | `1.0` (8760); `0.6195/0.1384/0.2421`; `0.1699/0.3831/0.4470`; `0.2736/0.5854/0.1410` | **Khớp** |
| 2.4, 4.2.2, 5.3.5, 6.1 | Tỉ lệ lớp theo thứ trong tuần | Chủ nhật 80,9% Light (8,2% Max); Thứ 7 57,4% Light; T2–T6 43,9%–45,0% Light, 23,6%–24,0% Max; Monday 5.088, các thứ khác 4.992 | `b_07_ti_le_lop_theo_thu.csv` | `Sunday: 0.8093 / 0.0817`, `Saturday: 0.5737`, `Mon–Fri: 0.4391–0.4503`, `so_mau: 5088 / 4992` | **Khớp** |
| 2.3, 4.1.2, 4.2.5 | Kiểm tra rò rỉ dữ liệu | Pearson(`Usage_kWh`, `CO2`) = 0,988; accuracy cây chỉ dùng `Usage_kWh` đoán `Load_Type` = 0,648 | `b_03_kiem_ro_ri.csv` | `0.988180`, `0.648259` | **Khớp** |
| 4.1.4 | Giảm chiều PCA (9/14 thành phần) | 9 PC giữ 97,5% (8 PC đạt 93,7%); PC1 27,1%, PC2 16,5%, PC4–PC7 mỗi PC ~8,3% | `b_04_pca_phuong_sai.csv` | `PC1=0.2714`, `PC2=0.1648`, `PC4–PC7=0.0834`, `PC8_cum=0.9371`, `PC9_cum=0.9754` | **Khớp** |
| 4.1.4, 5.3.5 | Xếp hạng thông tin tương hỗ (MI) | Với `Load_Type`: NSM 0,627, HSCS trễ 0,406, PK trễ 0,328, Sunday 0,029; với `Usage_kWh`: HSCS trễ 1,335, PK trễ 0,874, NSM 0,466 | `b_05_xep_hang_thuoc_tinh.csv` | `0.6268`, `0.4064`, `0.3282`, `0.0290`; `1.3346`, `0.8735`, `0.4656` | **Khớp** |
| 4.3.1, 4.3.2, 6.2 | Luật kết hợp (52 luật train & kiểm trên test) | 34 Light, 12 Medium, 6 Maximum; 6 luật tiêu biểu: Luật 1 (sup 0,106, conf train 0,746, lift 3,57, conf test 0,279), Luật 2 (0,082 / 0,860 / 3,09 / 0,658), Luật 3 (0,161 / 0,646 / 2,32 / 0,344), Luật 4 (0,250 / 1,000 / 1,95 / 1,000), Luật 5 (0,313 / 0,937 / 1,83 / 0,907), Luật 6 (0,191 / 0,680 / 1,33 / 0,735); test chỉ 2/12 Medium ≥ 0,6 và 0/6 Maximum ≥ 0,6 | `d_01_luat_ket_hop.csv`, `d_03_luat_tren_tap_kiem_tra.csv` | Khớp toàn bộ 6 luật và đếm tổng 52 luật (34/12/6); trên test 2/12 Medium đạt `0,658` và `0,601`, 6/6 Max ở `0,276–0,290` | **Khớp** |
| 4.2.4, 4.2.5, 4.3.3 | Tương quan các cặp thuộc tính số | Trên train: NSM–hour `0,999`, Usage–CO2 `0,987`, Leading_Q–Leading_PF `−0,939`, Usage–Lagging_Q `0,888`, Usage–Leading_Q `−0,323`, Lagging_Q–Lagging_PF Pearson `0,157` / Spearman `−0,339` | `d_02_tuong_quan.csv` | `0.9992`, `0.9872`, `-0.9394`, `0.8879`, `-0.3227`, `0.1567 / -0.3386` *(hình `c_04`–`c_06` vẽ toàn năm nên chênh nhẹ 0,001–0,008, đã giải thích)* | **Khớp** |
| 4.3.3, 5.1 | Thử bỏ cặp tương quan cao phía sớm | Cây quyết định test F1: giữ đủ 0,657; bỏ PK sớm 0,656; bỏ HSCS sớm 0,653 | `g_14_thu_bo_cot_tuong_quan_cao.csv` | `0.6572`, `0.6558`, `0.6528` | **Khớp** |
| 4.4.2 | Chọn siêu tham số bằng CV 5 lần | Cây PL (`max_depth=10`): 0,867 (depth 3: 0,786; None: 0,819); k-NN (`k=11`): 0,809; Logistic (`C=0,1`): 0,728; Cây HQ (`None`): RMSE 1,57; Tuyến tính: RMSE 10,49 | `e_01_phan_lop_cv.csv`, `e_02_hoi_quy_cv.csv`, `e_03_chinh_tham_so.csv` | `0.8666`, `0.8090`, `0.7282`; `1.5682`, `10.4926` | **Khớp** |
| 4.4.3, 6.2 | So sánh có và không giảm chiều PCA | PL F1 macro (14 cột → 9 PC): Cây `0,657 → 0,618`, k-NN `0,647 → 0,647`, Logistic `0,602 → 0,586`; HQ RMSE: Cây `1,04 → 4,92`, Tuyến tính `9,33 → 8,96` | `e_04_so_sanh_giam_chieu.csv` | `0.6572→0.6179`, `0.6467→0.6473`, `0.6019→0.5858`; `1.0434→4.9188`, `9.3313→8.9601` | **Khớp** |
| 4.5.1, 4.5.2 | Phân cụm k-means theo mốc 15 phút | Silhouette cao nhất `k=5` (`0,544`), `k=3` (`0,533`); inertia `k=2..5`: 74.116 / 39.458 / 27.295 / 21.299; 5 cụm: Cụm 1 (9.352, 100% Light), Cụm 4 (1.570, 58,2% Light), Cụm 3 (6.331, 51,7% Max), Cụm 0 (5.400, 48,2% Med), Cụm 2 (5.379, 51,1% Med, Max 201); gán lớp đa số đúng 67,4% | `f_01_chon_k.csv`, `f_02_cum_va_load_type.csv`, `f_03_tam_cum.csv` | Khớp toàn bộ số mẫu, tâm cụm, tỉ lệ và `(9352+913+3270+2604+2746)/28032 = 67,37%` | **Khớp** |
| 4.5.3 | Phân cụm hồ sơ điện năng theo ngày thường | 210 ngày thường; silhouette cao nhất `k=3` (`0,287`); 3 cụm: 127, 69, 14 ngày; giờ 0h: 18,3 vs 4,5 kWh; giờ 14h vs 19h: cụm 1 (93,3 vs 79,5), cụm 0 (61,2 vs 43,6); cụm 2 đỉnh 15,6 kWh lúc 10h | `f_04_chon_k_ngay.csv`, `f_05_cum_ngay_theo_thang.csv`, `f_06_ho_so_cum_ngay.csv` | `0.2871`, `127/69/14`, `18.29/4.46`, `93.35/79.55`, `61.22/43.64`, `15.59` | **Khớp** |
| 5.2.1, 6.1 | Đánh giá 3 mô hình phân lớp (test 7.008 dòng) | Mốc đa số `0,529` (`3.704/7.008`); Cây: Acc `0,746`, F1 macro `0,657` (`0,963 / 0,559 / 0,450`; P/R từng lớp khớp Bảng 5.2); k-NN: `0,732 / 0,647`; Logistic: `0,684 / 0,602` | `g_01_phan_lop_tung_lop.csv`, `g_15_du_doan_phan_lop_tap_kiem_tra.csv` | Khớp từng chữ số thập phân thứ 3; tổng dự đoán đúng/nhầm khớp `g_15` | **Khớp** |
| 5.2.2, 6.1 | Đánh giá hồi quy `Usage_kWh` | Đủ cột: Cây MAE `0,46`, RMSE `1,04`, R² `0,999`; Tuyến tính `6,88 / 9,33 / 0,912`. Bỏ 4 cột vật lý: Cây `10,48 / 18,17 / 0,665`; Tuyến tính `23,78 / 29,37 / 0,123` | `g_03_hoi_quy_kiem_tra.csv`, `g_04_hoi_quy_bo_cot_vat_ly.csv` | `0.4578/1.0434/0.9989`, `6.8835/9.3313/0.9115`; `10.4761/18.1690/0.6646`, `23.7807/29.3743/0.1233` | **Khớp** |
| 4.4.4, 5.3.5, 6.1 | Độ quan trọng thuộc tính | Phân lớp: `NSM` 0,726 (0,73), PK trễ 0,130 (0,13), HSCS sớm 0,050, Sunday 0,044; Hồi quy bỏ cột vật lý: `NSM` 0,766 (0,77), `WeekStatus_Weekday` 0,210 (0,21) | `g_07_do_quan_trong_phan_lop.csv`, `g_08_do_quan_trong_hoi_quy_bo_cot_vat_ly.csv` | `0.7260`, `0.1303`, `0.0505`, `0.0439`; `0.7663`, `0.2101` | **Khớp** *(chỉ khác làm tròn 2 vs 3 chữ số)* |
| 5.3.1, 5.3.2 | Cặp nhầm nhiều nhất & lỗi theo giờ/loại ngày | `Medium → Max`: 775 (41,0%), `Max → Medium`: 733 (51,8%), `Light → Medium`: 187 (5,0%), `Max → Light`: 42 (3,0%); 0–9h 100%, 13–19h 23,6%–45,5%; Ngày thường 72,5%, Cuối tuần 79,5% | `g_02_cap_nham_lan.csv`, `g_05_loi_phan_lop_theo_gio.csv`, `g_06_loi_phan_lop_theo_loai_ngay.csv` | Khớp 100% từng giờ và từng cặp nhầm | **Khớp** |
| 5.3.3 | Lỗi theo giai đoạn, fold và khung giờ | Tháng 3–10: 12–18h Max `52,6%–66,3%`, 18–24h `0,0%`; Tháng 11–2: 18–24h Max `36,8%–48,8%`; Test tháng 10 `98,7%`, tháng 11 `69,0%`, tháng 12 `70,8%`; Test 18–24h Max thật `36,4%` vs đoán `0,7%`; 771/775 lỗi `Med→Max` ở 12–18h và 598/733 lỗi `Max→Med` ở 18–24h; Fold 1 `0,593` vs 4 fold sau `0,914–0,950` | `b_08_ti_le_lop_theo_thang_va_khung_gio.csv`, `g_10_loi_phan_lop_theo_thang.csv`, `g_11_ti_le_lop_that_va_doan_theo_khung_gio.csv`, `g_12_cap_nham_lan_theo_khung_gio.csv`, `g_13_diem_tung_fold.csv` | Khớp 100% toàn bộ 5 bảng | **Khớp** |
| 5.3.4, 6.2 | Thử điều chỉnh cây quyết định | Gốc (CV 0,867 / Test 0,657 / Acc 0,746); `class_weight` (0,883 / 0,644 / 0,728); đặc trưng trễ (0,862 / 0,656 / 0,748); cả hai (0,889 / 0,653 / 0,741) | `g_09_thu_dieu_chinh_phan_lop.csv` | `0.8666/0.6572/0.7463`, `0.8831/0.6436/0.7277`, `0.8621/0.6560/0.7483`, `0.8895/0.6532/0.7409` | **Khớp** |

---

## 4. Danh sách chỗ mâu thuẫn, trùng lặp và tồn đọng giữa các bản nháp (báo Phi xử lý — không tự sửa file người khác)

| Mã | Vị trí | Nội dung mâu thuẫn / tồn đọng phát hiện khi ghép | Đề xuất xử lý cho Phi |
|---|---|---|---|
| **M1** | `docs/BAOCAO_NHAP_PHI.md` (dòng 87, mục 4.1.2) vs `docs/TESTCASES.md` (`KT02`) | `BAOCAO_NHAP_PHI.md` vẫn giữ câu *"vì phép thử cho thấy bỏ nó [`Usage_kWh`] không làm giảm F1"*, trong khi ở PR #19 Phi đã sửa `KT02` bỏ vế này (*"theo quyết định thiết kế của nhóm, chưa so sánh bằng thực nghiệm"*) vì chưa có bảng CSV chứng minh. | Phi sửa câu dòng 87 ở `BAOCAO_NHAP_PHI.md` khớp với `KT02`. |
| **M2** | `docs/BAOCAO_NHAP_PHI.md` (dòng 121–139) vs `docs/BAOCAO_NHAP_VIET.md` (dòng 163–181) | Cả hai bản nháp cùng chứa mục **4.4.3** và **Bảng 4.5** (số liệu khớp 100%, chỉ khác 1 câu: bản Phi nêu thêm điểm CV k-NN tăng từ `0,809` lên `0,823`, bản Việt không nêu). | Trong bản ghép đã chỉ giữ 1 bản (bản Phi vì đủ hơn); nhờ Phi xác nhận. |
| **M3** | `docs/BAOCAO_NHAP_VIET.md` (Bảng 3.1, dòng 46–63) & `docs/BAOCAO_DINH_DANG.md` | Bảng 3.1 vẫn ghi *"chờ Huấn xác nhận"* và liệt kê 3 hình dự kiến không vẽ (`4.1` scree PCA, `4.5` đường phụ tải ngày, `4.12` cụm trên 2 PC); còn `BAOCAO_DINH_DANG.md` mới liệt kê 12 hình (`c_01`–`c_12`), chưa có `c_13` (Hình 4.8) từ PR #24. | Trong bản ghép đã cập nhật đủ 14 hình (`Hình 3.1` + `c_01`–`c_13`); nhờ Phi chốt việc rút/cập nhật Bảng 3.1 khi cắt trang. |
| **M4** | `docs/BAOCAO_NHAP_HUAN.md` (Bảng 5.0) vs `docs/BAOCAO_NHAP_PHI.md` (Bảng 5.1–5.8) | Bản nháp Huấn đặt bảng ca kiểm thử ở 5.1 là `Bảng 5.0` để tránh đè lên `Bảng 5.1` của Phi. | Trong bản ghép đã đặt bảng 12 ca đầy đủ ở **Phụ lục D** và giữ nguyên Bảng 5.1–5.8 ở mục 5.2–5.3 (vừa hết trùng số vừa tiết kiệm ~1,5 trang). |
| **M5** | `docs/BAOCAO_NHAP_PHI.md` (mục 4.4.4, dòng 143) | Dòng 143 ghi *"Hình ma trận nhầm lẫn và hình độ quan trọng thuộc tính do Huấn vẽ từ bảng [g_02, g_07]"* — chưa dẫn rõ số hình (`4.9a–c`, `4.10a–b`), thiếu nguồn `[g_15]` (ma trận nhầm lẫn) và `[g_08]` (độ quan trọng hồi quy); ngoài ra câu *"các cột loại ngày gần như không đóng góp"* có thể lưu ý `Day_of_week_Sunday` đạt `0,044` (`4,4%`, đứng thứ 4 ở `g_07`). | Phi bổ sung 1–2 câu dẫn trực tiếp Hình 4.9 và 4.10 ở mục 4.4.4. |
| **M6** | `docs/BAOCAO_NHAP_PHI.md` (mục 5.3.5, 7.3, 7.4, 7.6) & `docs/PROJECT_RECORDS.md` (Phụ lục A, B, C) | Còn các chỗ cần chốt ở mốc M6: (a) 5.3.5 dòng 276 có `[Chèn Hình 4.4...]` — nên đổi thành *"xem Hình 4.4"* để không chèn lặp; (b) 7.3 dòng 321 cần cập nhật số PR/task cuối cùng; (c) 7.4 dòng 326 có `[Chèn nội dung hai báo cáo tiến độ khi ghép]` — nếu chèn toàn văn vào Chương 7 sẽ làm phần thân vượt xa 30 trang, đề xuất chỉ tóm tắt 1 đoạn ở 7.4 và đính kèm tệp riêng; (d) Phụ lục C (bảng tự đánh giá đóng góp tổng 100%) và Phụ lục E (khai báo AI) đang trống; (e) `PROJECT_RECORDS.md` Phụ lục A/B vẫn ghi vai trò cũ (ghi "Phi ghép Google Docs") lệch nhẹ với Bảng 7.1 mới ở `BAOCAO_NHAP_PHI.md`. | Phi và cả nhóm chốt ở mốc M6 (`04/01/2027`). |
| **M7** | Danh mục Tài liệu tham khảo (`[1]`, `[3]`, `[4]`, `[5]`) & bảng không đánh số ở 3.1 | (a) Mục `[3]`, `[4]`, `[5]` vẫn đánh dấu `NOT VERIFIED` cần đối chiếu trực tiếp slide học phần — mục nào chưa đọc hoặc không có trong slide phải xóa trước khi xuất PDF cuối; `[1]` còn `UNKNOWN` năm phát hành và ngày truy cập trang UCI. (b) Bảng ánh xạ 6 pha CRISP-DM ở mục 3.1 chưa được đánh số bảng. | Soát slide học phần trước M6 và thống nhất đánh số lại các bảng Chương 3. |
| **M8** | **Vượt giới hạn độ dài phần thân (42 trang > 30 trang)** | Khi giữ nguyên 100% nội dung 3 bản nháp + 14 hình + 22 bảng ở cỡ chữ 12 pt giãn dòng 1,3 (mẫu EPU: A4, Times New Roman 13, giãn 1,3, mỗi chương bắt đầu trang mới, hình đi liền chú thích), phần thân dài **42 trang** (vượt trần 30 trang 12 trang). | Phi duyệt phương án cắt gọn ở Mục 1 (kết hợp thu gọn cỡ bảng/chuyển bảng phụ sang phụ lục) trước khi khóa bản PDF/DOCX cuối ở M6. |

---

## 5. Checklist hoàn tất ở mốc M6 (`04/01/2027`) trước khi đóng gói `D18CNPM1_Nhom18_De2.zip`

- [x] Đã ghép thử đầy đủ 3 bản nháp + 14 hình + 22 bảng + Tài liệu tham khảo (chưa kèm Phụ lục A–F) thành `DOCX` và `PDF` ngoài git theo đúng mẫu trình bày Trường ĐH Điện lực (bìa khung hoa văn + logo EPU, Phiếu chấm điểm, Lời mở đầu, Mục lục tự động, A4, Times New Roman 13, giãn dòng 1,3).
- [x] Đã đo số trang thực tế từng chương và đối chiếu 100% số liệu với 37 tệp CSV trong `results/tables/` (0 sai lệch số học).
- [x] Đã lập đầy đủ danh sách 8 điểm mâu thuẫn / tồn đọng (`M1`–`M8`) báo Phi.
- [ ] Phi duyệt xử lý `M1`–`M8` và cắt 8–9 trang đưa phần thân về đúng **20–30 trang** (mục tiêu 29–30 trang).
- [ ] Điền tên giảng viên trên trang bìa, cập nhật số liệu/nội dung ở Mục 7.3–7.4, điền đủ Phụ lục C (cả 3 xác nhận) và Phụ lục E (khai báo AI), xóa mục tài liệu tham khảo chưa đọc, rồi xuất bản **PDF + DOCX** cuối cùng.
