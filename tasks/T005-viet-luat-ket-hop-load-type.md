---
id: T005
title: Luật kết hợp Load_Type
phase: P2
checklist: 4.1
owner: viet
status: review
due: 04/12/2026
files: src/assoc.py
depends: T002
---
# T005 — Luật kết hợp Load_Type

> Phi tạo task. Người làm chỉ đổi `status` và điền mục "Kết quả". Chỉ sửa các file ghi ở `files:` ở trên.

## Mục tiêu
Rời rạc hóa khung giờ, mức tiêu thụ, mức hệ số công suất; Apriori hoặc FP-growth; luật vế phải Load_Type; diễn giải ít nhất 5 luật; bảng tương quan.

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
**Đã làm (30/11/2026)** trong `src/assoc.py`:
- `discretize(df)`: bảng giao dịch one-hot (bool), mỗi dòng một mốc 15 phút, 15 mục: khung giờ theo `HOUR_BIN_EDGES` (00-06h, 06-12h, 12-18h, 18-24h); mức tiêu thụ `Usage_kWh` và mức hệ số công suất trễ, mỗi cái 3 mức (`DISCRETIZE_LEVELS`) theo tam phân vị; `WeekStatus`; `Load_Type`. Tam phân vị tính trên chính `df` nên phải truyền **tập train**. Ngưỡng trên train: tiêu thụ 3,42 và 38,34 kWh; hệ số công suất trễ 69,92 và 94,52.
- `mine_rules(transactions, consequent_prefix)`: Apriori (mlxtend), giữ luật có vế phải đúng một mục `Load_Type=...`, lọc `MIN_SUPPORT`, `MIN_CONFIDENCE`, `MIN_LIFT`, sắp theo lift giảm dần. Cột: `ve_trai, ve_phai, so_muc_ve_trai, support, confidence, lift`.
- `correlation_table(df)`: mỗi cặp thuộc tính số một dòng, hệ số Pearson và Spearman, sắp theo |Pearson|.
- Thêm `hour_bin_labels()` (cùng nhãn với `data_prep.class_share`) và `correlation_columns(df)`.
- Test: `tests/test_viet_assoc.py` (5 test, dữ liệu tổng hợp). `python -m pytest`: 59 passed.

**Số liệu trên dữ liệu thật** (chạy tay trên tập train 28.032 dòng sau `data_prep.time_split`; chưa có bảng trong `results/`, xem mục "Cần Phi"): 52 luật qua ngưỡng (support ≥ 0,05, confidence ≥ 0,6, lift ≥ 1). Tỉ lệ lớp nền trên train: Light 0,513; Medium 0,279; Maximum 0,209.

**Diễn giải 6 luật** (support / confidence / lift):
1. `Khung_gio=00-06h` → `Light_Load` (0,250 / 1,000 / 1,951). Mọi mốc 15 phút từ 0 đến 6 giờ sáng trong train đều là phụ tải nhẹ, và luật vẫn đúng 100% trên tập kiểm tra (1.752 mốc). Ban đêm nhà máy không bao giờ ở chế độ cực đại. Riêng khung 00-06h thì nhãn hoàn toàn do giờ quyết định, ở cả hai tập; đây là một lý do cây quyết định dựa nhiều vào `NSM` (độ quan trọng 0,73). Các khung giờ khác thì không như vậy (xem phần kiểm lại trên tập kiểm tra bên dưới).
2. `Khung_gio=12-18h & Muc_tieu_thu=cao` → `Maximum_Load` (0,106 / 0,746 / 3,570). Luật mạnh nhất về chế độ cực đại có support trên 10%. Chỉ biết tiêu thụ cao thì xác suất cực đại là 0,522, chỉ biết buổi chiều thì là 0,507; có cả hai thì tăng lên 0,746. Tiêu thụ cao một mình chưa đủ để gọi là cực đại, phải kèm khung giờ, khớp với kết quả `b_03` (đoán Load_Type chỉ từ Usage_kWh được accuracy 0,648).
3. `Khung_gio=12-18h & Muc_HSCS_tre=trung_binh` → `Maximum_Load` (0,084 / 0,779 / 3,731). Lift cao nhất trong các luật hai mục: buổi chiều mà hệ số công suất trễ ở mức giữa (69,92 đến 94,52) thì khả năng cực đại gấp 3,7 lần mức nền. Thêm `Muc_tieu_thu=cao` (luật 3 mục) chỉ nâng confidence lên 0,785, tức hai thông tin này phần lớn trùng nhau.
4. `Khung_gio=18-24h` → `Medium_Load` (0,161 / 0,646 / 2,319). Buổi tối chủ yếu là phụ tải trung bình. Xác suất cực đại buổi tối chỉ 0,085.
5. `Muc_HSCS_tre=cao & Muc_tieu_thu=trung_binh & WeekStatus=Weekday` → `Medium_Load` (0,082 / 0,860 / 3,087). Luật có confidence cao nhất cho lớp trung bình: ngày thường, tiêu thụ vừa, hệ số công suất trễ cao (trên 94,52).
6. `WeekStatus=Weekend` → `Light_Load` (0,191 / 0,680 / 1,326). Cuối tuần nghiêng về phụ tải nhẹ nhưng lift chỉ 1,33, yếu hơn nhiều so với khung giờ. Câu hỏi 1: khung giờ quyết định chế độ mạnh hơn ngày trong tuần. Chiều cuối tuần xác suất cực đại còn 0,342, so với 0,507 của mọi buổi chiều.

