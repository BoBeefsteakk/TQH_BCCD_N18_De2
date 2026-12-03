# Từ điển dữ liệu và thống kê mô tả (chủ: Huấn)

> Nguồn dữ liệu: **UCI Steel Industry Energy Consumption** (nhà máy thép Gwangyang, năm 2018), tải từ `config.DATA_URL`.
> Kích thước tệp gốc `data/raw/steel.csv`: **2.731.389 byte** (`SHA-256`: `9b1cee6f9cb9cd9df2b95814ca90a9a2ff15b7f5f1fba0fae3c643e82072eacc`, đã xác nhận ở T001).
> Quy mô: **35.040 bản ghi** (chu kỳ 15 phút trong trọn năm 2018, 96 mốc/ngày × 365 ngày) × **11 cột gốc**; **0** giá trị thiếu, **0** dòng trùng lặp, **0** dòng vô lý (đối chiếu `results/tables/b_01_chat_luong_truoc.csv`, `b_02_chat_luong_sau.csv`).
> Dữ liệu sạch lưu tại `data/clean/steel_clean.csv` gồm **35.040 dòng × 14 cột** (11 cột gốc + 3 cột dẫn xuất: `hour`, `month`, `is_outlier`).

---

## 1. Từ điển dữ liệu gốc (11 cột)

| Cột | Ý nghĩa | Kiểu | Đơn vị | Khoảng giá trị | Vai trò (đặc trưng / đích / loại) |
|---|---|---|---|---|---|
| `date` | Thời điểm ghi nhận đo đạc (chu kỳ 15 phút) | Chuỗi ngày giờ (`%d/%m/%Y %H:%M`; sau làm sạch: `datetime64`) | Ngày/giờ | `01/01/2018 00:00` – `31/12/2018 23:45` (35.040 mốc duy nhất; mốc `00:00` nằm cuối khối 96 dòng mỗi ngày) | Thời gian (dùng chia tập theo thời gian và tách `hour`, `month`; không đưa trực tiếp vào mô hình) |
| `Usage_kWh` | Điện năng tác dụng tiêu thụ trong khoảng 15 phút | Số thực (`float64`) | kWh | `0,00` – `157,18` | **Đích hồi quy** (`config.TARGET_REG`); loại khỏi đặc trưng phân lớp (`config.CLS_EXCLUDE_COLS`) |
| `Lagging_Current_Reactive.Power_kVarh` | Công suất phản kháng dòng trễ pha (tải cảm) | Số thực (`float64`) | kVarh | `0,00` – `96,91` | **Đặc trưng** số (phân lớp & hồi quy đầy đủ; bỏ ở bản đối chứng `reg_no_physics`) |
| `Leading_Current_Reactive_Power_kVarh` | Công suất phản kháng dòng sớm pha (tải dung) | Số thực (`float64`) | kVarh | `0,00` – `27,76` | **Đặc trưng** số (phân lớp & hồi quy đầy đủ; bỏ ở bản đối chứng `reg_no_physics`) |
| `CO2(tCO2)` | Lượng phát thải khí CO2 ước tính trong chu kỳ 15 phút | Số thực (`float64`) | tCO2 (tấn CO2) | `0,00` – `0,07` (8 mức rời rạc: `0,00; 0,01; …; 0,07`) | **Loại** (`config.LEAKY_COLS`): rò rỉ dữ liệu, tương quan Pearson `0,988` với `Usage_kWh` (`b_03`) |
| `Lagging_Current_Power_Factor` | Hệ số công suất dòng trễ pha | Số thực (`float64`) | % | `0,00` – `100,00` | **Đặc trưng** số (phân lớp & hồi quy đầy đủ; bỏ ở bản đối chứng `reg_no_physics`) |
| `Leading_Current_Power_Factor` | Hệ số công suất dòng sớm pha | Số thực (`float64`) | % | `0,00` – `100,00` | **Đặc trưng** số (phân lớp & hồi quy đầy đủ; bỏ ở bản đối chứng `reg_no_physics`) |
| `NSM` | Số giây tính từ nửa đêm (*Number of Seconds from Midnight*) | Số nguyên (`int64`) | Giây (s) | `0` – `85.500` (96 mốc cách đều 900 s) | **Đặc trưng** số (thay cho `hour` vì cùng thông tin nhưng thang đo mịn hơn) |
| `WeekStatus` | Phân loại ngày thường hay cuối tuần | Chuỗi phân loại (`str`) | Không thứ nguyên | 2 giá trị: `Weekday`, `Weekend` | **Đặc trưng** phân loại (mã hóa one-hot) |
| `Day_of_week` | Thứ trong tuần | Chuỗi phân loại (`str`) | Không thứ nguyên | 7 giá trị: `Monday`, `Tuesday`, `Wednesday`, `Thursday`, `Friday`, `Saturday`, `Sunday` | **Đặc trưng** phân loại (mã hóa one-hot) |
| `Load_Type` | Chế độ phụ tải điện của nhà máy | Chuỗi phân loại (`str`) | Không thứ nguyên | 3 lớp: `Light_Load`, `Medium_Load`, `Maximum_Load` | **Đích phân lớp** (`config.TARGET_CLS`); loại khỏi đặc trưng hồi quy (`config.REG_EXCLUDE_COLS`) |

