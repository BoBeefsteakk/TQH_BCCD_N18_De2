---
id: T018
title: Ghép báo cáo hoàn chỉnh, đếm trang và đối chiếu số liệu
phase: P4
checklist: 7.1
owner: viet
status: doing
due: 28/12/2026
due_max: 31/12/2026
files: docs/BAOCAO_NHAP_VIET.md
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

## Bàn giao (22/12/2026)
Huấn đã ghép bản đầu, đếm trang và đối chiếu số liệu (mục Kết quả bên dưới, PR 30). Từ 22/12/2026 Việt sửa và hoàn thiện bản báo cáo trên Drive; Phi audit và cập nhật `docs/BAOCAO_GHEP.md`.

## Kết quả (người làm điền)
**Đã làm (17/12/2026)** trong `docs/BAOCAO_GHEP.md` (và dựng bản ghép hoàn chỉnh ngoài git theo mẫu báo cáo Trường ĐH Điện lực tại `BaoCao_D18CNPM1_Nhom18_De2.docx` / `.pdf`):
- **Ghép báo cáo hoàn chỉnh (ngoài git):** ghép nguyên văn đủ 3 bản nháp (`BAOCAO_NHAP_PHI.md`, `BAOCAO_NHAP_VIET.md`, `BAOCAO_NHAP_HUAN.md`) theo bố cục chuẩn mẫu EPU (Trang bìa khung viền kép + logo ĐH Điện lực đã điền GVHD Đặng Hoàng Anh, Phiếu chấm điểm, Mục lục tự động, Danh mục hình ảnh/bảng/từ viết tắt, Lời mở đầu đặt ngay trước Chương 1, 7 Chương, Tài liệu tham khảo chuẩn IEEE; không ghép Phụ lục vào tệp bản chính; không đánh số phần đầu và đánh số trang bắt đầu từ 1 tại Chương 1); bổ sung sơ đồ quy trình CRISP-DM (`Hình 3.1`), nhúng cứng đủ **14/14 hình** (`Hình 3.1` + `c_01`–`c_13`) cùng logo EPU, **22 bảng** phần thân (toàn bộ chữ, tiêu đề và viền bảng màu đen thuần `#000000`, cỡ bảng 12 pt / 10,5–11 pt cho bảng 7–10 cột, giãn dòng 1,3, không tràn lề); áp đúng định dạng A4, lề thân 3/2/2/2 cm, Times New Roman 13 pt, giãn dòng 1,3 và xuất cả `DOCX` (`1.037,0 KB`) lẫn `PDF` (`1.549,0 KB`) bằng Microsoft Word 16.0.
- **Đếm số trang thật từng chương (ghi trong `docs/BAOCAO_GHEP.md` Mục 1):**
  - Tổng bản chính (không kèm Phụ lục): **53 trang in** (Phần đầu không đánh số: 10 trang; Tài liệu tham khảo: trang 43).
  - **Phần thân (Chương 1–7): 42 trang (đánh số trang 1–42)** (Ch.1: 2; Ch.2: 7; Ch.3: 6; Ch.4: 15; Ch.5: 7; Ch.6: 2; Ch.7: 3) — vượt trần 30 trang do giữ nguyên 100% văn bản 3 bản nháp, mỗi chương bắt đầu trang mới, bảng 12 pt giãn 1,3 và giữ hình đi liền chú thích. Đã đề xuất phương án rút gọn về 29–30 trang (không tự sửa nội dung người khác, chờ Phi chốt).
- **Đối chiếu số liệu (Mục 3):** đối chiếu toàn bộ số liệu trong cả 3 bản nháp với đủ **37 tệp CSV** trong `results/tables/` — **0 lỗi sai số học**.
- **Danh sách mâu thuẫn & tồn đọng báo Phi (Mục 4):** phát hiện và lập bảng chi tiết **8 mục (`M1`–`M8`)**, nổi bật: câu "không làm giảm F1" còn sót ở mục 4.1.2 của Phi (lệch với `KT02` sau PR #19), trùng mục 4.4.3 giữa bản Phi và Việt, Bảng 3.1 chưa khớp 13 hình thực tế, mục 4.4.4 chưa dẫn rõ số hình `4.9`–`4.10` và bảng `g_15`/`g_08`, các chỗ chờ ở Chương 7 / Phụ lục C & E, mục tài liệu tham khảo `NOT VERIFIED` và vượt trần 8 trang thân.

**Lệnh kiểm tra đã chạy:**
- `python scripts\tasks.py check` → Đã kiểm 18 task, 0 lỗi.
- `python scripts\doctor.py` → Đạt 15, cảnh báo 0, lỗi 0.
- `python -m pytest` → 83 passed, 0 failed.

**Chỗ còn chờ Phi chốt trước mốc M6 (`04/01/2027`):**
- Duyệt 8 điểm `M1`–`M8` (đặc biệt phương án cắt 8–9 trang thân từ 38 xuống 29–30 trang) để chốt bản PDF/DOCX chính thức nộp trong tệp nén.
