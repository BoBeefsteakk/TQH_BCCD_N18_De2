---
id: T015
title: Viết nháp Chương 2, mục 4.2 và mục 5.1 của báo cáo
phase: P4
checklist: 7.1
owner: huan
status: todo
due: 18/12/2026
due_max: 23/12/2026
files: docs/BAOCAO_NHAP_HUAN.md
depends: T003, T004, T009
---
# T015 — Viết nháp Chương 2, mục 4.2 và mục 5.1 của báo cáo

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Viết bản nháp phần của Huấn theo `docs/BAOCAO_DAN_Y.md`, vào `docs/BAOCAO_NHAP_HUAN.md` (cùng kiểu với `docs/BAOCAO_NHAP_VIET.md`): Chương 2 Yêu cầu và dữ liệu (khoảng 4 trang: nguồn dữ liệu, từ điển, thống kê mô tả, phân loại thuộc tính); mục 4.2 Trực quan hóa khám phá và quan hệ (khoảng 2,5 trang, mỗi hình một nhận xét); mục 5.1 Ca kiểm thử (khoảng 1,5 trang, từ `docs/TESTCASES.md`). Mọi con số lấy từ `results/tables/`, ghi tên bảng trong ngoặc vuông; điều chưa biết ghi UNKNOWN, không suy diễn.

## Đầu vào cần đọc
- `TEAM.md`, `docs/<TÊN>.md`, `docs/CONVENTIONS.md`, `src/config.py`
- (thêm file/mục cụ thể cho task này)

## Không được làm
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thiếu thông số thì ghi vào task và báo Phi.

## Xong khi
- Ba phần có đủ mục như dàn ý; mỗi hình dẫn tên file và có một nhận xét.
- Mỗi con số tra được về một bảng trong `results/tables/`.
- `python -m pytest` không có test đỏ.
- Phi audit cuối.

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
