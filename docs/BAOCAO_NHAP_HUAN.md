# Báo cáo — phần của Huấn (bản viết đầy đủ để chép sang Google Docs)

Gồm: **Chương 2** (Yêu cầu và dữ liệu), **mục 4.2** (Trực quan hóa khám phá và quan hệ), **mục 5.1** (Ca kiểm thử). Số liệu lấy từ `results/tables/` (tên bảng ghi trong ngoặc vuông) và thông số từ `src/config.py`; biểu đồ dẫn trực tiếp từ `results/figures/` và `docs/trace_huan.md`. Nhãn **UNKNOWN** và **NOT VERIFIED** giữ nguyên đến khi có bằng chứng. Dấu phẩy thập phân trong văn bản.

Trạng thái (14/12/2026): hoàn thiện bản nháp đầy đủ theo `docs/BAOCAO_DAN_Y.md` (T015), đã đồng bộ theo bản sửa KT02, KT06 (PR #19) và KT11 (góp ý của Việt theo PR #25).

---

# CHƯƠNG 2. YÊU CẦU VÀ DỮ LIỆU

Chương này chuyển ba câu hỏi phân tích ở Chương 1 thành các yêu cầu kỹ thuật cụ thể, mô tả nguồn dữ liệu, lập từ điển cho toàn bộ thuộc tính, trình bày thống kê mô tả và phân loại thuộc tính làm cơ sở cho bước thiết kế và cài đặt.

## 2.1 Yêu cầu phân tích

Từ ba câu hỏi phân tích đã đặt ở mục 1.3 và nhu cầu của hai nhóm người dùng (công ty điện lực và bộ phận năng lượng của nhà máy thép), nhóm xác định năm nhóm yêu cầu cụ thể cho toàn bộ quy trình:

1. **Khảo sát và làm sạch dữ liệu (khối B):** lập từ điển dữ liệu đầy đủ, tính thống kê mô tả, kiểm tra bốn loại lỗi (giá trị thiếu, dòng trùng lặp, giá trị vô lý, ngoại lai theo quy tắc 1,5×IQR), kiểm tra nguy cơ rò rỉ thông tin từ `CO2(tCO2)` và quan hệ giữa `Usage_kWh` với `Load_Type`, chuẩn hóa/mã hóa và lưu dữ liệu sạch ra tệp riêng.
2. **Trực quan hóa khám phá và phục vụ Câu hỏi 1 (khối C):** vẽ các biểu đồ phân bố, so sánh nhóm theo thứ trong tuần, bản đồ nhiệt giờ × thứ và biểu đồ quan hệ/tương quan để làm rõ phụ tải thay đổi ra sao theo thời điểm trong ngày và ngày trong tuần, cũng như phát hiện các cặp thuộc tính trùng thông tin.
3. **Khai phá mẫu thường xuyên và phân cụm (khối D, F):** rời rạc hóa khung giờ, mức tiêu thụ và hệ số công suất trễ để khai phá luật kết hợp có vế phải là `Load_Type`, đồng thời phân cụm k-means nhằm kiểm tra cấu trúc tự nhiên của dữ liệu có trùng khớp với ba nhãn chế độ phụ tải hay không.
4. **Xây dựng và so sánh mô hình phục vụ Câu hỏi 2 và Câu hỏi 3 (khối E):** chia tập theo thời gian để tránh rò rỉ chuỗi thời gian; huấn luyện và chỉnh tham số ít nhất ba mô hình phân lớp cho `Load_Type` (cây quyết định, k-NN, hồi quy logistic) và hai mô hình hồi quy cho `Usage_kWh` (tuyến tính, cây hồi quy); so sánh có và không giảm chiều bằng PCA; xác định các thuộc tính ảnh hưởng mạnh nhất đến điện năng tiêu thụ mỗi 15 phút.
5. **Kiểm thử, đánh giá và phân tích lỗi (khối G):** thiết lập bảng ca kiểm thử từ kết quả thực tế (Phụ lục D), báo cáo đầy đủ chỉ số theo từng lớp và ma trận nhầm lẫn, phân tích cặp lớp nhầm nhiều nhất, thử nghiệm điều chỉnh và nêu rõ giới hạn.

## 2.2 Nguồn dữ liệu

Bộ dữ liệu sử dụng là **UCI Steel Industry Energy Consumption**, ghi nhận mức tiêu thụ điện năng của một nhà máy thép công nghiệp (theo mô tả của đề là nhà máy tại Gwangyang, Hàn Quốc) trong trọn năm 2018. Tệp dữ liệu gốc được tải trực tiếp từ kho UCI Machine Learning Repository (`config.DATA_URL`), lưu cục bộ tại `data/raw/steel.csv` (không đưa vào kho git theo quy ước). Năm phát hành cụ thể trên trang UCI, ngày truy cập trang nguồn và điều khoản giấy phép chi tiết chưa được kiểm trực tiếp trên trang web nên ghi nhận là **UNKNOWN**; kích thước tệp thật (`2.731.389` byte) và mã băm `SHA-256` (`9b1cee6f9cb9cd9df2b95814ca90a9a2ff15b7f5f1fba0fae3c643e82072eacc`) đã được xác nhận và cố định trong `src/config.py`.

Về quy mô và chất lượng ban đầu, dữ liệu gốc gồm đúng **35.040 bản ghi** (tương ứng 96 mốc cách nhau 15 phút mỗi ngày trong 365 ngày năm 2018) và **11 cột** [`b_01`]. Kết quả kiểm tra chất lượng cho thấy bộ dữ liệu không có giá trị thiếu (`0`), không có dòng trùng lặp (`0`) và không có dòng chứa giá trị vô lý (`0`) [`b_01`, `b_02`]. Dữ liệu sau tiền xử lý được lưu tại `data/clean/steel_clean.csv` với **35.040 dòng × 14 cột**, bổ sung ba cột dẫn xuất là `hour`, `month` và cờ ngoại lai `is_outlier` [`b_02`].

Hai lưu ý về bản chất dữ liệu gốc cần nêu rõ từ đầu:
- **Thứ tự thời gian ở mốc 00:00:** tệp gốc xếp theo trình tự thời gian thực, nhưng mốc `00:00` (`NSM = 0`) của mỗi ngày nằm ở cuối khối 96 dòng của ngày đó trong khi chuỗi ngày vẫn ghi ngày của khối. Mốc `00:00` này thuộc đầu ngày đó hay đầu ngày kế tiếp là **UNKNOWN** (365 dòng, khoảng 1% dữ liệu). Do đó nhóm giữ nguyên thứ tự dòng khi chia tập và không sắp xếp lại theo chuỗi ngày.
- **Cách gán nhãn `Load_Type`:** nhãn chế độ phụ tải do nguồn dữ liệu cung cấp sẵn; quy tắc hoặc ngưỡng cụ thể để gán nhãn không có trong tài liệu của nhóm (**UNKNOWN**).

## 2.3 Từ điển dữ liệu

Bảng 2.1 trình bày từ điển đầy đủ cho 11 cột gốc của bộ dữ liệu (nguồn: `docs/DATA_DICTIONARY.md`; khoảng giá trị các cột số đối chiếu trực tiếp từ `[b_09]`, quyết định loại cột rò rỉ đối chiếu `[b_03]`).

**Bảng 2.1. Từ điển dữ liệu gốc (11 cột)**

| Cột | Ý nghĩa | Kiểu | Đơn vị | Khoảng giá trị | Vai trò |
|---|---|---|---|---|---|
| `date` | Thời điểm đo đạc (chu kỳ 15 phút) | Chuỗi ngày giờ (`%d/%m/%Y %H:%M`; sau làm sạch: `datetime64`) | Ngày/giờ | `01/01/2018 00:00` – `31/12/2018 23:45` (35.040 mốc) | Thời gian (dùng chia tập và tách `hour`, `month`; không đưa vào mô hình) |
| `Usage_kWh` | Điện năng tác dụng tiêu thụ trong 15 phút | Số thực (`float64`) | kWh | `0,00` – `157,18` [`b_09`] | **Đích hồi quy** (`TARGET_REG`); loại khỏi đặc trưng phân lớp |
| `Lagging_Current_Reactive.Power_kVarh` | Công suất phản kháng dòng trễ pha (tải cảm) | Số thực (`float64`) | kVarh | `0,00` – `96,91` [`b_09`] | **Đặc trưng** số (bỏ ở bản đối chứng `reg_no_physics`) |
| `Leading_Current_Reactive_Power_kVarh` | Công suất phản kháng dòng sớm pha (tải dung) | Số thực (`float64`) | kVarh | `0,00` – `27,76` [`b_09`] | **Đặc trưng** số (bỏ ở bản đối chứng `reg_no_physics`) |
| `CO2(tCO2)` | Lượng phát thải CO2 ước tính trong 15 phút | Số thực (`float64`) | tCO2 | `0,00` – `0,07` [`b_09`] | **Loại bỏ** (`LEAKY_COLS`): tương quan `0,988` với `Usage_kWh` [`b_03`] |
| `Lagging_Current_Power_Factor` | Hệ số công suất dòng trễ pha | Số thực (`float64`) | % | `0,00` – `100,00` [`b_09`] | **Đặc trưng** số (bỏ ở bản đối chứng `reg_no_physics`) |
| `Leading_Current_Power_Factor` | Hệ số công suất dòng sớm pha | Số thực (`float64`) | % | `0,00` – `100,00` [`b_09`] | **Đặc trưng** số (bỏ ở bản đối chứng `reg_no_physics`) |
| `NSM` | Số giây tính từ nửa đêm (*Number of Seconds from Midnight*) | Số nguyên (`int64`) | Giây (s) | `0` – `85.500` [`b_09`] | **Đặc trưng** số (dùng thay `hour` vì thang đo mịn hơn) |
| `WeekStatus` | Phân loại ngày thường hay cuối tuần | Chuỗi phân loại (`str`) | Không thứ nguyên | 2 giá trị: `Weekday`, `Weekend` | **Đặc trưng** phân loại (mã hóa one-hot) |
| `Day_of_week` | Thứ trong tuần | Chuỗi phân loại (`str`) | Không thứ nguyên | 7 giá trị: `Monday` – `Sunday` [`b_07`] | **Đặc trưng** phân loại (mã hóa one-hot) |
| `Load_Type` | Chế độ phụ tải điện của nhà máy | Chuỗi phân loại (`str`) | Không thứ nguyên | 3 lớp: `Light_Load`, `Medium_Load`, `Maximum_Load` [`b_06`] | **Đích phân lớp** (`TARGET_CLS`); loại khỏi đặc trưng hồi quy |

Ngoài 11 cột gốc, bước tiền xử lý (`src/data_prep.clean`) tạo thêm ba cột dẫn xuất trong `data/clean/steel_clean.csv` [`b_02`]:
- `hour` (số nguyên, `0`–`23`, đơn vị giờ): tách từ `date`, bằng đúng `NSM // 3600`; dùng cho biểu đồ khám phá và rời rạc hóa khung giờ, không đưa vào mô hình vì trùng thông tin với `NSM`.
- `month` (số nguyên, `1`–`12`, đơn vị tháng): tách từ `date`; dùng phân tích lỗi theo giai đoạn, không đưa vào mô hình vì tập kiểm tra cuối năm chứa các tháng chưa xuất hiện trong tập huấn luyện.
- `is_outlier` (luận lý `bool`): đánh dấu các dòng có ít nhất một cột số (trừ `NSM`) nằm ngoài khoảng `1,5 × IQR`; chỉ phục vụ mô tả, không xóa dòng và không dùng làm đặc trưng.

## 2.4 Thống kê mô tả

Bảng 2.2 tổng hợp thống kê mô tả của bảy thuộc tính số trên toàn bộ 35.040 bản ghi, lấy trực tiếp từ `[b_09]` (số lượng ngoại lai `1,5 × IQR` khớp `[b_01]`).

**Bảng 2.2. Thống kê mô tả các thuộc tính số (35.040 bản ghi)** `[b_09, b_01]`

| Thuộc tính | Trung bình | Độ lệch chuẩn | Min | Q1 (25%) | Trung vị (50%) | Q3 (75%) | Max | Số giá trị `= 0` | Ngoại lai `1,5×IQR` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Usage_kWh` (kWh) | 27,39 | 33,44 | 0,00 | 3,20 | 4,57 | 51,24 | 157,18 | 1 | 328 |
| `Lagging_Current_Reactive.Power_kVarh` (kVarh) | 13,04 | 16,31 | 0,00 | 2,30 | 5,00 | 22,64 | 96,91 | 7.194 | 1.059 |
| `Leading_Current_Reactive_Power_kVarh` (kVarh) | 3,87 | 7,42 | 0,00 | 0,00 | 0,00 | 2,09 | 27,76 | 23.610 | 7.759 |
| `CO2(tCO2)` (tCO2) | 0,0115 | 0,0162 | 0,00 | 0,00 | 0,00 | 0,02 | 0,07 | 20.990 | 437 |
| `Lagging_Current_Power_Factor` (%) | 80,58 | 18,92 | 0,00 | 63,32 | 87,96 | 99,02 | 100,00 | 1 | 1 |
| `Leading_Current_Power_Factor` (%) | 84,37 | 30,46 | 0,00 | 99,70 | 100,00 | 100,00 | 100,00 | 1 | 8.327 |
| `NSM` (giây) | 42.750,00 | 24.940,53 | 0 | 21.375 | 42.750 | 64.125 | 85.500 | 365 | 0 |

Nhận xét từ Bảng 2.2:
- Điện năng `Usage_kWh` và công suất phản kháng trễ có phân phối lệch phải rất mạnh: trung bình `Usage_kWh` là `27,39 kWh` (độ lệch chuẩn `33,44 kWh`) cao gấp gần sáu lần trung vị (`4,57 kWh`), còn khoảng tứ phân vị kéo dài từ `3,20` đến `51,24 kWh` và đỉnh đạt `157,18 kWh` `[b_09]`. Điều này phản ánh nhà máy vận hành ở trạng thái nền tiêu thụ thấp trong phần lớn thời gian và tăng vọt khi chạy ca tải cao.
- Hai đại lượng dòng sớm pha lệch cực mạnh về giá trị biên: `Leading_Current_Reactive_Power_kVarh` có tới `23.610` bản ghi bằng `0,00` (67,4%), còn `Leading_Current_Power_Factor` có Q1 = `99,70%`, trung vị và Q3 đều bằng `100,00%` `[b_09]`. Do khoảng IQR rất hẹp, quy tắc `1,5 × IQR` đánh dấu tới `7.759` và `8.327` điểm ngoại lai dù đây là trạng thái vận hành bình thường; vì vậy nhóm chọn đánh dấu ngoại lai thay vì xóa bỏ.
- `NSM` phân bố đều hoàn toàn trên 96 mốc cách nhau 900 giây trong ngày (mỗi mốc xuất hiện đúng 365 lần, 0 ngoại lai) `[b_09]`.

Đối với biến đích `Load_Type` và hai thuộc tính ngày, Bảng 2.3 tổng hợp phân bố lớp trên toàn năm (tính từ số mẫu các khung giờ và thứ trong `[b_06, b_07]`) và đối chiếu với tập kiểm tra `[g_01]`.

**Bảng 2.3. Phân bố lớp `Load_Type` và tỉ lệ theo khung giờ, thứ trong tuần** `[b_06, b_07, g_01]`

| Phân nhóm | Nhóm | `Light_Load` | `Medium_Load` | `Maximum_Load` | Số mẫu |
|---|---|---:|---:|---:|---:|
| **Tổng thể cả năm** `[b_06]` | Toàn bộ (365 ngày) | 51,6% | 27,7% | 20,8% | 35.040 |
| **Tập kiểm tra (20% cuối)** `[g_01]` | `20/10` – `31/12/2018` | 52,9% (3.704) | 26,9% (1.888) | 20,2% (1.416) | 7.008 |
| **Theo khung giờ** `[b_06]` | `00–06h` | 100,0% | 0,0% | 0,0% | 8.760 |
| | `06–12h` | 62,0% | 13,8% | 24,2% | 8.760 |
| | `12–18h` | 17,0% | 38,3% | 44,7% | 8.760 |
| | `18–24h` | 27,4% | 58,5% | 14,1% | 8.760 |
| **Theo thứ trong tuần** `[b_07]` | Thứ 2 (`Monday`) | 45,0% | 31,4% | 23,6% | 5.088 |
| | Thứ 3 (`Tuesday`) | 45,0% | 31,4% | 23,6% | 4.992 |
| | Thứ 4 (`Wednesday`) | 45,0% | 31,4% | 23,6% | 4.992 |
| | Thứ 5 (`Thursday`) | 43,9% | 32,1% | 24,0% | 4.992 |
| | Thứ 6 (`Friday`) | 43,9% | 32,1% | 24,0% | 4.992 |
| | Thứ 7 (`Saturday`) | 57,4% | 24,4% | 18,3% | 4.992 |
| | Chủ nhật (`Sunday`) | 80,9% | 10,9% | 8,2% | 4.992 |

Nhận xét: ba lớp `Load_Type` mất cân bằng vừa phải với lớp đa số `Light_Load` chiếm `51,6%` toàn năm (`52,9%` trên tập kiểm tra `[g_01]`), trong khi `Maximum_Load` chỉ chiếm `20,8%` (`20,2%` trên tập kiểm tra). Điều này giải thích lý do nhóm chọn **F1 macro** làm độ đo chính cho phân lớp thay vì chỉ dựa vào accuracy. Khung `00–06h` có `100,0%` là `Light_Load` (`8.760` mẫu), còn ngày Chủ nhật có `80,9%` là `Light_Load` (năm 2018 bắt đầu và kết thúc vào Thứ 2 nên riêng `Monday` có 53 ngày = `5.088` mẫu, sáu thứ còn lại mỗi thứ 52 ngày = `4.992` mẫu) `[b_06, b_07]`.

## 2.5 Phân loại thuộc tính

Để chuẩn bị cho bước mã hóa, chuẩn hóa và chọn mô hình ở Chương 3 và Chương 4, 11 cột gốc được phân loại theo hai chiều:

1. **Theo kiểu dữ liệu:**
   - **Thời gian (1 cột):** `date`.
   - **Số (7 cột):** sáu đại lượng đo liên tục/rời rạc (`Usage_kWh`, công suất phản kháng trễ/sớm, `CO2(tCO2)`, hệ số công suất trễ/sớm) và một biến số nguyên rời rạc theo bước 900 giây (`NSM`).
   - **Phân loại (3 cột):** `WeekStatus` (nhị phân: 261 ngày thường tương ứng `25.056` mẫu, 104 ngày cuối tuần tương ứng `9.984` mẫu, cộng từ `[b_07]`), `Day_of_week` (7 giá trị) và `Load_Type` (3 lớp thứ bậc phụ tải).
2. **Theo vai trò mô hình hóa (theo `src/config.py`):**
   - **Đặc trưng đầu vào chuẩn (7 cột gốc → 14 cột sau mã hóa one-hot):** gồm 5 cột số (`Lagging_Current_Reactive.Power_kVarh`, `Leading_Current_Reactive_Power_kVarh`, `Lagging_Current_Power_Factor`, `Leading_Current_Power_Factor`, `NSM`) và 2 cột phân loại (`WeekStatus`, `Day_of_week`).
   - **Biến đích (2 cột):** `Load_Type` cho bài toán phân lớp và `Usage_kWh` cho bài toán hồi quy; hai cột này không làm đặc trưng cho bài toán còn lại (`CLS_EXCLUDE_COLS`, `REG_EXCLUDE_COLS`).
   - **Cột loại bỏ do rò rỉ (1 cột):** `CO2(tCO2)` bị loại khỏi mọi mô hình vì có tương quan Pearson `0,988` với `Usage_kWh` `[b_03]`.
   - **Cột loại bỏ ở bản đối chứng hồi quy (4 cột vật lý):** công suất phản kháng trễ/sớm và hệ số công suất trễ/sớm bị tách riêng ở bản đối chứng `reg_no_physics` `[g_04]` vì `Usage_kWh` tuân theo công thức công suất vật lý với các đại lượng này (chi tiết ở mục 4.1.2 và 5.2.2).

---

# 4.2 TRỰC QUAN HÓA KHÁM PHÁ VÀ QUAN HỆ

Khối trực quan hóa (khối C) nhằm kiểm chứng trực quan đặc trưng phân bố, quy luật thời gian và mối quan hệ giữa các thuộc tính trước khi huấn luyện mô hình. Toàn bộ biểu đồ được sinh bằng mã trong `src/viz.py` (chỉ dùng Matplotlib, NumPy, Pandas), lưu vào `results/figures/` và truy vết tại `docs/trace_huan.md`. Riêng mục 4.2 trình bày **6 biểu đồ khám phá** (`c_01` đến `c_06`) thuộc bốn nhóm: phân bố, so sánh nhóm, thời gian và quan hệ/tương quan. Khi kết hợp với các biểu đồ kết quả mô hình ở mục 4.3, 4.4 và 4.5 (`c_07` đến `c_13`), báo cáo có tổng cộng **13 biểu đồ thuộc 5 loại**, vượt yêu cầu tối thiểu của đề (≥ 8 hình, ≥ 4 loại).

## 4.2.1 Phân bố điện năng tiêu thụ theo chế độ phụ tải

- **Tệp nguồn:** `results/figures/c_01_phan_bo_usage_kwh_theo_load_type.png` (**Hình 4.2**).
- **Lý do chọn loại biểu đồ:** kết hợp song song biểu đồ tần suất (*histogram*) chồng và biểu đồ hộp (*boxplot*) trên cùng một hình giúp quan sát đồng thời cả hình dạng phân phối lệch phải lẫn vị trí trung vị, khoảng tứ phân vị và các điểm ngoại lai của từng lớp `Load_Type`.

**[Chèn Hình 4.2 — `results/figures/c_01_phan_bo_usage_kwh_theo_load_type.png`: Phân bố điện năng tiêu thụ `Usage_kWh` theo chế độ phụ tải `Load_Type`]**

**Nhận xét.** Mức tiêu thụ điện `Usage_kWh` tăng rõ rệt theo thứ bậc từ `Light_Load` sang `Medium_Load` và `Maximum_Load`, phù hợp với phân phối tổng thể lệch phải mạnh ở Bảng 2.2 (trung vị toàn tập `4,57 kWh`, Q3 `51,24 kWh`, cực đại `157,18 kWh` `[b_09]`). Trên biểu đồ hộp, `Light_Load` tập trung rất chặt ở vùng điện năng thấp (dưới 10 kWh), tuy nhiên vẫn có một dải điểm ngoại lai vươn cao. Đáng chú ý nhất là vùng chồng lấn rất rộng giữa `Medium_Load` và `Maximum_Load` trên dải từ khoảng 30 đến trên 120 kWh. Chính sự chồng lấn này giải thích kết quả kiểm tra ở mục 4.1.2: cây quyết định chỉ dùng `Usage_kWh` để suy ra `Load_Type` chỉ đạt độ chính xác `0,648` `[b_03]`, tức nhãn chế độ phụ tải không đơn thuần là một ngưỡng cắt theo điện năng.

## 4.2.2 So sánh điện năng tiêu thụ theo thứ trong tuần

- **Tệp nguồn:** `results/figures/c_02_phan_bo_usage_kwh_theo_thu.png` (**Hình 4.3**).
- **Lý do chọn loại biểu đồ:** biểu đồ hộp theo bảy thứ (tô màu tách biệt ngày thường và cuối tuần) kết hợp đường nối giá trị trung bình giúp so sánh trực quan cả mức điển hình, độ phân tán lẫn sự chênh lệch giữa ngày làm việc và cuối tuần.

**[Chèn Hình 4.3 — `results/figures/c_02_phan_bo_usage_kwh_theo_thu.png`: So sánh điện năng tiêu thụ `Usage_kWh` theo thứ trong tuần]**

**Nhận xét.** Từ Thứ 2 đến Thứ 6, phân bố điện năng tương đối đồng đều với đường trung bình duy trì ở vùng trên 30 kWh và hộp Q1–Q3 trải rộng lên gần 60 kWh, phản ánh hoạt động sản xuất ổn định trong tuần. Sang cuối tuần, mức tiêu thụ giảm rõ rệt ở Thứ 7 và xuống rất thấp vào Chủ nhật (hộp Q1–Q3 xẹp sát nền, phần lớn giá trị cao chỉ là ngoại lai). Xu hướng này hoàn toàn nhất quán với tỉ lệ lớp trong Bảng 2.3: từ Thứ 2 đến Thứ 6, `Light_Load` chỉ chiếm `43,9%`–`45,0%` và `Maximum_Load` đạt `23,6%`–`24,0%`; sang Thứ 7 `Light_Load` tăng lên `57,4%` và Chủ nhật lên tới `80,9%` (chỉ còn `8,2%` là `Maximum_Load`) `[b_07]`.

## 4.2.3 Bản đồ nhiệt phụ tải theo giờ trong ngày và thứ trong tuần

- **Tệp nguồn:** `results/figures/c_03_heatmap_gio_thu.png` (**Hình 4.4**).
- **Lý do chọn loại biểu đồ:** bản đồ nhiệt hai chiều (*heatmap*) dạng lưới 2×2 (giờ `00`–`23` × thứ `Thứ 2`–`CN`) là công cụ hiệu quả nhất để nén 168 tổ hợp giờ–thứ vào một khung nhìn duy nhất, vừa thể hiện điện năng trung bình (kWh) vừa thể hiện tỉ lệ phần trăm của cả ba chế độ `Load_Type`, trực tiếp trả lời Câu hỏi 1.

**[Chèn Hình 4.4 — `results/figures/c_03_heatmap_gio_thu.png`: Bản đồ nhiệt phụ tải điện theo giờ trong ngày và thứ trong tuần]**

**Nhận xét.** Bản đồ nhiệt cho thấy chu kỳ ca sản xuất rất rõ nét theo cả giờ trong ngày lẫn ngày trong tuần:
- **Ban đêm và sáng sớm (`00–08h`):** gần như toàn bộ các ngày đều ở chế độ `Light_Load` (khung `00–06h` đạt đúng `100,0%` trên cả `8.760` mẫu `[b_06]`), điện năng tiêu thụ ở mức nền thấp trước khi bắt đầu tăng mạnh lúc `08h`.
- **Giờ sản xuất ngày thường (Thứ 2–Thứ 6):** điện năng trung bình đạt cao nhất vào hai cụm giờ sáng muộn (`09–11h`) và đầu chiều (`14–16h`), bị ngắt bởi một khoảng trũng rõ rệt vào `12h` (giờ nghỉ trưa). Tương ứng, `Maximum_Load` đạt đỉnh đậm nhất vào lúc `10–11h` và `14–16h` (khung `12–18h` có tỉ lệ `Maximum_Load` cao nhất cả ngày ở mức `44,7%` `[b_06]`).
- **Buổi tối (`18–22h`):** tỉ lệ `Medium_Load` chiếm ưu thế nổi bật (khung `18–24h` đạt `58,5%` `Medium_Load` trên trung bình cả năm `[b_06]`). Tuy nhiên cần lưu ý bản đồ nhiệt trung bình cả năm che khuất sự đổi lịch giữa hai giai đoạn trong năm: từ tháng 3 đến tháng 10 cực đại rơi vào `12–18h` (`52,6%`–`66,3%`), còn từ tháng 11 đến tháng 2 cực đại chuyển sang `18–24h` (`36,8%`–`48,8%`) `[b_08]`.
- **Cuối tuần (Thứ 7 và Chủ nhật):** màu nhiệt nhạt đi rõ rệt trên toàn bộ khung giờ ban ngày, khẳng định nhà máy giảm tải mạnh vào cuối tuần (`80,9%` `Light_Load` vào Chủ nhật `[b_07]`).

## 4.2.4 Biểu đồ tán xạ công suất phản kháng và điện năng tiêu thụ

- **Tệp nguồn:** `results/figures/c_04_tan_xa_phan_khang_tre_dien_nang.png` (**Hình 4.6a**) và `results/figures/c_05_tan_xa_phan_khang_som_dien_nang.png` (**Hình 4.6b**).
- **Lý do chọn loại biểu đồ:** biểu đồ tán xạ (*scatter plot*) hai biến có tô màu theo `Load_Type` cho phép nhìn thấy đồng thời xu hướng tuyến tính/phi tuyến giữa công suất phản kháng và điện năng, mức độ phân tán và mức chồng lấn giữa ba chế độ phụ tải.

**[Chèn Hình 4.6a — `results/figures/c_04_tan_xa_phan_khang_tre_dien_nang.png`: Quan hệ giữa công suất phản kháng trễ và điện năng tiêu thụ `Usage_kWh`]**

**[Chèn Hình 4.6b — `results/figures/c_05_tan_xa_phan_khang_som_dien_nang.png`: Quan hệ giữa công suất phản kháng sớm và điện năng tiêu thụ `Usage_kWh`]**

**Nhận xét.** Hai thành phần công suất phản kháng có hành vi đối lập hoàn toàn với điện năng `Usage_kWh`:
- **Công suất phản kháng trễ (Hình 4.6a):** có tương quan tuyến tính dương rất mạnh với điện năng tiêu thụ (`r = 0,896` trên toàn năm; trên tập huấn luyện `r = 0,888` `[d_02]`), phù hợp bản chất tải cảm của động cơ và lò điện công nghiệp. Các điểm `Light_Load` tụ đậm gần gốc tọa độ, trong khi `Medium_Load` và `Maximum_Load` trải dọc dải phía trên và đan xen mạnh vào nhau — cho thấy đại lượng này mang nhiều thông tin để dự báo `Usage_kWh` nhưng không đủ một mình để tách rạch ròi `Medium_Load` và `Maximum_Load`.
- **Công suất phản kháng sớm (Hình 4.6b):** có tương quan âm mức vừa với điện năng (`r = -0,325` trên toàn năm; trên tập huấn luyện `r = -0,323` `[d_02]`) và tạo thành hình chữ L rõ rệt. Khi điện năng cao (> 40 kWh), công suất phản kháng sớm hầu như bằng `0 kVarh` (`23.610` trên `35.040` mẫu bằng `0` `[b_09]`); ngược lại, các giá trị công suất phản kháng sớm lớn (tới `27,76 kVarh` `[b_09]`) chỉ tập trung khi điện năng ở mức rất thấp (< 10 kWh), phù hợp trạng thái non tải khi tụ bù vẫn đóng trên lưới.

## 4.2.5 Ma trận tương quan các thuộc tính số

- **Tệp nguồn:** `results/figures/c_06_ma_tran_tuong_quan.png` (**Hình 4.7**).
- **Lý do chọn loại biểu đồ:** ma trận tương quan dạng bản đồ nhiệt dùng thang màu phân kỳ (`-1` đến `+1`) kèm giá trị số trong từng ô giúp phát hiện ngay các cặp thuộc tính đa cộng tuyến, trùng thông tin hoặc có nguy cơ rò rỉ dữ liệu.

**[Chèn Hình 4.7 — `results/figures/c_06_ma_tran_tuong_quan.png`: Ma trận tương quan Pearson giữa các thuộc tính số]**

**Nhận xét.** Ma trận tương quan (tính trên toàn năm; đối chiếu chi tiết hệ số Pearson và Spearman trên tập huấn luyện tại `[d_02]`) làm nổi bật bốn cặp tương quan rất mạnh cần xử lý trong quy trình tiền xử lý và mô hình hóa:
1. **`NSM` và `hour` (`r = 1,00` trên hình; `0,999` ở `[d_02]`):** hai cột mang cùng thông tin thời điểm trong ngày (`hour = NSM // 3600`), là cơ sở trực tiếp để nhóm loại cột `hour` khỏi tập đặc trưng mô hình và giữ `NSM` có độ phân giải mịn hơn.
2. **`Usage_kWh` và `CO2(tCO2)` (`r = 0,99` trên hình; `0,988` trên toàn tập ở `[b_03]` và `0,987` trên tập huấn luyện ở `[d_02]`):** khẳng định `CO2(tCO2)` gần như suy ra trực tiếp từ điện năng tiêu thụ và phải bị loại để tránh rò rỉ dữ liệu.
3. **`Leading_Current_Reactive_Power_kVarh` và `Leading_Current_Power_Factor` (`r = -0,94` trên hình; `-0,939` ở `[d_02]`):** vượt ngưỡng gắn cờ `0,9` (`config.CORR_FLAG_THRESHOLD`). Nhóm đã kiểm chứng thực nghiệm bằng cách thử bỏ từng cột ở `[g_14]` và quyết định giữ cả hai vì việc bỏ không cải thiện F1 macro trên tập kiểm tra.
4. **`Usage_kWh` và `Lagging_Current_Reactive.Power_kVarh` (`r = 0,90` trên hình; `0,888` ở `[d_02]`):** phản ánh mối liên hệ vật lý chặt chẽ giữa công suất tác dụng và công suất phản kháng, dẫn đến việc nhóm báo cáo thêm bản hồi quy đối chứng bỏ bốn cột vật lý ở mục 5.2.2 `[g_04]`.

---

# 5.1 CA KIỂM THỬ

Mục này trình bày phương pháp thiết lập các ca kiểm thử và tổng hợp kết quả kiểm thử toàn hệ thống (bản đầy đủ của Phụ lục D lưu tại `docs/TESTCASES.md`).

## 5.1.1 Cách thiết kế bộ ca kiểm thử

Để kiểm soát chất lượng xuyên suốt từ dữ liệu đầu vào đến mô hình và tính tái lập mã nguồn, nhóm xây dựng **12 ca kiểm thử (`KT01` đến `KT12`)** chia thành bốn nhóm chức năng:
- **Nhóm dữ liệu và tiền xử lý (`KT01`, `KT02`):** kiểm tra thiếu, trùng lặp, giá trị vô lý, quy tắc gắn cờ ngoại lai và loại bỏ rò rỉ dữ liệu `[b_01, b_02, b_03]`.
- **Nhóm hiệu năng, ổn định và điều chỉnh phân lớp (`KT03` – `KT07`):** kiểm tra vượt mốc lớp đa số, khả năng nhận diện lớp `Light_Load` và lớp trọng tâm `Maximum_Load`, độ ổn định qua từng fold/tháng và hiệu quả các thử nghiệm điều chỉnh `[e_01, g_01, g_02, g_06, g_09, g_10, g_11, g_12, g_13, g_15]`.
- **Nhóm hồi quy, giảm chiều, đa cộng tuyến và khai phá không giám sát (`KT08` – `KT11`):** kiểm tra hồi quy bản đủ cột và bản đối chứng bỏ bốn cột vật lý, so sánh có/không PCA, thử bỏ cặp tương quan cao, kiểm định chéo luật kết hợp và phân cụm k-means `[b_04, d_01, d_02, d_03, e_04, f_01, f_02, g_03, g_04, g_08, g_14]`.
- **Nhóm kiểm thử tự động và tái lập (`KT12`):** kiểm tra toàn bộ bộ test tự động (`pytest`), kiểm tra môi trường/dữ liệu (`scripts/doctor.py`) và quy chuẩn task (`scripts/tasks.py check`).

Mỗi ca kiểm thử đều xác định rõ mục tiêu, tập dữ liệu kiểm thử, tiêu chí mong đợi đặt trước, kết quả thực tế trích từ `results/tables/` và kết luận **Đạt** hoặc **Chưa đạt** kèm nguyên nhân và biện pháp xử lý.

## 5.1.2 Bảng ca kiểm thử (Phụ lục D)

Bảng 5.0 (chép đầy đủ sang Phụ lục D khi ghép báo cáo) tóm tắt toàn bộ 12 ca kiểm thử từ `docs/TESTCASES.md`.

**Bảng 5.0. Bảng ca kiểm thử hệ thống và mô hình (Phụ lục D)**

| Mã ca | Mục tiêu kiểm thử | Dữ liệu kiểm thử | Kết quả mong đợi | Kết quả thực tế | Nhận xét và điều chỉnh |
|---|---|---|---|---|---|
| **KT01** | Kiểm tra chất lượng dữ liệu gốc và quy trình làm sạch | `data/raw/steel.csv` (35.040 dòng × 11 cột) | 0 thiếu, 0 trùng, 0 vô lý; giữ đủ 35.040 dòng, chỉ gắn cờ ngoại lai `1,5×IQR` | 35.040 dòng; thiếu = 0, trùng = 0, vô lý = 0; ngoại lai theo cột từ 0 (`NSM`) đến 8.327 (`Leading_Current_Power_Factor`); gắn cờ `is_outlier` 27,2% số dòng `[b_01, b_02]` | **Đạt.** Không xóa ngoại lai để giữ chế độ `Maximum_Load` thật và tránh xóa dữ liệu bình thường ở các cột lệch biên. |
| **KT02** | Phát hiện và loại bỏ rò rỉ dữ liệu | Dữ liệu sạch 35.040 dòng (train 28.032 / test 7.008) | Loại cột có `|r| > 0,95` với đích; kiểm tra `Usage_kWh → Load_Type` | Pearson(`Usage_kWh`, `CO2(tCO2)`) = `0,988` (loại `CO2`); cây chỉ dùng `Usage_kWh` đoán `Load_Type` đạt accuracy `0,648` `[b_03]` | **Đạt.** Loại hoàn toàn `CO2(tCO2)` (`config.LEAKY_COLS`). Với phân lớp, vẫn bỏ `Usage_kWh` (`config.CLS_EXCLUDE_COLS`) theo quyết định thiết kế của nhóm, chưa so sánh bằng thực nghiệm. |
| **KT03** | Ba mô hình phân lớp vượt mốc đoán lớp đa số | Tập kiểm tra 7.008 dòng (`20/10`–`31/12/2018`); mốc lớp đa số `0,529` | Cả 3 mô hình có accuracy > `0,529` và F1 macro ≥ `0,60` | Cây quyết định: acc `0,746`, F1 macro `0,657`; k-NN: `0,732` / `0,647`; Logistic: `0,684` / `0,602` `[e_01, g_01]` | **Đạt.** Cả 3 mô hình vượt mốc cơ sở rõ rệt; cây quyết định tốt nhất trên cả kiểm định chéo (`0,867`) và tập kiểm tra (`0,657`). |
| **KT04** | Khả năng nhận diện lớp `Light_Load` | 3.704 mẫu `Light_Load` trong tập kiểm tra | Precision, Recall, F1 ≥ `0,90` ở mô hình tốt nhất | Cây quyết định: Precision `0,981`, Recall `0,945` (3.500/3.704), F1 `0,963`; k-NN `0,935`; Logistic `0,904` `[g_01, g_15]` | **Đạt.** Lớp `Light_Load` tách biệt rõ vào ban đêm (`00–08h`) và cuối tuần. |
| **KT05** | Khả năng nhận diện lớp trọng tâm `Maximum_Load` | 1.416 mẫu `Maximum_Load` trong tập kiểm tra | Recall lớp `Maximum_Load` ≥ `0,60` | Cây quyết định: Precision `0,447`, Recall `0,453` (641/1.416), F1 `0,450`; k-NN Recall `0,468`; Logistic `0,459` `[g_01, g_15]` | **Chưa đạt.** 733/1.416 mẫu `Maximum_Load` (`51,8%`) bị đoán nhầm thành `Medium_Load` `[g_02]`, trùng với giai đoạn lịch cực đại tháng 11–12 dịch sang `18–24h` (thực tế `36,4%`, mô hình đoán `0,7%`) `[b_08, g_11, g_12]`. |
| **KT06** | Độ ổn định phân lớp theo thời gian (fold, tháng, loại ngày) | 5 fold CV trên train và 3 tháng của tập kiểm tra | Điểm số ổn định giữa các fold và giữa các tháng | Fold 1 (tháng 1–2): F1 macro `0,593`, 4 fold sau `0,914`–`0,950` `[g_13]`; test tháng 10 đúng `98,7%`, tháng 11–12 còn `69,0%`–`70,8%` `[g_10]`; ngày thường `72,5%`, cuối tuần `79,5%` `[g_06]` | **Chưa đạt tính ổn định theo mùa.** Xác nhận hiện tượng dịch chuyển phân bố (nguyên nhân chưa biết, **UNKNOWN**) giữa giai đoạn tháng 3–10 và 11–2. Khẳng định phải chia tập theo thời gian. |
| **KT07** | Thử nghiệm điều chỉnh phân lớp (trọng số lớp cân bằng, đặc trưng trễ) | Cây quyết định với 3 biến thể trên cùng tập train/test | F1 macro trên tập kiểm tra tăng rõ so với bản gốc (`0,657`) | Gốc: CV `0,867`, Test `0,657`; `class_weight`: CV `0,883`, Test `0,644`; đặc trưng trễ: CV `0,862`, Test `0,656`; cả hai: CV `0,889`, Test `0,653` `[g_09]` | **Chưa đạt mục tiêu tăng điểm kiểm tra.** Lỗi vẫn tập trung ở các khung giờ đổi lịch, chưa kiểm trực tiếp nguyên nhân; giữ bản gốc và đề xuất hướng mới (đặc trưng mùa, Random Forest). |
| **KT08** | Hồi quy `Usage_kWh` bản đủ cột và bản đối chứng bỏ 4 cột vật lý | Tập kiểm tra 7.008 dòng; mốc trung bình RMSE `31,49 kWh` | Bản đủ cột sai số thấp; bản bỏ cột vật lý giảm RMSE rõ so với mốc | Đủ cột — Cây: RMSE `1,04 kWh`, R² `0,999`; Tuyến tính: `9,33 kWh`, R² `0,912` `[g_03]`. Bỏ 4 cột vật lý — Cây: RMSE `18,17 kWh`, R² `0,665`; Tuyến tính: `29,37 kWh`, R² `0,123` `[g_04]` | **Đạt.** Báo cáo song song cả hai bản để trung thực năng lực dự báo thật (dựa trên `NSM` `0,766` và loại ngày `0,210` `[g_08]`). |
| **KT09** | So sánh có và không giảm chiều PCA | 14 cột chuẩn vs 9 thành phần PCA (giữ `97,5%` phương sai `[b_04]`) | Đánh giá khách quan trên cùng tập chia và lưới tham số | Phân lớp F1 macro (14 cột → PCA): Cây `0,657 → 0,618`, k-NN `0,647 → 0,647`, Logistic `0,602 → 0,586`. Hồi quy RMSE: Cây `1,04 → 4,92`, Tuyến tính `9,33 → 8,96` `[e_04]` | **Đạt yêu cầu so sánh.** PCA không cải thiện phân lớp và làm cây hồi quy kém rõ rệt; giữ bản 14 đặc trưng gốc. |
| **KT10** | Kiểm định giữ/bỏ cặp tương quan cao (`|r| ≥ 0,90` phía sớm) | Thử bỏ từng cột trong `CORR_HIGH_PAIR` (`r = -0,94` `[d_02]`) | Xác định có cần loại một trong hai cột hay không | Cây quyết định (F1 CV/Test): giữ đủ `0,867 / 0,657`; bỏ CS PK sớm `0,872 / 0,656`; bỏ HSCS sớm `0,855 / 0,653` `[g_14]` | **Đạt.** Bỏ cột không cải thiện điểm kiểm tra; chốt giữ cả hai cột theo quyết định ngày 04/12. |
| **KT11** | Kiểm định chéo luật kết hợp (khối D) và phân cụm k-means (khối F) | Tập train 28.032 / test 7.008; k-means trên 5 cột số chuẩn hóa (`k = 2..10`) | Luật chủ đạo giữ độ tin cậy trên test; cụm k-means phản ánh cấu trúc lớp | Luật `00–06h → Light_Load` giữ `confidence = 1,000` trên test; trên train luật `Medium_Load` đạt tới `0,860` `[d_01]`, nhưng trên test chỉ còn 2/12 luật `Medium_Load` đạt ≥ `0,6` (`0,658`, `0,601`) và 6/6 luật `Maximum_Load` tụt xuống `0,276`–`0,290` `[d_03]`. K-means chọn `k = 5` (silhouette `0,544`): cụm 1 tách 100% `Light_Load` (`9.352` mốc); cụm 0 và 3 lẫn `Medium/Maximum`, cụm 2 lẫn `Light/Medium` (`Maximum` chỉ `201` mốc), cụm 4 nghiêng `Light_Load` (`58,2%`) `[f_01, f_02]` | **Đạt về tính nhất quán.** Cả luật kết hợp lẫn phân cụm đều xác nhận `Light_Load` tách biệt rõ nhất; luật `Medium/Maximum` suy yếu mạnh trên tập kiểm tra trùng khớp với hiện tượng đổi lịch ở phân lớp, còn k-means chỉ tách rạch ròi được cụm `Light_Load` ban đêm. |
| **KT12** | Kiểm thử tự động toàn bộ mã nguồn, giao diện và tính tái lập | Bộ test `tests/`, `scripts/doctor.py`, `scripts/tasks.py check`, `SEED = 4759` | 0 test đỏ, 0 lỗi môi trường/dữ liệu/tệp > 1 MB, chạy lại ra cùng kết quả | `pytest` xanh toàn bộ (không có test đỏ); `doctor.py` đạt 15/15; `tasks.py check` 0 lỗi | **Đạt.** Đảm bảo tính tái lập hoàn toàn qua `python run_all.py` và tuân thủ mọi quy ước nhóm. |

## 5.1.3 Tổng hợp kết quả kiểm thử

Trong tổng số **12 ca kiểm thử**, có **9 ca Đạt** (`KT01`–`KT04`, `KT08`–`KT12`) và **3 ca Chưa đạt kỳ vọng mục tiêu** (`KT05`, `KT06`, `KT07`). Điểm quan trọng là cả ba ca chưa đạt đều không xuất phát từ lỗi cài đặt mà quy về cùng một bản chất của dữ liệu năm 2018: lịch phụ tải cực đại dịch chuyển từ buổi chiều (tháng 3–10) sang buổi tối (tháng 11–2), trong khi nguyên nhân dịch chuyển là **UNKNOWN** vì tài liệu không mô tả cách gán nhãn `Load_Type`. Kết quả đánh giá chi tiết các độ đo và phân tích sâu nguyên nhân lỗi được trình bày tiếp ở mục 5.2 và mục 5.3.
