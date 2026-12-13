# Định dạng báo cáo, danh mục hình/bảng/viết tắt và tài liệu tham khảo (chủ: Huấn, Task T014)

> Tài liệu chuẩn bị sẵn để chép trực tiếp vào phần đầu, cuối và kiểm soát trình bày bản báo cáo thuyết minh trên **Google Docs** (mã chấm **7.1**; Đề 2 — Nhóm 18, lớp D18CNPM1, học phần 004759).
> Quy ước đối chiếu: `docs/CONVENTIONS.md`, `docs/BAOCAO_DAN_Y.md`, `docs/trace_huan.md`, `results/figures/` và `results/tables/`.

---

## 1. Danh mục hình

### 1.1 Các biểu đồ đã sinh bằng mã (`results/figures/`, truy vết tại `docs/trace_huan.md`)

Hiện nhóm đã có **13 biểu đồ thuộc 5 loại** (phân bố, so sánh nhóm, thời gian, quan hệ/tương quan, kết quả mô hình), vượt yêu cầu tối thiểu của đề (**≥ 8 hình thuộc ≥ 4 loại**). Mọi hình đều có tiêu đề, nhãn trục, đơn vị và nhận xét tương ứng trong `docs/trace_huan.md`.

| Số hình trong báo cáo | Mục | Loại biểu đồ | Tiêu đề hình (chú thích đặt dưới hình) | Tệp nguồn (`results/figures/`) | Mã task |
|---|---|---|---|---|---|
| **Hình 4.2** | 4.2 | Phân bố | Phân bố điện năng tiêu thụ `Usage_kWh` theo chế độ phụ tải `Load_Type` (Histogram & Boxplot) | `c_01_phan_bo_usage_kwh_theo_load_type.png` | T004 |
| **Hình 4.3** | 4.2 | So sánh nhóm | So sánh điện năng tiêu thụ `Usage_kWh` theo thứ trong tuần | `c_02_phan_bo_usage_kwh_theo_thu.png` | T004 |
| **Hình 4.4** | 4.2 | Thời gian | Bản đồ nhiệt phụ tải điện theo giờ trong ngày và thứ trong tuần (điện năng TB và tỉ lệ 3 lớp `Load_Type`) | `c_03_heatmap_gio_thu.png` | T004 |
| **Hình 4.6a** | 4.2 | Quan hệ | Quan hệ giữa công suất phản kháng trễ và điện năng tiêu thụ `Usage_kWh` theo chế độ phụ tải | `c_04_tan_xa_phan_khang_tre_dien_nang.png` | T004 |
| **Hình 4.6b** | 4.2 | Quan hệ | Quan hệ giữa công suất phản kháng sớm và điện năng tiêu thụ `Usage_kWh` theo chế độ phụ tải | `c_05_tan_xa_phan_khang_som_dien_nang.png` | T004 |
| **Hình 4.7** | 4.2 | Quan hệ / Tương quan | Ma trận tương quan Pearson giữa các thuộc tính số | `c_06_ma_tran_tuong_quan.png` | T004 |
| **Hình 4.8** | 4.3 | Quan hệ | Tán xạ support và confidence của 52 luật kết hợp, màu theo vế phải, cỡ điểm theo lift | `c_13_luat_ket_hop_support_confidence.png` | T005 (Phi thêm) |
| **Hình 4.9a** | 4.4 | Kết quả mô hình | Ma trận nhầm lẫn của mô hình Cây quyết định (Decision Tree) trên tập kiểm tra | `c_07_ma_tran_nham_lan_decision_tree.png` | T009 |
| **Hình 4.9b** | 4.4 | Kết quả mô hình | Ma trận nhầm lẫn của mô hình k láng giềng gần nhất (k-NN) trên tập kiểm tra | `c_08_ma_tran_nham_lan_knn.png` | T009 |
| **Hình 4.9c** | 4.4 | Kết quả mô hình | Ma trận nhầm lẫn của mô hình Hồi quy logistic trên tập kiểm tra | `c_09_ma_tran_nham_lan_logistic_regression.png` | T009 |
| **Hình 4.10a** | 4.4 | Kết quả mô hình | Độ quan trọng thuộc tính của mô hình Cây quyết định phân lớp `Load_Type` | `c_10_do_quan_trong_phan_lop.png` | T009 |
| **Hình 4.10b** | 4.4 | Kết quả mô hình | Độ quan trọng thuộc tính của mô hình Cây hồi quy `Usage_kWh` (bản bỏ 4 cột vật lý) | `c_11_do_quan_trong_hoi_quy_bo_cot_vat_ly.png` | T009 |
| **Hình 4.11** | 4.5 | Kết quả mô hình | Chọn số cụm k bằng phương pháp khuỷu tay (inertia) và hệ số silhouette | `c_12_chon_k_phan_cum.png` | T008 (Phi thêm) |

