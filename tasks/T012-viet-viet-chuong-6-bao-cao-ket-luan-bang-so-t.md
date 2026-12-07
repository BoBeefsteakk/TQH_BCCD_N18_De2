---
id: T012
title: Viết Chương 6 báo cáo (kết luận) bằng số từ results
phase: P4
checklist: 5.3
owner: viet
status: review
due: 23/12/2026
files: docs/BAOCAO_NHAP_VIET.md
depends: T005,T007,T008,T010
---
# T012 — Viết Chương 6 báo cáo (kết luận) bằng số từ results

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Chuyển từ Phi (19/11/2026). Viết Chương 6 (Kết luận, khoảng 1 trang) vào `docs/BAOCAO_NHAP_VIET.md`: trả lời từng câu hỏi phân tích bằng số từ `results/tables/`, hạn chế (một nhà máy, một năm, tập kiểm tra cuối năm, nhãn do nguồn gán, hồi quy có công thức vật lý), hướng phát triển. Khung và số hiện có ở mục "Chương 5.3" và "Chương 6" của `docs/BAOCAO_NHAP_PHI.md`. Làm sau khi T005, T007, T008, T010 có kết quả.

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
**Bản nháp đầu (07/12/2026)** ở cuối `docs/BAOCAO_NHAP_VIET.md`.
- 6.1 trả lời ba câu hỏi phân tích; 6.2 các kết quả khác (luật kết hợp, phân cụm, giảm chiều, điều chỉnh); 6.3 hạn chế (một nhà máy một năm, tập kiểm tra cuối năm, nhãn do nguồn gán, hồi quy có quan hệ vật lý); 6.4 hướng phát triển, ghi rõ là đề xuất chưa thử.
- Mọi số lấy trực tiếp từ CSV trong `results/tables/` sau khi merge main ngày 07/12 (có e_04, f_01 đến f_06); mỗi kết luận dẫn tên bảng.
- Chỗ lệch theo mùa viết theo cách nói của Phi ở PR 15: phân cụm điện năng không tách được hai kiểu lịch, giờ cao điểm điện năng không dời sang tối [f_06] trong khi nhãn Maximum dời [b_08], nguyên nhân **UNKNOWN**. Không nhắc giả thuyết biểu giá.

**Rút theo góp ý của Phi (07/12/2026):** giữ nguyên 6.1; 6.2 còn 3 câu (phân cụm không tách được trung bình và cực đại [f_02], PCA không cải thiện nên giữ bản không giảm chiều [e_04], điều chỉnh không cải thiện [g_09]), bỏ luật kết hợp; 6.3 gộp "một nhà máy một năm" với "tập kiểm tra cuối năm", còn 3 ý; 6.4 còn 2 dòng. Mốc 0,529 ghi "tính từ số mẫu ở g_01: 3.704 trên 7.008 mốc là Light_Load". Chương 6 còn khoảng 640 chữ (trước khoảng 880).

**Cần Phi xem:**
- Câu hỏi 2 ở 6.1 không nhắc luật kết hợp, nên sau khi bỏ mục luật thì Chương 6 không còn dẫn d_03. Muốn giữ thì mình thêm nửa câu vào câu hỏi 2 (luật dẫn tới Maximum có confidence 0,74–0,79 trên train, chỉ 0,28–0,29 trên test [d_03]).
- Ý "phân cụm theo ngày không tách được hai kiểu lịch [f_06, b_08]" cũng bị bỏ theo danh sách 3 ý; UNKNOWN về cách gán nhãn vẫn còn ở 6.3.

**Còn lại:** dẫn số hình sau khi Huấn chốt danh mục hình (T014).

**Sửa theo góp ý lần 2 của Phi (07/12/2026):** 6.2 thêm mệnh đề luật kết hợp [d_03] và nửa câu phân cụm theo ngày [f_06]; 6.4 khôi phục lưu ý kết quả sẽ lạc quan nếu thêm đặc trưng giai đoạn. Hai điểm "Cần Phi xem" ở trên đã xử lý xong.
