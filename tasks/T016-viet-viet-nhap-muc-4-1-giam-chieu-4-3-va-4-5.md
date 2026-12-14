---
id: T016
title: Viết nháp mục 4.1 (giảm chiều), 4.3 và 4.5 của báo cáo
phase: P4
checklist: 7.1
owner: viet
status: review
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
- 4.3.1 rời rạc hóa (khung giờ theo `HOUR_BIN_EDGES`, tam phân vị train cho mức tiêu thụ và HSCS trễ; lý do không dùng HSCS sớm dẫn b_09), Apriori với ngưỡng trong config, 52 luật (34 nhẹ, 12 trung bình, 6 cực đại) [d_01]; Bảng 4.3 gồm 6 luật tiêu biểu, kèm confidence trên tập kiểm tra [d_03].
- 4.3.2 diễn giải cả 6 luật của Bảng 4.3 (đề yêu cầu ≥ 5), đối chiếu b_06, b_07, b_08, g_10, g_11. Lý do lịch cực đại đổi ghi UNKNOWN; chỗ chưa kiểm ghi "nhóm chưa kiểm".
- 4.3.3 tương quan, gộp một đoạn: 28 cặp trên train [d_02], các cặp NSM–hour, Usage–CO2, cặp phía sớm (thử bỏ cột ở g_14), Pearson khác Spearman.
- Mọi số đã đối chiếu lại với CSV bằng script. `python -m pytest`: 82 passed.

**Mục 4.5, bản nháp đầu (13/12/2026)**, ngay sau 4.3:
- 4.5.1 cách chọn tham số (ghi rõ vì nội dung phân cụm chưa có tài liệu, UNKNOWN): k-means, `N_KMEANS_INIT`, `SEED`, k từ 2 đến 10, chọn theo silhouette lớn nhất; k = 5 (0,544), khuỷu tay ở k = 3 (0,533) để đối chiếu, chưa so kết quả với k = 3 [f_01, Hình 4.11 = c_12].
- 4.5.2 Bảng 4.6 năm cụm: số mốc, giờ trung bình, đặc trưng điện, số mốc theo Load_Type [f_02, f_03]; cụm ban đêm 100% nhẹ, ba cụm ban ngày lẫn trung bình và cực đại; gán lớp nhiều nhất đúng 67,4% (tính từ f_02).
- 4.5.3 phân cụm 210 ngày thường: k = 3, silhouette 0,287 [f_04]; cụm 1 chứa 32/43 ngày tháng 1–2 nhưng khác cụm 0 ở mức tiêu thụ, không ở hình dạng; đường trung bình không thấy đỉnh dời sang tối [f_05, f_06]. Vì sao 14 ngày tiêu thụ thấp và cách gán nhãn: UNKNOWN. Chưa xét riêng đường điện năng tháng 1–2.
- Mọi số đã đối chiếu lại với CSV bằng script. Dài 963 âm tiết kể cả bảng, ước khoảng 1,5–1,7 trang.

**Mục 4.1.4 và 4.4.3, bản nháp đầu (13/12/2026)**:
- 4.1.4 giảm chiều: PCA sau chuẩn hóa, ngưỡng `PCA_VARIANCE`, 14 cột còn 9 thành phần (97,5%; 8 thành phần chỉ 93,7%) [b_04]; xếp hạng thông tin tương hỗ cho Load_Type và Usage_kWh [b_05], đối chiếu độ quan trọng của cây [g_07]. Khoảng 390 âm tiết.
- 4.4.3 so sánh có và không giảm chiều (chỗ Phi để trống cho Việt ở BAOCAO_NHAP_PHI, T010): Bảng 4.5 năm mô hình trên tập kiểm tra [e_04]; nêu giới hạn PCA khớp trước khi chia fold; lý do cây kém đi ghi là "chưa kiểm". Khoảng 350 âm tiết.
- Mọi số đã đối chiếu lại với CSV.

**Còn dở / cần Phi, Huấn xem:**
- Đã rút (13/12) từ khoảng 1.780 xuống 874 âm tiết kể cả bảng, ước khoảng 1,5 trang; số trang thật đo khi chép sang Google Docs.
- Hình 4.1 (phương sai tích lũy PCA) trong dàn ý chưa có hình; 4.1.4 đang nêu số từ b_04 trong lời văn. Cần Phi quyết như Hình 4.8 và 4.12.
- Phi xem 4.4.3 rồi thay chỗ để trống trong `docs/BAOCAO_NHAP_PHI.md` (file của Phi).
- Hình 4.12 (cụm trên 2 thành phần chính, tùy chọn trong dàn ý) chưa có; cần Phi quyết như Hình 4.8.

**Sửa theo góp ý của Phi (14/12/2026):** 4.5.2 sửa câu về ba cụm ban ngày (cụm 2 lẫn nhẹ và trung bình, cực đại chỉ 201 mốc) và câu so với luật kết hợp (trên train vẫn có luật tách được trung bình, confidence tới 0,860; chỉ yếu ở tập kiểm tra); 4.3.2 luật 1 "lift cao nhất trong Bảng 4.3"; 4.3.1 dẫn Hình 4.8 (`c_13`, Phi đã thêm) và câu "luật dẫn tới cực đại có lift cao nhất (3,54–3,76) nhưng support thấp (dưới 0,11)" [d_01]. Sửa cùng ý ở slide 10 của `docs/SLIDE_NHAP.md`. Bảng ca kiểm thử KT11 (file của Huấn) còn ghi "4 cụm còn lại lẫn Medium/Maximum", cần Huấn sửa.
