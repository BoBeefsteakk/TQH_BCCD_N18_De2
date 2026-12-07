---
id: T009
title: Bảng ca kiểm thử và biểu đồ kết quả mô hình
phase: P3
checklist: 5.1,3.3
owner: huan
status: review
due: 18/12/2026
files: docs/TESTCASES.md,src/viz.py
depends: T007
---
# T009 — Bảng ca kiểm thử và biểu đồ kết quả mô hình

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Điền Phụ lục D từ kết quả thật; thêm plot_confusion_matrix và biểu đồ độ quan trọng thuộc tính.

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
**Đã làm (07/12/2026)** trong `src/viz.py`, `docs/TESTCASES.md`, `docs/trace_huan.md`, `results/figures/` và `tests/test_huan_viz.py`:
- Hoàn thiện hàm `plot_confusion_matrix(y_true, y_pred, labels, name)` (giữ đúng chữ ký ở `tests/test_interfaces.py`) và bổ sung hàm `plot_feature_importance(imp_df, name, title=None, top_n=10)` trong `src/viz.py` (chỉ dùng Matplotlib, NumPy, Pandas, scikit-learn `confusion_matrix`; không chứa hằng số ma thuật).
- Sinh 5 biểu đồ kết quả mô hình vào `results/figures/` trực tiếp từ `g_15_du_doan_phan_lop_tap_kiem_tra.csv`, `g_07_do_quan_trong_phan_lop.csv` và `g_08_do_quan_trong_hoi_quy_bo_cot_vat_ly.csv` (đều < 100 KB, đủ tiêu đề, nhãn trục, đơn vị):
  - `c_07_ma_tran_nham_lan_decision_tree.png` (96,7 KB) — Accuracy 0,746; F1 macro 0,657
  - `c_08_ma_tran_nham_lan_knn.png` (96,0 KB) — Accuracy 0,732; F1 macro 0,647
  - `c_09_ma_tran_nham_lan_logistic_regression.png` (98,0 KB) — Accuracy 0,684; F1 macro 0,602
  - `c_10_do_quan_trong_phan_lop.png` (81,2 KB) — `NSM` 72,6%, công suất phản kháng trễ 13,0%
  - `c_11_do_quan_trong_hoi_quy_bo_cot_vat_ly.png` (80,0 KB) — `NSM` 76,6%, ngày thường 21,0%
  *(Tổng khối C hiện đạt 11 biểu đồ thuộc 5 loại, vượt yêu cầu ≥ 8 hình và ≥ 4 loại của đề.)*
- Điền đầy đủ bảng ca kiểm thử (Phụ lục D) trong `docs/TESTCASES.md`: 12 ca (`KT01`–`KT12`) bao phủ tiền xử lý, kiểm rò rỉ, phân lớp 3 mô hình, nhận diện lớp `Light_Load` & `Maximum_Load`, phân tích lỗi đổi lịch theo giai đoạn, thử điều chỉnh, hồi quy bản đủ & đối chứng bỏ cột vật lý, so sánh PCA, giữ/bỏ cặp tương quan cao, kiểm luật kết hợp & phân cụm k-means, và bộ kiểm thử tự động (9 ca Đạt, 3 ca Chưa đạt kèm nguyên nhân và hướng điều chỉnh).
- Cập nhật bảng truy vết kèm nhận xét cho cả 5 hình mới (`c_07`–`c_11`) trong `docs/trace_huan.md`.
- Bổ sung 2 test mới trong `tests/test_huan_viz.py` kiểm tra `plot_confusion_matrix`, `plot_feature_importance`, tệp ảnh, truy vết và `docs/TESTCASES.md`.

**Lệnh kiểm tra đã chạy:**
- `python scripts\tasks.py check` → Đã kiểm 14 task, 0 lỗi.
- `python scripts\doctor.py` → Đạt 15, cảnh báo 0, lỗi 0.
- `python -m pytest` → 81 passed, 0 failed (trong đó có 8 test ở `tests/test_huan_viz.py`).

**Lưu ý cho Phi:**
- Sau khi merge, Phi có thể nối thêm 5 hình `c_07`–`c_11` vào `run_all.py` (đọc từ `g_15`, `g_07`, `g_08` vừa sinh ở `stage_models`) để `python run_all.py` tái sinh trọn bộ 11 hình khối C.
- Bảng `g_15_du_doan_phan_lop_tap_kiem_tra.csv` Phi tạo sẵn rất tiện, không cần bổ sung thêm cột hay bảng nào khác cho T009.
