---
id: T010
title: So sánh có và không giảm chiều (PCA) cho phân lớp và hồi quy
phase: P3
checklist: 4.2
owner: viet
status: review
due: 11/12/2026
files: src/reduce.py
depends: T006,T007
---
# T010 — So sánh có và không giảm chiều (PCA) cho phân lớp và hồi quy

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Chuyển từ T007 (Phi chuyển việc cho Việt, 19/11/2026). Sau khi T006 xong: viết `compare_with_reduction(...)` trong `src/reduce.py` huấn luyện lại cùng 3 mô hình phân lớp và 2 mô hình hồi quy trên đặc trưng sau PCA (khớp chỉ trên train, `config.PCA_VARIANCE`), cùng tập chia và cùng độ đo như bản gốc; trả bảng có/không giảm chiều (F1 macro, accuracy; RMSE, MAE, R²). Dùng hàm có sẵn: `data_prep.make_features`, `models.train_classifiers`, `models.train_regressors`, `evaluate.*`. Không sửa các file đó; thiếu gì ghi vào task và báo Phi. Phi nối một dòng vào `run_all.py` để sinh bảng `e_04`.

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
**Đã làm (07/12/2026)** trong `src/reduce.py`: `compare_with_reduction(train, test) -> DataFrame`.
- Mỗi bài toán (`cls`: Load_Type, `reg`: Usage_kWh): đặc trưng từ `data_prep.make_features`; bản PCA dùng `pca_reduce` (chuẩn hóa và PCA khớp chỉ trên train, `PCA_VARIANCE`). Cả hai bản cùng tune bằng `models.train_classifiers` / `models.train_regressors` (lưới và CV của config), đo trên tập kiểm tra bằng `evaluate.classification_report_table` / `evaluate.regression_report`. Không sửa file của Phi.
- Bảng: mỗi (bài toán, đầu vào, mô hình) một dòng; cột `bai_toan, dau_vao, so_cot, mo_hinh, tham_so_tot_nhat, f1_macro_cv, f1_macro, accuracy, rmse_cv, mae, rmse, r2` (cột không áp dụng để trống).
- Test: thêm `test_compare_with_reduction_table_shape` vào `tests/test_viet_reduce.py`. `python -m pytest`: 77 passed.
- Kiểm chéo: các dòng `khong_giam_chieu` trùng đúng g_01, g_03 hiện có (F1 macro 0,6572 / 0,6467 / 0,6019; RMSE 1,043 và 9,331), tức là cùng tập chia, cùng độ đo.

**Số liệu trên dữ liệu thật** (chạy tay, khoảng 23 giây; **chưa dùng cho báo cáo** cho tới khi `run_all.py` sinh e_04). PCA: 14 cột còn 9 thành phần.

| Bài toán | Mô hình | Không giảm chiều | PCA |
|---|---|---|---|
| Phân lớp | Cây quyết định | F1 0,657, acc 0,746 (CV 0,867) | F1 0,618, acc 0,699 (CV 0,783) |
| Phân lớp | k-NN | F1 0,647, acc 0,732 (CV 0,809) | F1 0,647, acc 0,734 (CV 0,823) |
| Phân lớp | Hồi quy logistic | F1 0,602, acc 0,684 (C=0,1) | F1 0,586, acc 0,665 (C=10) |
| Hồi quy | Cây hồi quy | RMSE 1,04, MAE 0,46, R² 0,999 | RMSE 4,92, MAE 2,32, R² 0,975 |
| Hồi quy | Tuyến tính | RMSE 9,33, MAE 6,88, R² 0,912 | RMSE 8,96, MAE 6,84, R² 0,918 |

Nhận xét: PCA làm cây kém đi (cây cắt theo từng trục, mà thành phần chính trộn NSM với các cột điện nên mất các ngưỡng rõ kiểu "trước 6h"); k-NN gần như không đổi vì khoảng cách trên 9 thành phần xấp xỉ khoảng cách trên 14 cột đã chuẩn hóa; hồi quy tuyến tính tốt lên chút ít vì bỏ 5 thành phần cuối có tác dụng như làm trơn. Với 14 cột và 28.032 dòng, giảm chiều không cần cho tốc độ; nên giữ bản không giảm chiều.

**Giới hạn (ghi vào báo cáo):** PCA khớp một lần trên cả train trước khi chia fold, nên điểm CV của bản PCA có thấy phân phối (không thấy nhãn) của fold kiểm định. Điểm tập kiểm tra không bị ảnh hưởng. Muốn sạch hoàn toàn thì phải đặt PCA vào Pipeline trong `models.tune` (file của Phi), mình không tự sửa.

**Còn dở, cần Phi:** thêm tên bảng `e_04` vào `src/config.py` và một dòng vào `run_all.py`: `_save(reduce.compare_with_reduction(train, test), config.<TEN_E04>)`. Chưa làm bản đối chứng `reg_no_physics` với PCA; cần thì báo mình.
