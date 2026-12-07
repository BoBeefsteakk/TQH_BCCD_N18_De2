# Task của nhóm

1. Task do Phi tạo (`python scripts\tasks.py new ...`); người làm không tự tạo hay đổi nội dung giao việc.
2. Tìm task có `owner` là bạn và `status: todo`, ưu tiên theo hạn (`due`).
3. Chỉ sửa các file ghi ở dòng `files:` của task; thông số lấy từ `src/config.py`.
4. Người làm chỉ đổi `status` (todo → doing → review) và điền mục "Kết quả"; Phi đặt `done` sau khi merge.
5. Commit theo mẫu `T003 feat(b3): ...`.
6. Kiểm tra: `python scripts\tasks.py check`. Bảng dưới do `python scripts\tasks.py readme` sinh, không sửa tay.


## P1

| id | owner | status | due | checklist | tiêu đề |
|---|---|---|---|---|---|
| T001 | phi | done | TBD | A,1.1 | [Tải dữ liệu, đối chiếu tên cột và điền SHA-256](T001-phi-tai-du-lieu-doi-chieu-ten-cot-va-dien-sh.md) |

## P2

| id | owner | status | due | checklist | tiêu đề |
|---|---|---|---|---|---|
| T003 | huan | done | 27/11/2026 | 2.1 | [Từ điển dữ liệu và thống kê mô tả](T003-huan-tu-dien-du-lieu-va-thong-ke-mo-ta.md) |
| T006 | viet | done | 27/11/2026 | 2.3 | [Giảm chiều và xếp hạng thuộc tính](T006-viet-giam-chieu-va-xep-hang-thuoc-tinh.md) |
| T004 | huan | done | 04/12/2026 | 3.1,3.2 | [Biểu đồ khám phá (phân bố, heatmap, tán xạ, tương quan)](T004-huan-bieu-do-kham-pha-phan-bo-heatmap-tan-xa.md) |
| T005 | viet | done | 04/12/2026 | 4.1 | [Luật kết hợp Load_Type](T005-viet-luat-ket-hop-load-type.md) |
| T011 | viet | done | 04/12/2026 | 1.1 | [Viết Chương 3 báo cáo (thiết kế sơ bộ) từ bản nháp của Phi](T011-viet-viet-chuong-3-bao-cao-thiet-ke-so-bo-tu.md) |
| T002 | phi | done | TBD | 2.2,2.3 | [Làm sạch, kiểm rò rỉ, chia theo thời gian, lưu dữ liệu sạch](T002-phi-lam-sach-kiem-ro-ri-chia-theo-thoi-gian.md) |

## P3

| id | owner | status | due | checklist | tiêu đề |
|---|---|---|---|---|---|
| T008 | viet | done | 11/12/2026 | 4.3 | [Phân cụm k-means](T008-viet-phan-cum-k-means.md) |
| T010 | viet | done | 11/12/2026 | 4.2 | [So sánh có và không giảm chiều (PCA) cho phân lớp và hồi quy](T010-viet-so-sanh-co-va-khong-giam-chieu-pca-cho-p.md) |
| T009 | huan | review | 18/12/2026 | 5.1,3.3 | [Bảng ca kiểm thử và biểu đồ kết quả mô hình](T009-huan-bang-ca-kiem-thu-va-bieu-do-ket-qua-mo-h.md) |
| T007 | phi | done | TBD | 4.2,4.4 | [Phân lớp, hồi quy, kiểm định chéo, chỉnh tham số](T007-phi-phan-lop-hoi-quy-kiem-dinh-cheo-chinh-th.md) |

## P4

| id | owner | status | due | checklist | tiêu đề |
|---|---|---|---|---|---|
| T013 | viet | doing | 14/12/2026 | 7.2 | [Soạn dàn ý slide 10-12 trang và kịch bản demo](T013-viet-soan-dan-y-slide-10-12-trang-va-kich-ban.md) |
| T014 | huan | todo | 16/12/2026 | 7.1 | [Danh mục hình/bảng/viết tắt, tài liệu tham khảo, định dạng báo cáo](T014-huan-danh-muc-hinh-bang-viet-tat-tai-lieu-tha.md) |
| T015 | huan | todo | 18/12/2026 | 7.1 | [Viết nháp Chương 2, mục 4.2 và mục 5.1 của báo cáo](T015-huan-viet-nhap-chuong-2-muc-4-2-va-muc-5-1-cu.md) |
| T016 | viet | todo | 18/12/2026 | 7.1 | [Viết nháp mục 4.1 (giảm chiều), 4.3 và 4.5 của báo cáo](T016-viet-viet-nhap-muc-4-1-giam-chieu-4-3-va-4-5.md) |
| T012 | viet | done | 23/12/2026 | 5.3 | [Viết Chương 6 báo cáo (kết luận) bằng số từ results](T012-viet-viet-chuong-6-bao-cao-ket-luan-bang-so-t.md) |
| T017 | viet | todo | 23/12/2026 | 7.2 | [Làm slide thật 10-12 trang và tập demo](T017-viet-lam-slide-that-10-12-trang-va-tap-demo.md) |
| T018 | huan | todo | 28/12/2026 | 7.1 | [Ghép báo cáo hoàn chỉnh, đếm trang và đối chiếu số liệu](T018-huan-ghep-bao-cao-hoan-chinh-dem-trang-va-doi.md) |