### 1.2 Sơ đồ / hình dự kiến bổ sung khi hoàn thiện Google Docs (đối chiếu Bảng 3.1 ở `docs/BAOCAO_NHAP_VIET.md`)

- **Hình 3.1** (Mục 3.1): *Sơ đồ quy trình CRISP-DM áp dụng cho đề tài* — vẽ sơ đồ 6 pha (có mũi tên lặp giữa Hiểu dữ liệu ↔ Chuẩn bị dữ liệu và Đánh giá → Hiểu nghiệp vụ) trực tiếp bằng Google Drawings/Mermaid khi ghép báo cáo.
- **Lưu ý đánh số lại khi ghép Google Docs:** Nếu không bổ sung các hình tùy chọn dự kiến ban đầu trong dàn ý (Hình 4.1 scree PCA, Hình 4.5 đường phụ tải ngày điển hình, Hình 4.12 cụm trên 2 thành phần chính), khi chép sang Google Docs nhóm đánh số liền mạch từ **Hình 4.1** đến **Hình 4.13** (theo thứ tự mục, gồm `c_01` đến `c_13`) và cập nhật lại Bảng 3.1 ở Chương 3 cho khớp 1-1.

---

## 2. Danh mục bảng

### 2.1 Các bảng trong thân báo cáo và phụ lục (đối chiếu nguồn `results/tables/` và `docs/`)

