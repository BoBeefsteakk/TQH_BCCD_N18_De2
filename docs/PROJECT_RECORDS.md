# Hồ sơ làm việc nhóm (Phụ lục A, B, C, E của đề; chủ: Phi)

Bản làm việc; cuối kỳ chép sang báo cáo. Bảng ca kiểm thử (Phụ lục D) ở `docs/TESTCASES.md`.

## Phụ lục A — Phiếu đăng ký
| Mục | Thông tin |
|---|---|
| Lớp và tên nhóm | D18CNPM1, Nhóm 18 |
| Đề tài chọn | Đề 2 — Phân loại chế độ phụ tải của khách hàng công nghiệp |
| Dữ liệu và nguồn | UCI Steel Industry Energy Consumption (đề gợi ý), 35.040 bản ghi 15 phút năm 2018, 11 cột, SHA-256 trong `src/config.py` |
| Câu hỏi phân tích 1 | Chế độ phụ tải phụ thuộc thế nào vào khung giờ và ngày trong tuần? (gợi ý của đề) |
| Câu hỏi phân tích 2 | Từ các đại lượng đo, mô hình nhận biết chế độ phụ tải chính xác đến mức nào? (gợi ý của đề) |
| Câu hỏi phân tích 3 | Thuộc tính nào ảnh hưởng nhiều nhất đến điện năng tiêu thụ mỗi 15 phút? (gợi ý của đề) |

Đã đăng ký đề với giảng viên: có (Phi xác nhận trên sheet đăng ký, 18/11/2026). Ngày đăng ký cụ thể: UNKNOWN.

| STT | Họ và tên | Mã sinh viên | Vai trò |
|---|---|---|---|
| 1 | Nguyễn Bảo Phi | 23810310017 | Nhóm trưởng; dữ liệu, tiền xử lý, mô hình, đánh giá |
| 2 | Đỗ Minh Huấn | 23810310075 | Từ điển dữ liệu, trực quan hóa, kiểm thử |
| 3 | Nguyễn Serov Trọng Việt | 23810310019 | Luật kết hợp, phân cụm, giảm chiều, so sánh có/không giảm chiều, Chương 3 và 6 báo cáo, slide |

## Phụ lục B — Kế hoạch, phân công, rủi ro
Ngày thi: **10/01/2027** (Phi báo). Ngày giao đề và hạn nộp thật: **UNKNOWN**. Lịch dưới đây do nhóm tự đặt (19–20/11/2026), tính lùi từ ngày thi, chưa phải hạn chính thức; hạn nộp tệp nén theo đề là "trước buổi báo cáo 2 ngày", nếu buổi đó là 10/01 thì 08/01 (UNKNOWN). Khung thời gian: khoảng 6 tuần làm việc đến 04/01/2027. Ước lượng khối lượng còn lại (giờ, tự đoán): Phi khoảng 24, Huấn khoảng 26, Việt khoảng 32, tức mỗi người 4 đến 5,5 giờ mỗi tuần. Chưa tính lịch học và thi môn khác của từng người (UNKNOWN, báo Phi khi có).

| Mốc (cuối tuần) | Ngày | Cần xong | Sản phẩm |
|---|---|---|---|
| M0 | 20/11/2026 | Khung repo, T001, T002, T007, hồ sơ Phase 1 (đã xong) | Phụ lục A, B bản đầu; bản nháp báo cáo phần Phi |
| M1 | 27/11/2026 | T003 (Huấn), T006 (Việt) | Từ điển dữ liệu; PCA, xếp hạng thuộc tính (mở khóa T010) |
| M2 | 04/12/2026 | T004 (Huấn), T005, T011 (Việt); Phi chốt Chương 1, 4.1 | Báo cáo tiến độ 1 (khối B, C, D: 2.1 đến 4.1) + notebook |
| M3 | 11/12/2026 | T008, T010 (Việt); Phi chốt 4.4 | Phân cụm; so sánh có/không giảm chiều |
| M4 | 18/12/2026 | T009 (Huấn); Phi chốt 5.2, 5.3 | Báo cáo tiến độ 2 (khối E, F, G) + bản nháp toàn báo cáo |
| M5 | 23/12 đến 31/12/2026 | T012 (23/12), T013 (14/12, lùi tối đa 30/12), T014 (16/12, lùi tối đa 31/12); mọi người viết xong phần mình trước 28/12 | Chương 6; dàn ý slide; danh mục, tài liệu tham khảo |
| M6 | 04/01/2027 | Chốt báo cáo (Phi ghép Google Docs, cả nhóm đọc); chạy `run_all.py` từ dữ liệu gốc | Báo cáo PDF, DOCX; bảng tự đánh giá (Phụ lục C) xác nhận |
| M7 | 05/01/2027 | Tệp nén `D18CNPM1_Nhom18_De2.zip` | Hạn nội bộ nộp, sớm 3 ngày so với 08/01 |
| M8 | 06/01 đến 09/01/2027 | Dự phòng, slide, tập trình bày 10 phút và vấn đáp | Mỗi người trả lời được phần mình và phần chung |
| Thi | 10/01/2027 | Vấn đáp (7.3) | |

