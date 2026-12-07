---
id: T018
title: Ghép báo cáo hoàn chỉnh, đếm trang và đối chiếu số liệu
phase: P4
checklist: 7.1
owner: huan
status: todo
due: 28/12/2026
due_max: 31/12/2026
files: docs/BAOCAO_GHEP.md
depends: T014, T015, T016
---
# T018 — Ghép báo cáo hoàn chỉnh, đếm trang và đối chiếu số liệu

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Ghép các bản nháp (`docs/BAOCAO_NHAP_PHI.md`, `docs/BAOCAO_NHAP_VIET.md`, `docs/BAOCAO_NHAP_HUAN.md`) vào một tài liệu Google Docs theo `docs/BAOCAO_DAN_Y.md`; áp định dạng của T014; đánh số hình và bảng, thêm danh mục, xuất PDF và DOCX. Ghi vào `docs/BAOCAO_GHEP.md`: số trang thân từng chương, bảng đối chiếu mỗi số trong báo cáo với bảng trong `results/tables/`, và danh sách chỗ thấy mâu thuẫn giữa các bản nháp (báo Phi, không tự sửa nội dung của người khác).

## Đầu vào cần đọc
- `TEAM.md`, `docs/<TÊN>.md`, `docs/CONVENTIONS.md`, `src/config.py`
- (thêm file/mục cụ thể cho task này)

## Không được làm
- Không sửa file ngoài `files:`.
- Không tự đặt thông số ngoài `src/config.py`; thiếu thông số thì ghi vào task và báo Phi.

## Xong khi
- Phần thân 20–30 trang, Times New Roman 13, giãn dòng 1,3, có PDF và DOCX.
- `docs/BAOCAO_GHEP.md` có bảng số trang, bảng đối chiếu số liệu và danh sách mâu thuẫn.
- Mọi hình và bảng được đánh số và nhắc trong bài.
- `python -m pytest` không có test đỏ.
- Phi audit cuối.

## Kết quả (người làm điền)
(Đã làm gì, lệnh đã chạy, kết quả test/số liệu, chỗ còn dở hoặc không chắc.)