| Số bảng | Chương / Mục | Tiêu đề bảng (đặt trên bảng) | Tệp nguồn số liệu |
|---|---|---|---|
| **Bảng 2.1** | 2.3 | Từ điển dữ liệu gốc (11 cột) và 3 cột dẫn xuất trong dữ liệu sạch | `docs/DATA_DICTIONARY.md`, `b_01`, `b_02` |
| **Bảng 2.2** | 2.4 | Thống kê mô tả các thuộc tính số (35.040 bản ghi) | `results/tables/b_09_thong_ke_mo_ta.csv`, `b_01` |
| **Bảng 2.3** | 2.4 | Thống kê tần suất biến đích `Load_Type` và thuộc tính phân loại theo ngày | `docs/DATA_DICTIONARY.md`, `b_06`, `b_07` |
| **Bảng 3.1** | 3.3 | Danh mục biểu đồ dự kiến và câu hỏi phân tích phục vụ | `docs/BAOCAO_NHAP_VIET.md`, `docs/trace_huan.md` |
| **Bảng 3.2** | 3.4 | Tổng hợp thuật toán, độ đo và lý do lựa chọn | `docs/BAOCAO_NHAP_VIET.md`, `src/config.py` |
| **Bảng 4.1** | 4.1.1 | Kết quả kiểm tra chất lượng dữ liệu trước và sau làm sạch | `b_01_chat_luong_truoc.csv`, `b_02_chat_luong_sau.csv` |
| **Bảng 4.2** | 4.1.2 | Kết quả kiểm tra rò rỉ thông tin (`CO2(tCO2)`, `Usage_kWh → Load_Type`) | `b_03_kiem_ro_ri.csv` |
| **Bảng 4.3** | 4.3 | Các luật kết hợp hàng đầu theo lift (vế phải `Load_Type`) và kiểm chứng trên tập kiểm tra | `d_01_luat_ket_hop.csv`, `d_03_luat_tren_tap_kiem_tra.csv` |
| **Bảng 4.4** | 4.4.2 | Lưới tham số và kết quả chọn trên tập huấn luyện (khớp bản nháp của Phi) | `e_01_phan_lop_cv.csv`, `e_02_hoi_quy_cv.csv`, `e_03_chinh_tham_so.csv` |
| **Bảng 4.5** | 4.4.3 | So sánh hiệu năng các mô hình khi có và không giảm chiều PCA (14 cột so với 9 thành phần; khớp bản nháp của Phi) | `e_04_so_sanh_giam_chieu.csv`, `b_04_pca_phuong_sai.csv` |
| **Bảng 4.6** | 4.5 | Chỉ số chọn k, đối chiếu 5 cụm k-means với `Load_Type` và hồ sơ phân cụm theo ngày | `f_01_chon_k.csv` đến `f_06_ho_so_cum_ngay.csv` |
| *(Bổ sung 4.1.4)* | 4.1.4 | Phương sai giải thích từng thành phần PCA và xếp hạng thông tin tương hỗ *(chèn số liền mạch nếu đưa thành bảng riêng ở T018)* | `b_04_pca_phuong_sai.csv`, `b_05_xep_hang_thuoc_tinh.csv` |
| *(Bổ sung 4.3)* | 4.3 | Cặp thuộc tính số tương quan cao và thử nghiệm giữ/bỏ cặp tương quan cao *(chèn số liền mạch nếu đưa thành bảng riêng ở T018)* | `d_02_tuong_quan.csv`, `g_14_thu_bo_cot_tuong_quan_cao.csv` |
| **Bảng 5.1** | 5.2.1 | So sánh các mô hình phân lớp trên tập kiểm tra (7.008 bản ghi) | `g_01_phan_lop_tung_lop.csv`, `e_01_phan_lop_cv.csv` |
| **Bảng 5.2** | 5.2.1 | Precision, Recall và F1 theo từng lớp của mô hình Cây quyết định | `g_01_phan_lop_tung_lop.csv` |
| **Bảng 5.3** | 5.2.2 | Kết quả hồi quy `Usage_kWh` (bản đủ cột và bản đối chứng bỏ 4 cột vật lý) | `g_03_hoi_quy_kiem_tra.csv`, `g_04_hoi_quy_bo_cot_vat_ly.csv` |
| **Bảng 5.4** | 5.3.1 | Các cặp lớp bị nhầm lẫn nhiều nhất của Cây quyết định trên tập kiểm tra | `g_02_cap_nham_lan.csv`, `g_15_du_doan_phan_lop_tap_kiem_tra.csv` |
| **Bảng 5.5** | 5.3.2 | Độ chính xác phân lớp theo giờ trong ngày và theo loại ngày | `g_05_loi_phan_lop_theo_gio.csv`, `g_06_loi_phan_lop_theo_loai_ngay.csv` |
| **Bảng 5.6** | 5.3.3 | Tỉ lệ lớp theo tháng ở khung 12–18h, 18–24h và độ chính xác theo giai đoạn | `b_08_ti_le_lop_theo_thang_va_khung_gio.csv`, `g_10_loi_phan_lop_theo_thang.csv`, `g_13_diem_tung_fold.csv` |
| **Bảng 5.7** | 5.3.3 | Tỉ lệ nhãn thật – nhãn dự đoán và vị trí cặp nhầm lẫn theo khung giờ trên tập kiểm tra | `g_11_ti_le_lop_that_va_doan_theo_khung_gio.csv`, `g_12_cap_nham_lan_theo_khung_gio.csv` |
| **Bảng 5.8** | 5.3.4 | Kết quả thử nghiệm điều chỉnh Cây quyết định (trọng số lớp cân bằng, đặc trưng trễ) | `g_09_thu_dieu_chinh_phan_lop.csv` |
| **Bảng 7.1** | 7.1 | Danh sách thành viên và phân công vai trò Nhóm 18 | `docs/PROJECT_RECORDS.md` (Phụ lục A) |
| **Bảng 7.2** | 7.2 | Kế hoạch và các mốc thời gian nội bộ (M0 – M8) | `docs/PROJECT_RECORDS.md` (Phụ lục B) |
| **Bảng 7.3** | 7.5 | Quản lý rủi ro chính và biện pháp xử lý | `docs/PROJECT_RECORDS.md` (Phụ lục B) |
| **Phụ lục A** | Phụ lục | Phiếu đăng ký nhóm và đề tài | `docs/PROJECT_RECORDS.md` |
| **Phụ lục B** | Phụ lục | Kế hoạch, phân công, nhật ký tiến độ hằng tuần và bảng rủi ro | `docs/PROJECT_RECORDS.md` |
| **Phụ lục C** | Phụ lục | Bảng tự đánh giá đóng góp cá nhân (tổng 100%, cả nhóm xác nhận) | `docs/PROJECT_RECORDS.md` |
| **Phụ lục D** | Phụ lục / 5.1 | Bảng ca kiểm thử hệ thống và mô hình (`KT01`–`KT12`) | `docs/TESTCASES.md` |
| **Phụ lục E** | Phụ lục | Khai báo công cụ AI và mục đích sử dụng (yêu cầu của đề; mỗi thành viên tự khai trung thực) | Cả nhóm tự điền trước khi nộp |
| **Phụ lục F** | Phụ lục | Hướng dẫn chạy mã (`python run_all.py`) và bảng truy vết hình/bảng *(quy ước nhóm tự bổ sung, không phải yêu cầu bắt buộc của đề)* | `README.md`, `docs/trace_huan.md` |

