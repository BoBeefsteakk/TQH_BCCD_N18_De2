---
id: T016
title: Viết nháp mục 4.1 (giảm chiều), 4.3 và 4.5 của báo cáo
phase: P4
checklist: 7.1
owner: viet
status: todo
due: 18/12/2026
due_max: 23/12/2026
files: docs/BAOCAO_NHAP_VIET.md
depends: T005, T006, T008, T010
---
# T016 — Viết nháp mục 4.1 (giảm chiều), 4.3 và 4.5 của báo cáo

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Viết thêm vào `docs/BAOCAO_NHAP_VIET.md` (giữ nguyên Chương 3 và 6 đã có): phần giảm chiều của mục 4.1; mục 4.3 Mẫu thường xuyên, luật kết hợp, tương quan (khoảng 1,5 trang, ít nhất 5 luật được diễn giải); mục 4.5 Phân cụm (khoảng 1,5 trang, dùng hình c_12 và bảng f_01 đến f_06). Mọi con số lấy từ `results/tables/`, ghi tên bảng; điều chưa biết ghi UNKNOWN.

## Đầu vào cần đọc
- `TEAM.md`, `docs/<TÊN>.md`, `docs/CONVENTIONS.md`, `src/config.py`
- (thêm file/mục cụ thể cho task này)

## Không được làm
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thiếu thông số thì ghi vào task và báo Phi.

## Xong khi
- Ba phần có đủ mục như `docs/BAOCAO_DAN_Y.md`.
- Mỗi con số tra được về một bảng trong `results/tables/`.
- `python -m pytest` không có test đỏ.
- Phi audit cuối.

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