Phi: Chương 1, 4.1, 4.4, 5.2, 5.3, 7, hồ sơ, ghép báo cáo, đóng gói: chưa tạo thành task, theo các mốc M2 đến M7.

| Rủi ro | Khả năng | Mức ảnh hưởng | Biện pháp | Người theo dõi |
|---|---|---|---|---|
| Rò rỉ làm mô hình đạt điểm cao giả | Đã xảy ra, đã xử lý (T002, g_03, g_04) | Cao | `Load_Type` không suy ra trực tiếp từ `Usage_kWh` (accuracy 0,648); CO2 bị loại (tương quan 0,988); hồi quy giữ công suất phản kháng và hệ số công suất nhưng báo kèm bản bỏ 4 cột đó (R² 0,999 và 0,665) | Phi |
| Phân lớp Medium/Maximum nhầm nhau nhiều (F1 0,56 và 0,45) | Đã xảy ra | Trung bình | Đã thử class_weight và đặc trưng trễ (g_09): không cải thiện; lỗi trùng với giai đoạn lịch phụ tải đổi, chưa kiểm trực tiếp nguyên nhân (b_08, g_10 đến g_13); ghi vào báo cáo 5.3 | Phi |
| Khối C và từ điển dữ liệu trễ so với mốc M1, M2 | Đã xảy ra (01/12), đã xử lý (T003 ngày 03/12, T004 ngày 04/12) | Cao | Theo dõi theo task, hỏi tiến độ sớm | Phi |
| Báo cáo dài hơn giới hạn 20–30 trang | Đã xảy ra (bản ghép 17/12 dài 42 trang), đã xử lý: còn 30 trang (22/12) | Trung bình | Ghép thử sớm (T018), đếm trang từng chương rồi cắt | Phi, Việt |
| Chương 5 (phân cụm) chưa có tài liệu | Đã làm phần phân cụm (T008); tài liệu vẫn UNKNOWN | Trung bình | Ghi rõ cách chọn k; hỏi giảng viên | Việt |
| Đề không nói rõ AI viết code có được không | UNKNOWN | Cao | Mỗi người tự chịu trách nhiệm, tự giải thích được phần mình khi vấn đáp | Cả nhóm |
| Ngày giao đề, hạn thật chưa biết | Cao | Cao | Hỏi giảng viên; điền ngày thật vào tài liệu này | Phi |

## Nhật ký tiến độ hằng tuần
| Tuần | Đã làm | Chưa xong | Ghi chú |
|---|---|---|---|
| 18/11/2026 (tuần 1 của nhóm) | T001, T002 (dữ liệu, làm sạch, rò rỉ, chia tập); T007 phần chính (3 mô hình phân lớp, 2 hồi quy, bản bỏ cột vật lý, phân tích lỗi, thử điều chỉnh); `run_all.py`; bản nháp báo cáo phần Phi | So sánh có/không giảm chiều (chuyển cho Việt, T010); hình và từ điển dữ liệu (Huấn); luật kết hợp, giảm chiều, phân cụm (Việt) | Tuần tự đặt, chưa phải tuần chính thức |
| 19/11 đến 22/11/2026 | Gộp yêu cầu số 2 đến 6: T001, T002, T007; lịch nội bộ; T006 (Việt); bỏ cột giờ khỏi đặc trưng; chốt CRISP-DM; bản nháp báo cáo phần Phi | T003, T004, T005 và các task sau | Chia lại việc ngày 19/11, lịch nội bộ đặt ngày 20/11 |
| 23/11 đến 29/11/2026 | Không có thay đổi nào được gộp vào nhánh chính | T003 (Huấn, hạn 27/11) quá hạn | Chưa thấy commit mới trên kho mã trong tuần |
| 30/11 đến 06/12/2026 | T003 (Huấn, 03/12), T005 và T011 (Việt, 03/12), T004 (Huấn, 04/12) xong; Phi phân tích lỗi theo giai đoạn (b_08, g_10 đến g_13), thêm b_09, g_14, g_15, nối hình và bảng vào `run_all.py`, hoàn thiện báo cáo tiến độ 1 | T003 xong trễ hạn 27/11 | Chốt giữ cả hai cột tương quan cao phía sớm (04/12) |
| 07/12 đến 13/12/2026 | T008, T010, T012 (Việt), T009, T014 (Huấn) xong; Phi nối hình c_07 đến c_11, thêm c_12 và c_13 (trực quan luật kết hợp, mã 3.2), điền báo cáo tiến độ 2; Việt nộp bản đầu T013, T016 | T013, T016 chờ sửa theo góp ý | Kéo hạn T013, T014 sớm hơn (07/12); giao thêm T015 đến T018 (tạo 07/12, vào nhánh chính 13/12) |
| 14/12 đến 20/12/2026 | T013, T015, T016 xong (14/12); Phi điền mục 4.4.3, sửa mục 4.1.2; Huấn ghép báo cáo bản đầu (17/12); Việt làm slide bản đầu (17/12) và sửa theo góp ý (20/12) | T017 slide thật và tập demo (Việt, hạn 23/12); T018 ghép báo cáo (Huấn, hạn 28/12); Phi: Phụ lục A đến E, bảng tự đánh giá, tệp nén | Bản ghép đầu dài 42 trang, phải cắt; mốc M4 ngày 18/12 |
| 21/12 đến 27/12/2026 (tuần đang chạy, ghi đến 22/12) | Gộp slide của Việt; Phi vẽ lại 5 hình chữ to hơn, soạn Phụ lục C và E; Việt cắt báo cáo còn 30 trang và sửa theo góp ý | T017 tập trình bày; T018 sửa lần cuối; Phụ lục C chờ tỷ lệ và xác nhận, Phụ lục E chờ Huấn khai | T018 chuyển từ Huấn sang Việt (22/12) |