### 2.2 Kiểm kê đủ 37 tệp bảng CSV trong `results/tables/`

- **Khối B (9 tệp):** `b_01_chat_luong_truoc.csv`, `b_02_chat_luong_sau.csv`, `b_03_kiem_ro_ri.csv`, `b_04_pca_phuong_sai.csv`, `b_05_xep_hang_thuoc_tinh.csv`, `b_06_ti_le_lop_theo_khung_gio.csv`, `b_07_ti_le_lop_theo_thu.csv`, `b_08_ti_le_lop_theo_thang_va_khung_gio.csv`, `b_09_thong_ke_mo_ta.csv`.
- **Khối D (3 tệp):** `d_01_luat_ket_hop.csv`, `d_02_tuong_quan.csv`, `d_03_luat_tren_tap_kiem_tra.csv`.
- **Khối E (4 tệp):** `e_01_phan_lop_cv.csv`, `e_02_hoi_quy_cv.csv`, `e_03_chinh_tham_so.csv`, `e_04_so_sanh_giam_chieu.csv`.
- **Khối F (6 tệp):** `f_01_chon_k.csv`, `f_02_cum_va_load_type.csv`, `f_03_tam_cum.csv`, `f_04_chon_k_ngay.csv`, `f_05_cum_ngay_theo_thang.csv`, `f_06_ho_so_cum_ngay.csv`.
- **Khối G (15 tệp):** `g_01_phan_lop_tung_lop.csv`, `g_02_cap_nham_lan.csv`, `g_03_hoi_quy_kiem_tra.csv`, `g_04_hoi_quy_bo_cot_vat_ly.csv`, `g_05_loi_phan_lop_theo_gio.csv`, `g_06_loi_phan_lop_theo_loai_ngay.csv`, `g_07_do_quan_trong_phan_lop.csv`, `g_08_do_quan_trong_hoi_quy_bo_cot_vat_ly.csv`, `g_09_thu_dieu_chinh_phan_lop.csv`, `g_10_loi_phan_lop_theo_thang.csv`, `g_11_ti_le_lop_that_va_doan_theo_khung_gio.csv`, `g_12_cap_nham_lan_theo_khung_gio.csv`, `g_13_diem_tung_fold.csv`, `g_14_thu_bo_cot_tuong_quan_cao.csv`, `g_15_du_doan_phan_lop_tap_kiem_tra.csv`.

---

## 3. Danh mục từ viết tắt

