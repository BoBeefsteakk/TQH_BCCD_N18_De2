---
id: T017
title: Làm slide thật 10-12 trang và tập demo
phase: P4
checklist: 7.2
owner: viet
status: doing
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
Bản đầu (17/12/2026, đẩy lên để Phi góp ý trước khi cả nhóm tập):
- Đã đồng bộ `main` (`f21c659`) vào nhánh `viet-assoc-cluster`.
- Đã tạo slide thật 12 trang theo `docs/SLIDE_NHAP.md` tại `slides/D18CNPM1_Nhom18_De2_Slide.pptx` (961 KB, dưới giới hạn 1 MB của `doctor.py`), dùng trực tiếp hình từ `results/figures/` (`c_01`, `c_03`, `c_04`, `c_06`, `c_07`, `c_11`, `c_12`, và thêm `c_13_luat_ket_hop_support_confidence.png` ở slide 6), mọi số liệu đối chiếu từ `results/tables/`.
- Đã chạy thử `python run_all.py` từ dữ liệu gốc: thoát mã 0 trong **168,6 giây** (~2 phút 49 giây), sinh đủ 37 bảng CSV và 13 hình `c_01`–`c_13`; đã cập nhật thời gian chạy và phương án dự phòng vào `docs/SLIDE_NHAP.md`.
- Đã chạy `python -m pytest` (toàn bộ xanh) và `python scripts\tasks.py check`.
- Đã sửa slide 2, 6, 8, 10, 11, 12 theo góp ý của Phi (20/12/2026).
- Đã có video demo dự phòng `demo_run_all.mp4` (20/12/2026, 33 giây, đã tua nhanh đoạn chờ): chạy `python run_all.py` đến dòng `Xong. Bảng ở ...`. Video không có bước đối chiếu số, nên chiếu xong thì mở `g_01_phan_lop_tung_lop.csv`. Việt giữ file, không đưa vào git.
- Việc còn lại: tập trình bày đủ 3 người trong ≤ 10 phút.
