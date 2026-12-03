---
id: T011
title: Viết Chương 3 báo cáo (thiết kế sơ bộ) từ bản nháp của Phi
phase: P2
checklist: 1.1
owner: viet
status: review
due: 04/12/2026
files: docs/BAOCAO_NHAP_VIET.md
depends: T002
---
# T011 — Viết Chương 3 báo cáo (thiết kế sơ bộ) từ bản nháp của Phi

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Chuyển từ Phi (19/11/2026). Viết Chương 3 báo cáo (Thiết kế sơ bộ, khoảng 3 trang) vào `docs/BAOCAO_NHAP_VIET.md`, lấy khung và số liệu từ mục "Chương 3" trong `docs/BAOCAO_NHAP_PHI.md` và `docs/CONVENTIONS.md` mục 6. Gồm: 3.1 quy trình phân tích (CRISP-DM là đề xuất, Phi chốt), 3.2 kế hoạch tiền xử lý, 3.3 danh mục biểu đồ dự kiến (hỏi Huấn), 3.4 thuật toán và độ đo kèm lý do, 3.5 chiến lược chia tập. Tự viết lại bằng lời của mình và phải giải thích được từng mục khi vấn đáp. Số liệu chỉ lấy từ `results/tables/`; chỗ chưa biết giữ nhãn UNKNOWN.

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
**Đã làm (30/11/2026):** viết đủ Chương 3 vào `docs/BAOCAO_NHAP_VIET.md` (3.1 đến 3.5, Bảng 3.1, Bảng 3.2, mô tả Hình 3.1), theo khung trong `docs/BAOCAO_NHAP_PHI.md` và `docs/CONVENTIONS.md` mục 6. Thêm vào so với khung: bảng ánh xạ pha CRISP-DM sang chương; lý do chọn support/confidence/lift; cách chọn k cho k-means; lý do chọn Apriori thay FP-growth. Đã đối chiếu với code: chuẩn hóa nằm trong Pipeline (`models.py`), kiểm định chéo không xáo trộn, phân tầng chỉ với phân lớp (hồi quy dùng `KFold`).

**Nguồn số:** [b_01], [b_02], [b_03], `src/config.py`. Số chia tập (28.032 / 7.008 dòng, 19/10 và 20/10/2018) và tỉ lệ `Light_Load` theo tập (51,3% train, 52,9% test) tính bằng `data_prep.time_split` trên `data/clean/steel_clean.csv`; khớp mục 4.4.1 và 4.1.2 của Phi nhưng không nằm trong bảng nào của `results/tables/`.

**Còn dở:**
- Bảng 3.1 (danh mục biểu đồ) lấy từ `docs/BAOCAO_DAN_Y.md`, **chờ Huấn xác nhận** số và loại hình.
- Hình 3.1 (sơ đồ CRISP-DM) chưa vẽ; đã ghi mô tả trong bản nháp.
- Độ dài: khoảng 2.500 chữ kể cả bảng, có thể hơn 3 trang khi chép sang Docs (TNR 13, giãn 1,3). Cần đo lại khi chép; dư thì rút 3.4.

**Sửa theo góp ý của Phi (02/12/2026):**
- 3.4: bỏ câu "tập kiểm tra chỉ dùng một lần ở cuối" (sai vì `run_all.py` so các biến thể điều chỉnh trên tập kiểm tra, Bảng 5.6 [g_09]). Thay bằng: không dùng tập kiểm tra để chọn tham số hay mô hình; mô hình tốt nhất chọn theo F1 macro kiểm định chéo.
- 3.5: tách "Hạn chế đã biết" thành 3 ý. (1) Tập huấn luyện có tháng 1, 2 nhưng phần lớn là tháng 3 đến 10. (2) Tỉ lệ lớp chỉ gần nhau trên tổng thể; theo khung giờ thì lệch nhiều (viết bằng lời, chưa ghi số vì số theo khung giờ trên train/test chưa có bảng; b_06 tính cả năm). (3) Kiểm định chéo không đi theo chiều thời gian: 4/5 lần có dữ liệu huấn luyện nằm sau phần đánh giá; phần đầu (tháng 1, 2) là phần duy nhất có lịch mùa lạnh.
- Độ dài: Chương 3 giờ khoảng 2.700 chữ (3.4 khoảng 700, 3.5 khoảng 600), vẫn dư so với 3 trang. **Chưa rút**, làm sau theo lời Phi.