| Từ viết tắt | Tiếng Anh / Đầy đủ | Ý nghĩa tiếng Việt |
|---|---|---|
| **AI** | Artificial Intelligence | Trí tuệ nhân tạo |
| **CI** | Continuous Integration | Tích hợp liên tục (kiểm thử tự động trên GitHub Actions) |
| **CO2** | Carbon Dioxide | Khí các-bon đi-ô-xít (lượng phát thải đo bằng tấn `tCO2`) |
| **CRISP-DM** | Cross-Industry Standard Process for Data Mining | Quy trình chuẩn liên ngành cho khai phá dữ liệu (6 pha) |
| **CSV** | Comma-Separated Values | Tệp dữ liệu dạng bảng phân tách bằng dấu phẩy |
| **CV** | Cross-Validation | Kiểm định chéo (nhóm dùng 5 lần trên tập huấn luyện) |
| **EDA** | Exploratory Data Analysis | Phân tích khám phá dữ liệu |
| **F1 / F1 macro** | F1-score / Macro-averaged F1 | Trung bình điều hòa giữa Precision và Recall; trung bình không trọng số giữa các lớp |
| **HSCS** | — | Hệ số công suất (Power Factor, đơn vị `%`) |
| **IEEE** | Institute of Electrical and Electronics Engineers | Chuẩn trích dẫn tài liệu tham khảo IEEE |
| **IQR** | Interquartile Range | Khoảng tứ phân vị (`Q3 − Q1`) |
| **k-NN** | k-Nearest Neighbors | Thuật toán k láng giềng gần nhất |
| **kVarh** | Kilovolt-ampere reactive hour | Đơn vị đo công suất phản kháng tích lũy theo giờ |
| **kWh** | Kilowatt-hour | Kilô-oát giờ, đơn vị đo điện năng tác dụng tiêu thụ |
| **MAE** | Mean Absolute Error | Sai số tuyệt đối trung bình (đơn vị `kWh`) |
| **MI** | Mutual Information | Thông tin tương hỗ dùng xếp hạng thuộc tính |
| **NSM** | Number of Seconds from Midnight | Số giây tính từ nửa đêm (`0` đến `85.500` giây) |
| **PCA** | Principal Component Analysis | Phân tích thành phần chính (giảm chiều dữ liệu) |
| **PF** | Power Factor | Hệ số công suất (dòng trễ pha / dòng sớm pha) |
| **PR** | Pull Request | Yêu cầu hợp nhất mã nguồn trên GitHub |
| **R²** | Coefficient of Determination | Hệ số xác định đánh giá mô hình hồi quy |
| **RMSE** | Root Mean Squared Error | Căn bậc hai của trung bình bình phương sai số (đơn vị `kWh`) |
| **SHA-256** | Secure Hash Algorithm 256-bit | Hàm băm mật mã kiểm tra toàn vẹn tệp dữ liệu gốc |
| **tCO2** | Tonnes of CO2 | Tấn khí CO2 phát thải |
| **UCI** | University of California, Irvine | Kho dữ liệu học máy UCI (UCI Machine Learning Repository) |

---

## 4. Tài liệu tham khảo (chuẩn IEEE nhất quán)

> **Quy tắc trích dẫn trong thân bài:** Ghi số thứ tự trong ngoặc vuông `[1]`, `[2]`, … ngay sau câu hoặc bảng/hình có sử dụng nguồn. **Không đưa tài liệu chưa đọc/chưa dùng.**
> **Lưu ý soát trước khi xuất cuối (T018):** Các mục `[3]`, `[4]`, `[5]` phải đối chiếu trực tiếp với slide học phần; **mục nào nhóm chưa đọc hoặc không có trong slide thì xóa khỏi danh mục** (không giữ lại cho đủ số).