---

## 2. Các cột dẫn xuất trong dữ liệu sạch (`data/clean/steel_clean.csv`)

Ba cột dưới đây do `src/data_prep.clean()` tạo thêm khi tiền xử lý (đối chiếu `results/tables/b_02_chat_luong_sau.csv`):

| Cột | Ý nghĩa | Kiểu | Đơn vị | Khoảng giá trị | Vai trò |
|---|---|---|---|---|---|
| `hour` | Giờ trong ngày tách từ `date` (`hour = NSM // 3600`) | Số nguyên (`int32`) | Giờ (h) | `0` – `23` (24 giá trị) | Phục vụ biểu đồ khám phá (khối C) và rời rạc hóa khung giờ (khối D); **không** đưa vào mô hình vì trùng 100% thông tin với `NSM` (quyết định 22/11/2026) |
| `month` | Tháng trong năm tách từ `date` | Số nguyên (`int32`) | Tháng | `1` – `12` (12 giá trị) | Phục vụ phân tích lỗi theo giai đoạn; **không** đưa vào mô hình vì tập kiểm tra cuối năm chứa tháng chưa có trong tập huấn luyện |
| `is_outlier` | Cờ đánh dấu dòng có ít nhất một cột số (trừ `NSM`) là ngoại lai theo quy tắc `1,5 × IQR` | Luận lý (`bool`) | Không thứ nguyên | `False` (25.495 dòng; 72,76%) / `True` (9.545 dòng; 27,24%) | Chỉ dùng mô tả (`config.OUTLIER_POLICY = "flag"`), **không** xóa dòng và **không** đưa vào mô hình |

---

## 3. Phân loại thuộc tính

- **Theo kiểu dữ liệu (11 cột gốc):**
  - **Thời gian (1 cột):** `date`.
  - **Số (7 cột):** `Usage_kWh`, `Lagging_Current_Reactive.Power_kVarh`, `Leading_Current_Reactive_Power_kVarh`, `CO2(tCO2)`, `Lagging_Current_Power_Factor`, `Leading_Current_Power_Factor` (liên tục/đo đạc), `NSM` (số nguyên rời rạc theo bước 900 s).
  - **Phân loại (3 cột):** `WeekStatus` (nhị phân), `Day_of_week` (7 danh mục), `Load_Type` (3 lớp thứ bậc phụ tải).
- **Theo vai trò mô hình hóa (theo `src/config.py` và `src/data_prep.feature_columns`):**
  - **Đặc trưng đầu vào chuẩn (7 cột gốc → 14 cột sau one-hot):** 5 cột số (`FEATURE_COLS_NUMERIC`) + 2 cột phân loại (`WeekStatus`, `Day_of_week`).
  - **Đích:** `Load_Type` (phân lớp) và `Usage_kWh` (hồi quy).
  - **Loại bỏ vì rò rỉ:** `CO2(tCO2)` (tương quan `0,988` với `Usage_kWh`, theo `results/tables/b_03_kiem_ro_ri.csv`).
  - **Loại bỏ ở bản đối chứng hồi quy (`reg_no_physics`):** 4 cột công suất phản kháng và hệ số công suất (`REG_NO_PHYSICS_COLS`) do quan hệ vật lý trực tiếp với `Usage_kWh`.

---

## 4. Thống kê mô tả các thuộc tính số (35.040 bản ghi)

Số liệu tính trực tiếp từ `src/data_prep.load_raw()` trên `data/raw/steel.csv`; số lượng ngoại lai theo `1,5 × IQR` khớp `results/tables/b_01_chat_luong_truoc.csv`.

