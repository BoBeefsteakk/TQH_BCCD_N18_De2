---
id: T013
title: Soạn dàn ý slide 10-12 trang và kịch bản demo
phase: P4
checklist: 7.2
owner: viet
status: review
due: 14/12/2026
due_max: 30/12/2026
files: docs/SLIDE_NHAP.md
depends: T007
---
# T013 — Soạn dàn ý slide 10-12 trang và kịch bản demo

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Chuyển từ Phi (19/11/2026). Soạn dàn ý slide 10–12 trang (mỗi trang: tiêu đề, ý chính, hình/bảng lấy từ `results/`) và kịch bản demo chạy `python run_all.py` từ dữ liệu gốc, vào `docs/SLIDE_NHAP.md`. Bản slide thật làm ngoài git. Thời lượng trình bày 10 phút (theo đề); phân chia ai nói phần nào để cả ba cùng trả lời được vấn đáp.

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
**Bản nháp đầu (07/12/2026)** ở `docs/SLIDE_NHAP.md`; task vẫn `doing`.
- 12 slide, mỗi slide: người nói, thời lượng, ý chính, bảng hoặc hình từ `results/`. Phân công: Phi slide 1, 2, 3, 7, 8 (khoảng 4 phút); Huấn 4, 5, 9 (khoảng 2,5 phút); Việt 6, 10, 11, 12 (khoảng 3,5 phút, gồm demo). Mỗi người nói phần mình viết mã.
- Kịch bản demo: `python run_all.py` chạy hết 176 giây trên máy Việt (đo ngày 07/12), nên khởi động trước slide 1 và mở kết quả ở slide 12. Chạy lại cho 3 bảng (b_03, f_01, f_04) chỉ lệch ở chữ số thập phân cuối so với bản trên main, mọi số làm tròn không đổi; mình không commit các bảng đó.
- Thêm bảng câu hỏi vấn đáp dự kiến cho từng người (mã chấm 7.3).
- Số trên slide đối chiếu với CSV: b_03, b_04, b_06, b_07, b_08, d_01, d_03, e_04, f_01, f_02, g_01, g_02, g_04, g_08, g_10, g_11, g_13.

**Còn dở / cần Phi, Huấn xem:**
- Phi và Huấn xem phân công slide và thời lượng.
- Hình ma trận nhầm lẫn, độ quan trọng thuộc tính, khuỷu tay và silhouette, bảng ca kiểm thử: chờ T009 (Huấn).
- Thời gian chạy đo lại trên máy trình bày.

**Sửa theo góp ý của Phi (07/12/2026):** slide 9 (hồi quy) chuyển cho Phi; Huấn giữ slide 4, 5 và nói ca kiểm thử ở slide 12; slide 12 rút còn 1 phút, tổng khoảng 9 phút 55 giây (Phi khoảng 4 phút 40 giây, Huấn khoảng 2 phút, Việt khoảng 3 phút 10 giây). Demo đổi tên `results\tables` thành `tables_truoc_demo` thay vì xóa, kèm cách trả lại nếu lỗi. Câu vấn đáp về PCA ghi rõ lý do là nhận định chưa kiểm; câu hồi quy chuyển sang Phi.

**Cập nhật 13/12/2026:** T009 và T014 đã vào main, bỏ hết đánh dấu "[chờ T009]" trong `docs/SLIDE_NHAP.md`: slide 7 dùng `c_07`, slide 9 dùng `c_11` (bản bỏ 4 cột, khớp g_08), slide 10 dùng `c_12` (vẽ từ f_01); slide 12 và câu vấn đáp của Huấn lấy từ `docs/TESTCASES.md` (12 ca, 9 đạt, 3 chưa đạt). Hình ghi theo tên tệp vì số Hình 4.x còn có thể đánh lại khi ghép (T018). Còn lại: Phi, Huấn xác nhận phân công; đo lại thời gian chạy trên máy trình bày (chuyển sang T017).

**14/12/2026:** chuyển `review` theo yêu cầu của Phi. Slide 10 sửa câu về cụm (cụm ban ngày không thuần, khớp mục 4.5.2).