1. **[1]** UCI Machine Learning Repository, *Steel Industry Energy Consumption Dataset*, năm phát hành: `UNKNOWN`. [Online]. Available: https://archive.ics.uci.edu/static/public/851/steel+industry+energy+consumption.zip (ngày truy cập trang nguồn: `UNKNOWN`; tệp dữ liệu được tải về kiểm tra ở T001 và chốt SHA-256 trong `src/config.py`).
2. **[2]** C. Shearer, "The CRISP-DM model: The new blueprint for data mining," *Journal of Data Warehousing*, vol. 5, no. 4, pp. 13–22, 2000.
3. **[3]** J. Han, M. Kamber, and J. Pei, *Data Mining: Concepts and Techniques*, 3rd ed. Waltham, MA, USA: Morgan Kaufmann, 2012. *(`NOT VERIFIED` — cần đối chiếu slide học phần ở T018; nếu chưa đọc hoặc không có trong slide thì xóa)*
4. **[4]** S. Russell and P. Norvig, *Artificial Intelligence: A Modern Approach*, 4th ed. Hoboken, NJ, USA: Pearson, 2022. *(`NOT VERIFIED` — cần đối chiếu slide học phần ở T018; nếu chưa đọc hoặc không có trong slide thì xóa)*
5. **[5]** Lê Văn Phùng và Quách Xuân Trưởng *(tên tác giả `NOT VERIFIED`)*, *Giáo trình Khai phá dữ liệu* *(tên sách, năm xuất bản `2017` và nhà xuất bản đều `NOT VERIFIED`)* — ghi theo dàn ý sơ bộ; **cần đối chiếu trực tiếp slide học phần ở T018, nếu không xác minh được hoặc chưa đọc thì xóa**.
6. **[6]** F. Pedregosa *et al.*, "Scikit-learn: Machine learning in Python," *Journal of Machine Learning Research*, vol. 12, pp. 2825–2830, 2011. [Online]. Available: https://scikit-learn.org/ (thư viện dùng trong mã nguồn: `scikit-learn 1.9.1`).
7. **[7]** S. Raschka, "MLxtend: Providing machine learning and data science utilities and extensions to Python's scientific computing stack," *Journal of Open Source Software*, vol. 3, no. 24, p. 638, Apr. 2018. [Online]. Available: https://rasbt.github.io/mlxtend/ (thư viện dùng trong mã nguồn: `mlxtend 0.25.0`).
8. **[8]** C. R. Harris *et al.*, "Array programming with NumPy," *Nature*, vol. 585, pp. 357–362, Sep. 2020. (`numpy 2.5.5`).
9. **[9]** W. McKinney, "Data structures for statistical computing in Python," in *Proc. 9th Python in Science Conf. (SciPy)*, Austin, TX, USA, 2010, pp. 56–61. (`pandas 3.1.1`).
10. **[10]** J. D. Hunter, "Matplotlib: A 2D graphics environment," *Computing in Science & Engineering*, vol. 9, no. 3, pp. 90–95, May–Jun. 2007. (`matplotlib 3.11.2`).

---

## 5. Checklist định dạng Google Docs và kiểm trước khi nộp (Mã 7.1)

### 5.1 Thiết lập trang và kiểu chữ trên Google Docs
- [ ] **Khổ giấy:** A4 (21,0 × 29,7 cm), hướng dọc (*Portrait*).
- [ ] **Căn lề:** Lề trái `3,0 cm`; lề trên, dưới, phải `2,0 cm` *(quy ước nhóm để thống nhất trình bày khi in/đóng quyển, không phải yêu cầu bắt buộc của đề)*.
- [ ] **Phông chữ & cỡ chữ:** `Times New Roman`, cỡ **13 pt** cho toàn bộ nội dung chính; đoạn mã hoặc tên cột giữ nhất quán (`Consolas`/`Courier New` 11 pt hoặc in nghiêng/nền nhạt).
- [ ] **Giãn dòng & đoạn:** Giãn dòng **1,3** (*Line spacing = 1.3*), khoảng cách sau đoạn `6 pt`, căn đều hai bên (*Justify*).
- [ ] **Hệ thống tiêu đề (Heading):**
  - `Heading 1` (Chương): IN HOA, đậm, cỡ 14–15 pt, ngắt trang mới (*Page break*) trước mỗi chương.
  - `Heading 2` (Mục `x.y`): Đậm, cỡ 13–14 pt.
  - `Heading 3` (Tiểu mục `x.y.z`): Đậm nghiêng, cỡ 13 pt.
- [ ] **Độ dài phần thân:** Đảm bảo đúng **20–30 trang** (mục tiêu khoảng 26 trang, **không tính** trang bìa, mục lục, danh mục, tài liệu tham khảo và phụ lục).

