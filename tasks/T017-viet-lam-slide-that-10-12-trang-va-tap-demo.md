---
id: T017
title: Làm slide thật 10-12 trang và tập demo
phase: P4
checklist: 7.2
owner: viet
status: todo
due: 23/12/2026
due_max: 30/12/2026
files: slides/, docs/SLIDE_NHAP.md
depends: T013, T016
---
# T017 — Làm slide thật 10-12 trang và tập demo

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Từ dàn ý `docs/SLIDE_NHAP.md` (T013) làm file slide thật 10–12 trang, đặt trong `slides/` (PPTX hoặc PDF). Hình lấy từ `results/figures/`, không vẽ lại. Chạy thử demo `python run_all.py` từ dữ liệu gốc và ghi thời gian chạy; tập trình bày để vừa 10 phút, ghi thời lượng từng người vào `docs/SLIDE_NHAP.md`.

## Đầu vào cần đọc
- `TEAM.md`, `docs/<TÊN>.md`, `docs/CONVENTIONS.md`, `src/config.py`
- (thêm file/mục cụ thể cho task này)

## Không được làm
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thiếu thông số thì ghi vào task và báo Phi.

## Xong khi
- File slide 10–12 trang; mỗi số trên slide khớp bảng trong `results/tables/`.
- Kịch bản demo có lệnh, thời gian chạy và cách xử lý khi demo lỗi.
- Trình bày thử tổng cộng không quá 10 phút.
- `python -m pytest` không có test đỏ.
- Phi audit cuối.

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
