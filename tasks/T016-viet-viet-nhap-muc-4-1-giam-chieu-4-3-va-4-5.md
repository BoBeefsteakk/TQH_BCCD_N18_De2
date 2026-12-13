---
id: T016
title: Viết nháp mục 4.1 (giảm chiều), 4.3 và 4.5 của báo cáo
phase: P4
checklist: 7.1
owner: viet
status: doing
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
**Mục 4.3, bản nháp đầu (13/12/2026)** ở `docs/BAOCAO_NHAP_VIET.md` (chèn giữa Chương 3 và Chương 6):
- 4.3.1 rời rạc hóa (khung giờ theo `HOUR_BIN_EDGES`, tam phân vị train cho mức tiêu thụ và HSCS trễ; lý do không dùng HSCS sớm dẫn b_09), Apriori với ngưỡng trong config, 52 luật (34 nhẹ, 12 trung bình, 6 cực đại) [d_01]; Bảng 4.3 gồm 9 luật tiêu biểu, kèm confidence và lift trên tập kiểm tra [d_03].
- 4.3.2 diễn giải 6 nhóm luật (9 luật), đối chiếu b_06, b_07, b_08, g_10, g_11. Lý do lịch cực đại đổi ghi UNKNOWN; chỗ chưa kiểm ghi "nhóm chưa kiểm".
- 4.3.3 tương quan: 28 cặp trên train [d_02], các cặp NSM–hour, Usage–CO2, Usage–CS phản kháng trễ, cặp phía sớm (thử bỏ cột ở g_14), Pearson khác Spearman.
- Mọi số đã đối chiếu lại với CSV bằng script. `python -m pytest`: 82 passed.

**Còn dở / cần Phi, Huấn xem:**
- Dài hơn dự kiến: khoảng 1.780 âm tiết cộng một bảng, ước khoảng 3 trang so với 1,5 trang của dàn ý. Có thể rút 4.3.3 (các ý CO2, hồi quy đã có ở 4.1 và 4.4) và bớt Bảng 4.3 còn 6 luật.
- Chưa có hình trực quan luật kết hợp (Hình 4.8 tán xạ support–confidence trong dàn ý, mã 3.2). `src/viz.py` là của Huấn; cần Phi quyết có thêm hình hay bỏ (BAOCAO_DINH_DANG đang ghi là hình tùy chọn).
- Phần giảm chiều của 4.1 và mục 4.5 chưa làm.