**Kiểm lại trên tập kiểm tra (sửa theo góp ý của Phi, 02/12/2026).** Luật tìm trên train; trên test (7.008 dòng, 20/10 đến 31/12/2018) dùng **ngưỡng tam phân vị của train**, không tính lại. Cùng vế trái, vế phải; confidence và lift tính lại trên test (tỉ lệ nền test: Light 0,529, Medium 0,269, Maximum 0,202):

| Luật | confidence train → test | lift train → test | Đánh giá |
|---|---|---|---|
| 1. `00-06h` → Light | 1,000 → 1,000 | 1,951 → 1,892 | Giữ nguyên |
| 2. `12-18h & tiêu thụ cao` → Maximum | 0,746 → **0,279** | 3,570 → **1,383** | **Yếu ở test** |
| 3. `12-18h & HSCS trễ trung bình` → Maximum | 0,779 → **0,290** | 3,731 → **1,435** | **Yếu ở test** |
| 4. `18-24h` → Medium | 0,646 → **0,344** | 2,319 → **1,275** | **Yếu ở test** |
| 5. `HSCS trễ cao & tiêu thụ vừa & Weekday` → Medium | 0,860 → 0,658 | 3,087 → 2,443 | Giảm nhưng vẫn qua ngưỡng 0,6 |
| 6. `Weekend` → Light | 0,680 → 0,735 | 1,326 → 1,390 | Giữ (hơi mạnh hơn) |

**Luật 2, 3, 4 không đứng vững ở tập kiểm tra**: confidence tụt dưới ngưỡng 0,6, lift chỉ còn 1,3 đến 1,4. Lý do là giờ cực đại đổi theo mùa. Tỉ lệ `Maximum_Load` trong khung 12-18h theo tháng (cả năm): 53% đến 66% từ tháng 3 đến tháng 10, nhưng chỉ 11% đến 15% ở các tháng 11, 12, 1, 2. Train có tháng 1 và 2 nhưng phần lớn là tháng 3 đến 10, nên luật tìm trên train phản ánh lịch "mùa ấm". Tập kiểm tra (20/10 đến 31/12) gần như toàn bộ là lịch "mùa lạnh": giờ cực đại dịch từ 14-16h (train 0,68, test 0,14) sang 17-19h (test 0,54 đến 0,67). Vì thế buổi chiều ở test chủ yếu là Medium (0,599), còn buổi tối có Maximum 0,364 (train 0,085). Khung 00-06h và 10-11h giống nhau ở hai tập. Nguyên nhân đổi lịch (sản xuất hay biểu giá theo mùa) không có trong dữ liệu (**UNKNOWN**).

Hệ quả khi đưa vào báo cáo: luật 2, 3, 4 chỉ mô tả các tháng 3 đến 10, không dùng làm quy tắc nhận biết chế độ cho cả năm. Luật 1, 5, 6 đúng ở cả hai tập. Không viết "nhãn gần như do giờ trong ngày quyết định": chỉ khung 00-06h là cố định; khung giờ nào là cực đại thì đổi theo mùa. Số trên tập kiểm tra chưa có bảng trong `results/` nên chưa đưa vào báo cáo (Phi sẽ nối bảng).

**Tương quan** (train, 8 cột số kể cả `hour` và CO2): `NSM`–`hour` 0,999 và `Usage_kWh`–CO2 0,987 là hai cặp trùng thông tin đã xử lý (bỏ `hour`, bỏ CO2). Cặp mới: `Leading_Current_Reactive_Power_kVarh`–`Leading_Current_Power_Factor` Pearson −0,939, Spearman −0,967, **cả hai đang cùng là đặc trưng**. Kế đó là `Usage_kWh`–công suất phản kháng trễ 0,888.

**Cần Phi:**
- Chưa sinh bảng vào `results/tables/` vì tên bảng nằm ở `src/config.py` và phải nối vào `run_all.py` (file của Phi), như T006. Đề xuất: `d_01_luat_ket_hop.csv` (`mine_rules(discretize(train))`), `d_02_tuong_quan.csv` (`correlation_table(train)`). Số ở trên chưa dùng cho báo cáo cho tới khi có bảng.
- Ngưỡng tự đánh dấu "trùng thông tin" trong `correlation_table` chưa có trong config, nên chưa có cột cờ. Đề xuất một hằng như `CORR_REDUNDANT_ABS = 0.9`; có thì mình thêm cột.
- Mức hệ số công suất chỉ dùng hệ số **trễ**: hệ số công suất sớm bằng đúng 100 ở 71,8% dòng train nên tam phân vị trùng nhau, không chia được 3 mức. Có thêm `WeekStatus` vào giao dịch (không cần thông số mới) để trả lời câu hỏi 1.
- Cặp hệ số công suất sớm / công suất phản kháng sớm (−0,939): giữ cả hai hay bỏ một là quyết định của Phi.
- Ngưỡng hiện tại cho nhiều luật lồng nhau (cùng vế phải, vế trái thêm mục mà confidence gần như không đổi). Không cần đổi ngưỡng. Khi đưa vào báo cáo, bảng 4.3 nên chọn luật đại diện như trên.