### 5.2 Trang bìa, mục lục và đánh số trang
- [ ] **Trang bìa** đủ thông tin: Tên trường, Khoa, Học phần (*Phân tích và trực quan hóa dữ liệu — 004759*), Tên đề (*Đề 2 — Phân loại chế độ phụ tải của khách hàng công nghiệp*), Lớp `D18CNPM1`, Nhóm `18`, danh sách 3 thành viên + MSSV, tên giảng viên (điền khi xác nhận), năm học.
- [ ] **Phần mở đầu** có đủ: Mục lục (tự động cập nhật số trang), Danh mục hình (Mục 1), Danh mục bảng (Mục 2), Danh mục từ viết tắt (Mục 3).
- [ ] **Đánh số trang:** Trang bìa không đánh số; phần mở đầu đánh số La Mã (`i, ii, ...`); từ Chương 1 đến hết đánh số Ả Rập (`1, 2, ...`), căn giữa hoặc góc phải chân trang.

### 5.3 Định dạng hình, bảng và số liệu
- [ ] **Hình ảnh:** Đủ **≥ 8 hình thuộc ≥ 4 loại** (hiện có 13 hình `c_01`–`c_13` thuộc 5 loại); mọi hình sắc nét, căn giữa, chú thích đặt **dưới hình** (*Hình x.y. ...*), đều được nhắc trong văn bản và có ít nhất 1 nhận xét rút ra.
- [ ] **Bảng biểu:** Tiêu đề đặt **trên bảng** (*Bảng x.y. ...*); hàng tiêu đề in đậm, nền xám nhạt, bật lặp hàng tiêu đề nếu bảng sang trang; chữ căn trái, số căn phải; không để bảng tràn lề.
- [ ] **Số liệu & ngôn ngữ:** Dùng **dấu phẩy thập phân** (`0,746`, `18,17 kWh`) và dấu chấm phân tách hàng nghìn (`35.040`, `7.008`) nhất quán trong toàn bộ văn bản; soát lại không còn chỗ `[chờ …]`, `[…]` hoặc nhãn `UNKNOWN`/`NOT VERIFIED` chưa giải thích rõ.
- [ ] **Trích dẫn:** Mọi nguồn dữ liệu, tài liệu và thư viện trích dẫn nhất quán chuẩn **IEEE** (`[1]`–`[10]`), khớp danh mục ở Mục 4.

### 5.4 Phụ lục, xuất tệp và đóng gói nộp bài
- [ ] **Phụ lục đủ A–F** *(A–D là 4 mẫu biểu của đề; E là yêu cầu khai báo AI của đề; F là quy ước nhóm tự bổ sung, không phải yêu cầu bắt buộc của đề)*:
  - Phụ lục A: Phiếu đăng ký nhóm và đề tài (`docs/PROJECT_RECORDS.md`).
  - Phụ lục B: Kế hoạch, phân công, nhật ký tuần, bảng rủi ro (`docs/PROJECT_RECORDS.md`).
  - Phụ lục C: Bảng tự đánh giá đóng góp tổng 100%, **cả 3 thành viên xác nhận**.
  - Phụ lục D: Bảng ca kiểm thử `KT01`–`KT12` (`docs/TESTCASES.md`).
  - Phụ lục E: **Khai báo công cụ AI** và mục đích sử dụng (yêu cầu của đề; mỗi thành viên tự khai đúng thực tế).
  - Phụ lục F *(quy ước nhóm)*: Hướng dẫn chạy mã (`README.md`) và bảng truy vết hình/bảng (`docs/trace_huan.md`).
- [ ] **Xuất đủ 2 định dạng:** Tải từ Google Docs ra cả **PDF** và **DOCX**; mở kiểm tra lại bản PDF và DOCX để chắc chắn không vỡ bảng, không rớt tiêu đề bảng/hình sang trang khác, mục lục đúng số trang.
- [ ] **Đóng gói tệp nén `D18CNPM1_Nhom18_De2.zip`:** Gồm báo cáo (`PDF` + `DOCX`), mã nguồn (`src/`, `run_all.py`, `notebooks/`, `tests/`, `README.md`, `requirements.txt`), dữ liệu sạch (`data/clean/steel_clean.csv`) + từ điển dữ liệu (`docs/DATA_DICTIONARY.md`), slide thuyết trình (10–12 trang), hồ sơ làm việc nhóm.
- [ ] **Kiểm tra tái lập cuối cùng:** Chạy lại `python run_all.py`, `python -m pytest`, `python scripts\doctor.py` không có lỗi trước khi nén nộp (hạn nội bộ `05/01/2027`, trước buổi báo cáo tối thiểu 2 ngày).
