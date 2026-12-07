---
id: T008
title: Phân cụm k-means
phase: P3
checklist: 4.3
owner: viet
status: review
due: 11/12/2026
files: src/clustering.py
depends: T002
---
# T008 — Phân cụm k-means

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
choose_k bằng khuỷu tay và silhouette, fit_clusters với config.SEED, đối chiếu cụm với Load_Type.

## Đầu vào cần đọc
- `TEAM.md`, `docs/<TÊN>.md`, `docs/CONVENTIONS.md`, `src/config.py`
- (thêm file/mục cụ thể cho task này)

## Không được làm
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thiếu thông số thì ghi vào task và báo Phi.

## Xong khi
- (tiêu chí kiểm được: test nào xanh, hình/bảng nào phải có trong `results/`)
- `python -m pytest` không có test đỏ.

## Kết quả (người làm điền)
**Đã làm (07/12/2026)** trong `src/clustering.py` (giữ nguyên chữ ký 3 hàm stub):
- `choose_k(x)`: k-means cho k từ `KMEANS_K_MIN` đến `KMEANS_K_MAX` (`SEED`, `N_KMEANS_INIT`), trả bảng `(k, inertia, silhouette)`. Silhouette tính trên toàn bộ dòng, không lấy mẫu con (để không phải thêm thông số).
- `fit_clusters(x, k)`; `crosstab_with_load_type(labels, load_type)`: bảng đếm cụm × lớp (thứ tự `LOAD_CLASSES`), thêm tổng, lớp chiếm nhiều nhất và tỉ lệ của nó.
- Thêm: `standardize` (chuẩn hóa khớp trên train), `best_k` (luật chọn k), `crosstab_with_groups`, `cluster_means` (trung bình cụm theo đơn vị gốc), `daily_profiles` (mỗi ngày một hồ sơ 96 mốc `Usage_kWh`, bỏ ngày thiếu mốc), `daily_profile_by_hour`, và `analyze(train)` trả 6 bảng để nối vào `run_all.py`.
- **Cách chọn k** (ghi rõ vì Chương 5 chưa có tài liệu): lấy k có silhouette lớn nhất; inertia (khuỷu tay) chỉ để đối chiếu vì điểm gãy phải nhìn bằng mắt. Luật này mình tự đặt, **Phi xem có chốt không**.
- Test: `tests/test_viet_cluster.py` (5 test, dữ liệu tổng hợp). `python -m pytest`: 77 passed.

**Số liệu trên dữ liệu thật** (chạy tay `clustering.analyze(train)`, train là 28.032 dòng đầu; khoảng 110 giây, phần lớn là tính silhouette). Chưa có trong `results/` nên **chưa dùng cho báo cáo** cho tới khi `run_all.py` sinh bảng.

1. **Theo mốc 15 phút** (5 cột `FEATURE_COLS_NUMERIC`, đã chuẩn hóa). Silhouette k=2..6: 0,509 / 0,533 / 0,524 / **0,544** / 0,516; từ k=7 dưới 0,43. Inertia giảm mạnh tới k=3 (74.116 → 39.458 → 27.295 → 21.299) nên khuỷu tay ở khoảng k=3; luật silhouette chọn **k=5**.
   Đối chiếu Load_Type (k=5): cụm ban đêm (NSM trung bình khoảng 4h, 9.352 dòng) **100% Light**; cụm khuya (khoảng 23h, 1.570 dòng) 58% Light; cụm ban ngày có công suất phản kháng trễ cao (40,2 kVarh, khoảng 13h) 52% Maximum; hai cụm buổi chiều còn lại lẫn Medium với Maximum hoặc Light (độ thuần 48%, 51%). Cụm tách được **Light khỏi phần còn lại, không tách được Medium và Maximum**, trùng chỗ mô hình phân lớp nhầm nhiều nhất (g_02).
2. **Theo ngày** (210 ngày thường của train, hồ sơ 96 mốc `Usage_kWh`; bỏ cuối tuần vì khác biệt ngày thường và cuối tuần đã rõ ở b_07 và sẽ lấn át). Silhouette thấp (cao nhất 0,287 ở **k=3**): cấu trúc cụm yếu.
   - Cụm "tiêu thụ cao" (69 ngày) chứa 32 trong 43 ngày thường tháng 1, 2 nhưng cũng có 37 ngày từ tháng 3 đến 10. Cụm "bình thường" 127 ngày, phần lớn tháng 3 đến 10. Cụm thứ ba là 14 ngày thường tiêu thụ rất thấp (nghỉ hoặc dừng máy).
   - Hồ sơ theo giờ của hai cụm lớn **cùng hình dạng**: đỉnh 9–11h và 14–16h, buổi tối thấp hơn buổi chiều (cụm cao: 14h 93,3 kWh, 19h 79,6 kWh). Hai cụm chỉ khác **mức**, rõ nhất ban đêm (0h: 18,3 so với 4,5 kWh).

**Trả lời gợi ý của Phi (hai kiểu lịch theo mùa):** phân cụm trên điện năng **không tách được** hai kiểu lịch của b_08. Ngày tháng 1, 2 có nghiêng về cụm tiêu thụ cao, nhưng đó là khác biệt về mức; giờ cao điểm của điện năng không dời sang buổi tối. Trong khi đó, theo b_08, Maximum_Load chuyển từ 12–18h sang 18–24h ở tháng 11 đến 2. Vậy chỗ dịch chuyển nằm ở **cách gán nhãn Load_Type**, không ở hành vi tiêu thụ. Giả thuyết (chưa có nguồn, **không đưa vào báo cáo như sự thật**): nhãn được gán theo khung giờ biểu giá điện đổi theo mùa. Điều này cũng giải thích vì sao các điều chỉnh ở g_09 không cải thiện tập kiểm tra.

**Còn dở, cần Phi:**
- Đặt tên 6 bảng trong `src/config.py` và nối vào `run_all.py`. Đề xuất theo đúng thứ tự khóa của `analyze`: `f_01_chon_k.csv` (`chon_k`), `f_02_cum_va_load_type.csv` (`cum_load_type`), `f_03_tam_cum.csv` (`tam_cum`), `f_04_chon_k_ngay.csv` (`chon_k_ngay`), `f_05_cum_ngay_theo_thang.csv` (`cum_ngay_theo_thang`), `f_06_ho_so_cum_ngay.csv` (`ho_so_cum_ngay`).
- Chốt luật chọn k (silhouette lớn nhất) và việc chỉ lấy ngày thường cho phân cụm theo ngày (chuỗi `"Weekday"` đang viết thẳng trong `analyze`; muốn đưa vào config thì báo mình).
- Hình khuỷu tay, silhouette và hồ sơ cụm ngày thuộc T009 (Huấn): bảng f_01, f_04, f_06 đủ để vẽ.
