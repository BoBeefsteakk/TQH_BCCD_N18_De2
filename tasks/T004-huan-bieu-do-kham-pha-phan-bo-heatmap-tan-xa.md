---
id: T004
title: Biểu đồ khám phá (phân bố, heatmap, tán xạ, tương quan)
phase: P2
checklist: 3.1,3.2
owner: huan
status: review
due: 04/12/2026
files: src/viz.py,notebooks/huan_eda.ipynb
depends: T002
---
# T004 — Biểu đồ khám phá (phân bố, heatmap, tán xạ, tương quan)

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Cài đặt plot_distribution, plot_heatmap_hour_weekday, plot_scatter, plot_corr_matrix; sinh hình vào results/figures; mỗi hình có tiêu đề, nhãn trục, đơn vị, một nhận xét trong docs/trace_huan.md.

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
**Đã làm (03/12/2026)** trong `src/viz.py`, `notebooks/huan_eda.ipynb`, `docs/trace_huan.md`, `results/figures/` và `tests/test_huan_viz.py`:
- Cài đặt đủ 4 hàm khám phá trong `src/viz.py` (chỉ dùng Matplotlib, NumPy, Pandas; giữ nguyên đúng chữ ký hàm theo `tests/test_interfaces.py`; giữ nguyên stub `plot_confusion_matrix` cho T009):
  - `plot_distribution(df, column, by=None)`: hỗ trợ vẽ histogram đơn lẻ, histogram + boxplot so sánh nhóm (≤ 4 nhóm như `Load_Type`) và boxplot + đường trung bình theo thứ trong tuần (`Day_of_week`).
  - `plot_heatmap_hour_weekday(df)`: bản đồ nhiệt 2×2 giờ (0–23h) × thứ (Thứ 2–CN) gồm điện năng tiêu thụ trung bình (kWh) và tỉ lệ từng chế độ `Light_Load`, `Medium_Load`, `Maximum_Load` (%).
  - `plot_scatter(df, x, y, hue=None)`: biểu đồ tán xạ hai biến có tô màu theo nhóm và hiển thị hệ số tương quan Pearson `r`.
  - `plot_corr_matrix(df)`: ma trận tương quan Pearson các thuộc tính số (khớp tập cột với `src/assoc.correlation_columns` và bảng `d_02_tuong_quan.csv`).
- Sinh 6 biểu đồ (thuộc 3 loại: phân bố/so sánh nhóm, thời gian, quan hệ/tương quan; đủ tiêu đề, nhãn trục, đơn vị; kích thước đều < 600 KB) vào `results/figures/`:
  - `c_01_phan_bo_usage_kwh_theo_load_type.png` (101,9 KB)
  - `c_02_phan_bo_usage_kwh_theo_thu.png` (74,6 KB)
  - `c_03_heatmap_gio_thu.png` (153,7 KB)
  - `c_04_tan_xa_phan_khang_tre_dien_nang.png` (549,0 KB)
  - `c_05_tan_xa_phan_khang_som_dien_nang.png` (267,6 KB)
  - `c_06_ma_tran_tuong_quan.png` (157,0 KB)
- Ghi đầy đủ bảng truy vết kèm nhận xét số liệu cho cả 6 hình trong `docs/trace_huan.md`.
- Tạo `notebooks/huan_eda.ipynb` chỉ gọi các hàm từ `src/data_prep.py` và `src/viz.py` (đã xóa sạch output).
- Thêm 6 unit test trong `tests/test_huan_viz.py` chạy độc lập bằng dữ liệu tổng hợp (không phụ thuộc `data/raw/steel.csv`).

**Lệnh kiểm tra đã chạy:**
- `python scripts\tasks.py check` → Đã kiểm 14 task, 0 lỗi.
- `python scripts\doctor.py` → Đạt 15, cảnh báo 0, lỗi 0.
- `python -m pytest` → 69 passed, 0 failed (trong đó có 6 test mới ở `tests/test_huan_viz.py`).

**Lưu ý cho Phi:**
- Khi merge xong, Phi có thể nối 4 hàm khối C này vào `run_all.py` (thuộc quyền sở hữu của Phi) để `python run_all.py` tái sinh trọn bộ 6 hình `c_01`..`c_06` tự động.
- Hàm `plot_confusion_matrix` và biểu đồ độ quan trọng thuộc tính sẽ hoàn thiện ở task **T009** (đủ mốc ≥ 8 hình thuộc ≥ 4 loại của đề).
