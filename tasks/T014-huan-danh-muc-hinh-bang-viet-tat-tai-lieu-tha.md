---
id: T014
title: Danh mục hình/bảng/viết tắt, tài liệu tham khảo, định dạng báo cáo
phase: P4
checklist: 7.1
owner: huan
status: review
due: 16/12/2026
due_max: 31/12/2026
files: docs/BAOCAO_DINH_DANG.md
depends: T004
---
# T014 — Danh mục hình/bảng/viết tắt, tài liệu tham khảo, định dạng báo cáo

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Chuyển từ Phi (19/11/2026). Vào `docs/BAOCAO_DINH_DANG.md`: danh mục hình, danh mục bảng (từ `results/` và `docs/trace_*.md`, số khớp báo cáo), danh mục viết tắt, danh sách tài liệu tham khảo IEEE hoặc APA nhất quán (chỉ ghi tài liệu đã đọc; bắt buộc có nguồn UCI), và checklist định dạng Google Docs: A4, Times New Roman 13, giãn dòng 1,3, 20–30 trang không kể phụ lục, xuất PDF và DOCX.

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
**Đã làm (07/12/2026)** trong `docs/BAOCAO_DINH_DANG.md`:
- **Mục 1 — Danh mục hình:** liệt kê và ánh xạ đầy đủ **12 biểu đồ** đã sinh (`c_01`–`c_12`, gồm cả hình `c_12_chon_k_phan_cum.png` Phi vừa bổ sung ở PR #19; thuộc 5 loại, khớp 100% `results/figures/` và `docs/trace_huan.md`) sang số hình trong báo cáo, kèm ghi chú đối chiếu Bảng 3.1 ở `docs/BAOCAO_NHAP_VIET.md` và Hình 3.1 (sơ đồ CRISP-DM).
- **Mục 2 — Danh mục bảng:** ánh xạ đầy đủ các bảng Chương 2–7, Phụ lục A–F và kiểm kê trọn vẹn cả **37 tệp CSV** hiện có trong `results/tables/` (`b_01`–`b_09`, `d_01`–`d_03`, `e_01`–`e_04`, `f_01`–`f_06`, `g_01`–`g_15`).
- **Mục 3 — Danh mục từ viết tắt:** 24 thuật ngữ/đơn vị dùng xuyên suốt báo cáo xếp theo thứ tự A–Z.
- **Mục 4 — Tài liệu tham khảo:** định dạng nhất quán chuẩn **IEEE** (`[1]`–`[10]`), bắt buộc có nguồn dữ liệu UCI Steel Industry Energy Consumption, tài liệu CRISP-DM, tài liệu học phần (giữ nhãn `NOT VERIFIED` cho các mục cần đối chiếu lại tên ấn bản trên slide trước khi xuất cuối) và các thư viện Python đã dùng thực tế.
- **Mục 5 — Checklist định dạng Google Docs & nộp bài (mã 7.1):** đủ yêu cầu A4, Times New Roman 13, giãn dòng 1,3, độ dài thân 20–30 trang không kể phụ lục, trang bìa, đánh số trang, chú thích hình/bảng, dấu phẩy thập phân, Phụ lục A–F (kèm khai báo AI), xuất PDF + DOCX và kiểm tra tệp nén `D18CNPM1_Nhom18_De2.zip`.

**Lệnh kiểm tra đã chạy:**
- `python scripts\tasks.py check` → Đã kiểm 14 task, 0 lỗi.
- `python scripts\doctor.py` → Đạt 15, cảnh báo 0, lỗi 0.
- `python -m pytest` → 82 passed, 0 failed.

**Lưu ý cho Phi:**
- Đã cập nhật khớp thêm hình `c_12_chon_k_phan_cum.png` sau PR #19 và kéo hạn PR #20.
- **Cập nhật sau review PR #21 (08/12/2026):** đã sửa đủ 3 điểm Phi góp ý ngay trong `docs/BAOCAO_DINH_DANG.md`: (1) ghi `UNKNOWN` năm phát hành & ngày truy cập trang nguồn của `[1]` (UCI), ghi rõ `[3]`, `[4]`, `[5]` (kể cả tên tác giả `[5]`) là `NOT VERIFIED` và phải xóa nếu chưa đọc/không có trong slide ở T018; (2) đánh số lại Chương 4 khớp bản nháp của Phi (Bảng 4.4 lưới tham số, Bảng 4.5 so sánh giảm chiều PCA); (3) ghi chú rõ lề `3/2 cm` và `Phụ lục F` là quy ước nhóm, không phải yêu cầu bắt buộc của đề.
