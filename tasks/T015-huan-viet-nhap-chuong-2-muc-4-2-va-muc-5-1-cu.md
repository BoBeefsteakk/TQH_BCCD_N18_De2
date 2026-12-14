---
id: T015
title: Viết nháp Chương 2, mục 4.2 và mục 5.1 của báo cáo
phase: P4
checklist: 7.1
owner: huan
status: review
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
**Đã làm (14/12/2026)** trong `docs/BAOCAO_NHAP_HUAN.md`:
- **Chương 2 — Yêu cầu và dữ liệu (2.1 đến 2.5):** yêu cầu phân tích từ 3 câu hỏi Chương 1; nguồn dữ liệu UCI Steel Industry Energy Consumption (giữ nhãn `UNKNOWN` cho năm/ngày truy cập/giấy phép trang UCI, mốc `00:00` và cách gán nhãn `Load_Type`); Bảng 2.1 từ điển đủ 11 cột gốc + 3 cột dẫn xuất; Bảng 2.2 thống kê mô tả 7 cột số từ `[b_09, b_01]`; Bảng 2.3 phân bố lớp `Load_Type` tổng thể, tập kiểm tra, theo khung giờ và theo thứ từ `[b_06, b_07, g_01]`; phân loại thuộc tính theo kiểu dữ liệu và theo vai trò mô hình hóa.
- **Mục 4.2 — Trực quan hóa khám phá và quan hệ (4.2.1 đến 4.2.5):** trình bày đầy đủ 6 biểu đồ khám phá (`c_01`–`c_06` trong `results/figures/`, khớp `docs/trace_huan.md`), mỗi hình nêu rõ tên tệp, lý do chọn loại biểu đồ và nhận xét rút ra bằng số liệu dẫn nguồn trong ngoặc vuông (`[b_03]`, `[b_06]`, `[b_07]`, `[b_08]`, `[b_09]`, `[d_02]`, `[g_04]`, `[g_14]`).
- **Mục 5.1 — Ca kiểm thử (5.1.1 đến 5.1.3):** phương pháp thiết kế 4 nhóm ca kiểm thử, bảng đầy đủ 12 ca (`KT01`–`KT12`) đồng bộ 100% với `docs/TESTCASES.md` (đã cập nhật KT02, KT06 theo PR #19 và sửa KT11 theo góp ý của Việt khớp `[f_01, f_02, d_01, d_03]`), và phân tích tổng hợp 9 ca Đạt / 3 ca Chưa đạt.
- Dấu phẩy thập phân thống nhất toàn bài, mọi con số đều tra được về bảng trong `results/tables/` hoặc `src/config.py`.

**Lệnh kiểm tra đã chạy:**
- `python scripts\tasks.py check` → Đã kiểm 18 task, 0 lỗi.
- `python scripts\doctor.py` → Đạt 15, cảnh báo 0, lỗi 0.
- `python -m pytest` → 83 passed, 0 failed.

**Lưu ý cho Phi:**
- Trong cùng đợt push này có 2 commit riêng biệt: 1 commit sửa KT11 trong `docs/TESTCASES.md` theo góp ý của Việt (`T009 fix(g): ...`) và 1 commit hoàn thiện T015 (`T015 docs(report): ...`). Nhờ Phi audit giúp cả hai.
