---
id: T003
title: Từ điển dữ liệu và thống kê mô tả
phase: P2
checklist: 2.1
owner: huan
status: review
due: 27/11/2026
files: docs/DATA_DICTIONARY.md
depends: T001
---
# T003 — Từ điển dữ liệu và thống kê mô tả

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Điền từ điển dữ liệu: mỗi cột một dòng (ý nghĩa, kiểu, đơn vị, khoảng giá trị, vai trò). Thống kê mô tả lấy từ tệp do mã chạy ra.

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
**Đã làm (03/12/2026)** trong `docs/DATA_DICTIONARY.md`:
- Hoàn thiện từ điển dữ liệu cho đầy đủ 11 cột gốc (ý nghĩa, kiểu dữ liệu, đơn vị, khoảng giá trị thực tế, vai trò theo `src/config.py`) và 3 cột dẫn xuất trong `data/clean/steel_clean.csv` (`hour`, `month`, `is_outlier`).
- Bổ sung mục phân loại thuộc tính (theo kiểu dữ liệu và theo vai trò mô hình hóa: đặc trưng chuẩn 14 cột sau one-hot, biến đích, cột loại bỏ vì rò rỉ `CO2(tCO2)`, cột bỏ ở bản đối chứng `reg_no_physics`).
- Bổ sung bảng thống kê mô tả cho 7 thuộc tính số (trung bình, độ lệch chuẩn, min, Q1, trung vị, Q3, max, số giá trị bằng 0, số ngoại lai `1,5×IQR` khớp `results/tables/b_01_chat_luong_truoc.csv`) và bảng tần suất cho `Load_Type` (toàn bộ, tập huấn luyện 80%, tập kiểm tra 20%), `WeekStatus`, `Day_of_week` (khớp `results/tables/b_07_ti_le_lop_theo_thu.csv`).
- Mọi con số được trích trực tiếp bằng Python từ `src/data_prep.load_raw()`, `src/data_prep.clean()` và `src/data_prep.time_split()` trên `data/raw/steel.csv`, thống nhất dấu phẩy thập phân theo `docs/CONVENTIONS.md`.

**Lệnh kiểm tra đã chạy:**
- `python scripts\tasks.py check` → Đã kiểm 14 task, 0 lỗi.
- `python scripts\doctor.py` → Đạt 15, cảnh báo 0, lỗi 0.
- `python -m pytest` → 63 passed, 0 failed.

**Lưu ý cho Phi:**
- Hiện chưa tạo tệp CSV thống kê mô tả riêng trong `results/tables/` vì tên tệp bảng mới cần khai báo trong `src/config.py` và nối vào `run_all.py` (thuộc quyền sở hữu của Phi). Nếu Phi muốn có bảng CSV tự động cho Chương 2 (ví dụ `b_09_thong_ke_mo_ta.csv`), báo mình để phối hợp bổ sung.