## Phụ lục C — Bảng tự đánh giá đóng góp
Tổng tỷ lệ bằng 100%; bảng chỉ có giá trị khi mọi thành viên xác nhận.

| STT | Họ và tên | Phần việc đã làm | Minh chứng | Tỷ lệ (%) | Xác nhận |
|---|---|---|---|---|---|
| 1 | Nguyễn Bảo Phi | Nhóm trưởng: dữ liệu và tiền xử lý, phân lớp và hồi quy, phân tích lỗi theo giai đoạn, nối `run_all.py`, báo cáo Chương 1, 4.1 (trừ 4.1.4), 4.4, 5.2 đến 5.3, 7, kiểm duyệt và merge PR | T001, T002, T007 | 40 | Đã xác nhận |
| 2 | Đỗ Minh Huấn | Từ điển dữ liệu, biểu đồ khám phá, ca kiểm thử và biểu đồ kết quả mô hình, danh mục và tài liệu tham khảo, Chương 2, 4.2, 5.1, ghép và định dạng báo cáo bản đầu | T003, T004, T009, T014, T015, T018 | 30 | Đã xác nhận |
| 3 | Nguyễn Serov Trọng Việt | Luật kết hợp, giảm chiều, phân cụm, so sánh có/không PCA, Chương 3 và 6, 4.1.4, 4.3, 4.5, slide và demo, sửa và hoàn thiện báo cáo | T005, T006, T008, T010 đến T013, T016 đến T018 | 30 | Đã xác nhận |

Tỷ lệ do cả nhóm thống nhất; cả ba thành viên đã xác nhận.

## Phụ lục E — Khai báo công cụ AI
Đề cho phép dùng AI để tra cứu, giải thích và gỡ lỗi, với điều kiện khai báo công cụ và mục đích; mỗi người phải giải thích được mã và kết quả phần mình. Mỗi thành viên tự khai đúng thực tế; dòng chưa điền là chưa khai.

| Thành viên | Công cụ (tên, phiên bản) | Mục đích sử dụng | Phần việc liên quan | Đã tự kiểm chứng bằng |
|---|---|---|---|---|
| Nguyễn Bảo Phi | Claude Code (Anthropic), mô hình Claude | Viết và gỡ lỗi mã (`src/`, `run_all.py`, kiểm thử), soạn nháp các mục báo cáo của Phi, rà soát PR của thành viên khác, soạn tin nhắn điều phối | T001, T002, T007, báo cáo phần Phi | `python -m pytest`, `scripts/doctor.py`, đối chiếu số trong báo cáo với `results/tables/` |
| Đỗ Minh Huấn | Antigravity (Google DeepMind) | Tra cứu cú pháp Matplotlib và Pandas, hỗ trợ viết mã vẽ biểu đồ (`src/viz.py`), rà soát bảng ca kiểm thử, soạn nháp và chỉnh câu chữ báo cáo, hỗ trợ viết script định dạng và rút gọn tệp DOCX/PDF | T003, T004, T009, T014, T015, T018 | Chạy lại `run_all.py`, pytest, `scripts/doctor.py`, `scripts/tasks.py check`; đối chiếu số liệu với `results/tables/`; xem từng biểu đồ và từng trang DOCX/PDF sau khi xuất |
| Nguyễn Serov Trọng Việt | Claude Code (Anthropic), mô hình Claude Opus 5.5 và 5.6 | Viết và gỡ lỗi mã cùng kiểm thử cho luật kết hợp, giảm chiều, phân cụm và so sánh có, không PCA; soạn nháp các mục báo cáo của Việt; dàn ý và slide; sửa, cắt trang và định dạng báo cáo | T005, T006, T008, T010 đến T013, T016 đến T018 | pytest, công cụ kiểm tra môi trường và quy ước task; đối chiếu số trong báo cáo với các bảng kết quả |