| Cột | Trung bình | Độ lệch chuẩn | Min | Q1 (25%) | Trung vị (50%) | Q3 (75%) | Max | Số giá trị `= 0` | Ngoại lai `1,5×IQR` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Usage_kWh` | 27,39 | 33,44 | 0,00 | 3,20 | 4,57 | 51,24 | 157,18 | 1 | 328 (0,94%) |
| `Lagging_Current_Reactive.Power_kVarh` | 13,04 | 16,31 | 0,00 | 2,30 | 5,00 | 22,64 | 96,91 | 7.194 | 1.059 (3,02%) |
| `Leading_Current_Reactive_Power_kVarh` | 3,87 | 7,42 | 0,00 | 0,00 | 0,00 | 2,09 | 27,76 | 23.610 | 7.759 (22,14%) |
| `CO2(tCO2)` | 0,0115 | 0,0162 | 0,00 | 0,00 | 0,00 | 0,02 | 0,07 | 20.990 | 437 (1,25%) |
| `Lagging_Current_Power_Factor` | 80,58 | 18,92 | 0,00 | 63,32 | 87,96 | 99,02 | 100,00 | 1 | 1 (0,00%) |
| `Leading_Current_Power_Factor` | 84,37 | 30,46 | 0,00 | 99,70 | 100,00 | 100,00 | 100,00 | 1 | 8.327 (23,76%) |
| `NSM` | 42.750,00 | 24.940,53 | 0 | 21.375 | 42.750 | 64.125 | 85.500 | 365 | 0 (0,00%) |

**Nhận xét nhanh về phân bố số:**
- `Usage_kWh` và `Lagging_Current_Reactive.Power_kVarh` lệch phải mạnh (trung bình lớn hơn nhiều so với trung vị: `27,39` so với `4,57 kWh`), phản ánh trạng thái nền phụ tải thấp chiếm hơn một nửa thời gian và các đợt tăng vọt khi lò/dây chuyền vận hành ở chế độ trung bình và cực đại.
- `Leading_Current_Reactive_Power_kVarh` có **67,38%** bản ghi bằng `0,00` (23.610 dòng), còn `Leading_Current_Power_Factor` có Q1 là `99,70%` và trung vị/Q3 đều là `100,00%`; vì khoảng tứ phân vị rất hẹp nên quy tắc `1,5 × IQR` đánh dấu số lượng ngoại lai rất lớn (7.759 và 8.327 dòng) dù đây là trạng thái vận hành bình thường.
- `NSM` phân bố đều hoàn toàn trên 96 mốc trong ngày (mỗi mốc xuất hiện đúng 365 lần), không có ngoại lai.

---

## 5. Thống kê tần suất các thuộc tính phân loại và biến đích

### 5.1 Biến đích phân lớp `Load_Type`

| Lớp `Load_Type` | Toàn bộ (35.040) | Tỉ lệ toàn bộ | Huấn luyện (80% đầu: 28.032) | Kiểm tra (20% cuối: 7.008) |
|---|---:|---:|---:|---:|
| `Light_Load` | 18.072 | 51,58% | 14.368 (51,26%) | 3.704 (52,85%) |
| `Medium_Load` | 9.696 | 27,67% | 7.808 (27,85%) | 1.888 (26,94%) |
| `Maximum_Load` | 7.272 | 20,75% | 5.856 (20,89%) | 1.416 (20,21%) |
| **Tổng** | **35.040** | **100,00%** | **28.032 (100,00%)** | **7.008 (100,00%)** |

*(Tập huấn luyện: `01/01/2018` – `19/10/2018`; tập kiểm tra: `20/10/2018` – `31/12/2018`, chia theo thứ tự dòng bằng `src/data_prep.time_split()`. Ba lớp có mức mất cân bằng vừa phải với lớp đa số `Light_Load` chiếm 51,58%, phù hợp lý do nhóm chọn F1 macro làm độ đo chính.)*

### 5.2 Thuộc tính thời gian phân loại (`WeekStatus`, `Day_of_week`)

| Thuộc tính | Giá trị | Số bản ghi | Số ngày tương ứng | Tỉ lệ |
|---|---|---:|---:|---:|
| `WeekStatus` | `Weekday` | 25.056 | 261 | 71,51% |
| `WeekStatus` | `Weekend` | 9.984 | 104 | 28,49% |
| `Day_of_week` | `Monday` | 5.088 | 53 | 14,52% |
| `Day_of_week` | `Tuesday` | 4.992 | 52 | 14,25% |
| `Day_of_week` | `Wednesday` | 4.992 | 52 | 14,25% |
| `Day_of_week` | `Thursday` | 4.992 | 52 | 14,25% |
| `Day_of_week` | `Friday` | 4.992 | 52 | 14,25% |
| `Day_of_week` | `Saturday` | 4.992 | 52 | 14,25% |
| `Day_of_week` | `Sunday` | 4.992 | 52 | 14,25% |

*(Năm 2018 bắt đầu vào thứ Hai `01/01/2018` và kết thúc vào thứ Hai `31/12/2018`, nên có 53 ngày `Monday` và 52 ngày cho mỗi thứ còn lại; khớp `results/tables/b_07_ti_le_lop_theo_thu.csv`.)*
