# Báo cáo — phần của Việt (bản viết để chép sang Google Docs)

Gồm: Chương 3 (T011), mục 4.1.4, 4.3, 4.4.3 và 4.5 (T016), Chương 6 (T012). Số liệu lấy từ `results/tables/` (tên bảng trong ngoặc vuông); số về chia tập lấy từ `src/config.py` và `data_prep.time_split`, khớp mục 4.4.1 của Phi. Nhãn **UNKNOWN** giữ nguyên đến khi có bằng chứng. Dấu phẩy thập phân trong văn bản.

Trạng thái (07/12/2026): bản nháp đầy đủ của Chương 3 (Bảng 3.1 chờ Huấn xác nhận; Hình 3.1 chưa vẽ) và bản nháp đầu của Chương 6.

Cập nhật 13/12/2026: bản nháp đầu của mục 4.1.4, 4.3, 4.4.3 và 4.5 (T016). 14/12: sửa theo góp ý của Phi, dẫn Hình 4.8 (`c_13`) ở mục 4.3.

---

# CHƯƠNG 3. THIẾT KẾ SƠ BỘ

Chương này trình bày kế hoạch phân tích trước khi cài đặt. Kế hoạch gồm: quy trình phân tích, các bước tiền xử lý, các biểu đồ dự kiến, thuật toán và độ đo, cách chia tập dữ liệu. Mỗi lựa chọn đều kèm lý do. Kết quả thực hiện được trình bày ở Chương 4 và 5.

## 3.1 Quy trình phân tích: CRISP-DM

Nhóm làm theo quy trình CRISP-DM (Cross-Industry Standard Process for Data Mining), gồm sáu pha. Bảng dưới đây cho biết mỗi pha nằm ở chương nào trong báo cáo:

| Pha CRISP-DM | Việc cụ thể trong đề tài | Trình bày ở |
|---|---|---|
| Hiểu nghiệp vụ | Bối cảnh điện lực và nhà máy thép, người dùng kết quả, ba câu hỏi phân tích | Chương 1 |
| Hiểu dữ liệu | Nguồn, từ điển dữ liệu, thống kê mô tả, các hình khám phá | Chương 2, mục 4.2 |
| Chuẩn bị dữ liệu | Kiểm chất lượng, kiểm rò rỉ, tạo đặc trưng, mã hóa, chuẩn hóa, giảm chiều, rời rạc hóa | Mục 4.1, phần rời rạc hóa ở 4.3 |
| Mô hình hóa | Luật kết hợp, phân lớp, hồi quy, phân cụm | Mục 4.3 đến 4.5 |
| Đánh giá | Ca kiểm thử, độ đo, phân tích lỗi, thử điều chỉnh | Chương 5 |
| Triển khai | Chỉ dừng ở đề xuất cách dùng kết quả, vì đề không yêu cầu đưa vào vận hành | Chương 6 |

**[Hình 3.1. Sơ đồ quy trình CRISP-DM áp dụng cho đề tài]**. Cần vẽ: sáu ô xếp vòng theo thứ tự trên, có mũi tên hai chiều giữa "Hiểu dữ liệu" và "Chuẩn bị dữ liệu", và mũi tên quay lại từ "Đánh giá" về "Hiểu nghiệp vụ". Ghi chú trên mũi tên quay lại: "phát hiện rò rỉ CO2 và công thức công suất, quay lại chỉnh tập đặc trưng".

Nhóm chọn CRISP-DM vì ba lý do. Thứ nhất, đây là quy trình **lặp**: các pha không chạy một chiều, kết quả của pha sau có thể buộc quay lại pha trước. Điều này đã xảy ra trong đề tài. Ở pha hiểu dữ liệu, nhóm thấy CO2 gần như là một hàm của `Usage_kWh` (tương quan 0,988 [b_03]) và cột giờ trùng thông tin với `NSM`. Nhóm phải quay lại pha chuẩn bị dữ liệu để bỏ các cột này khỏi đặc trưng. Thứ hai, CRISP-DM bắt đầu từ câu hỏi nghiệp vụ, khớp với yêu cầu của đề: mọi phân tích phải trả lời được ba câu hỏi ở mục 1.3. Thứ ba, sáu pha tương ứng gần một-một với cấu trúc chương mà đề yêu cầu, nên dễ đối chiếu. So với KDD, CRISP-DM có thêm pha hiểu nghiệp vụ và pha triển khai. So với SEMMA, CRISP-DM không gắn với một công cụ cụ thể.

## 3.2 Kế hoạch tiền xử lý

Kế hoạch gồm năm bước theo thứ tự. Mỗi bước nêu việc làm và lý do.

1. **Kiểm chất lượng.** Đếm giá trị thiếu, dòng trùng lặp, giá trị vô lý và ngoại lai. Giá trị vô lý gồm hệ số công suất ngoài khoảng 0 đến 100, `NSM` ngoài một ngày và đại lượng đo âm. Ngoại lai tính theo quy tắc 1,5 lần khoảng tứ phân vị (IQR). Kết quả ghi thành bảng trước và sau làm sạch [b_01, b_02]. Ngoại lai chỉ được **đánh dấu**, không xóa. Lý do: điện năng và công suất phản kháng lớn chính là lúc nhà máy chạy chế độ cực đại; xóa đi thì mất đúng lớp `Maximum_Load` mà bài toán cần nhận biết.
2. **Kiểm rò rỉ thông tin.** Đề yêu cầu kiểm xem CO2 có gần như suy ra trực tiếp từ `Usage_kWh` hay không. Nhóm kiểm thêm hai điều: `Load_Type` có suy ra được từ `Usage_kWh` không, và `Usage_kWh` có suy ra được từ các đại lượng đo khác không [b_03]. Nguyên tắc: cột nào gần như là đáp án thì không dùng làm đầu vào. Vì vậy CO2 bị loại khỏi mọi bài toán. Phân lớp không dùng `Usage_kWh`; hồi quy không dùng `Load_Type`.
3. **Tạo đặc trưng và mã hóa.** Tách giờ và tháng từ chuỗi ngày. Hai cột phân loại (loại ngày, thứ trong tuần) được mã hóa one-hot. Không đưa cột giờ vào mô hình vì nó bằng `NSM` chia 3600, chỉ dùng cho biểu đồ và luật kết hợp. Không đưa cột tháng vào mô hình vì tập kiểm tra là cuối năm, có những tháng mà tập huấn luyện chưa thấy.
4. **Chuẩn hóa.** Dùng `StandardScaler` cho các mô hình dựa vào khoảng cách hoặc hệ số: k-NN, hồi quy logistic, hồi quy tuyến tính, k-means và PCA. Lý do: `NSM` lên tới 85.500, còn hệ số công suất chỉ từ 0 đến 100. Nếu không chuẩn hóa, `NSM` sẽ lấn át các cột còn lại. Bộ chuẩn hóa nằm trong pipeline của mô hình nên chỉ được khớp trên phần dữ liệu huấn luyện của từng lần kiểm định chéo.
5. **Giảm chiều và rời rạc hóa.** PCA giữ ít nhất 95% phương sai (`PCA_VARIANCE`), khớp trên tập huấn luyện. Kết quả dùng để so sánh mô hình có và không giảm chiều (mục 4.4.3). Riêng luật kết hợp cần dữ liệu rời rạc: khung giờ chia theo 4 mốc 0, 6, 12, 18 và 24 giờ (`HOUR_BIN_EDGES`). Mức tiêu thụ và mức hệ số công suất chia 3 mức thấp, trung bình, cao theo **tam phân vị của tập huấn luyện**. Chia theo tam phân vị thì mỗi mức có khoảng một phần ba số mẫu, nên không mức nào quá hiếm để Apriori bỏ sót.

## 3.3 Danh mục biểu đồ dự kiến

Đề yêu cầu ít nhất 8 biểu đồ thuộc ít nhất 4 loại. Mỗi hình phải có tiêu đề, nhãn trục, đơn vị và một nhận xét. Bảng 3.1 liệt kê các hình dự kiến và câu hỏi mà mỗi hình phục vụ.

**Bảng 3.1. Danh mục biểu đồ dự kiến** (lấy từ dàn ý báo cáo; **chờ Huấn xác nhận**, số hình có thể đổi)

| Hình | Loại | Nội dung | Câu hỏi phục vụ | Mục |
|---|---|---|---|---|
| 4.1 | Kết quả mô hình | Phương sai tích lũy theo số thành phần PCA | Chuẩn bị dữ liệu | 4.1 |
| 4.2 | Phân bố | Histogram hoặc hộp `Usage_kWh` theo `Load_Type` | Câu 2 | 4.2 |
| 4.3 | So sánh nhóm | Hộp `Usage_kWh` theo thứ trong tuần | Câu 1 | 4.2 |
| 4.4 | Thời gian | Heatmap giờ × thứ, tỉ lệ từng `Load_Type` | Câu 1 | 4.2 |
| 4.5 | Thời gian | Đường phụ tải của một số ngày điển hình | Câu 1 | 4.2 |
| 4.6 | Quan hệ | Tán xạ công suất phản kháng và điện năng | Câu 3 | 4.2 |
| 4.7 | Quan hệ | Ma trận tương quan các thuộc tính số | Câu 3 | 4.2 |
| 4.8 | Quan hệ | Tán xạ support và confidence của các luật | Câu 1 | 4.3 |
| 4.9 | Kết quả mô hình | Ma trận nhầm lẫn của mô hình phân lớp tốt nhất | Câu 2 | 4.4 |
| 4.10 | Kết quả mô hình | Độ quan trọng thuộc tính của cây quyết định | Câu 3 | 4.4 |
| 4.11 | Kết quả mô hình | Đường khuỷu tay và silhouette theo k | Chọn tham số k-means | 4.5 |
| 4.12 | Quan hệ | Các cụm trên hai thành phần chính đầu tiên | Câu 1, 2 | 4.5 |

Danh mục có 12 hình thuộc 5 loại, vượt yêu cầu tối thiểu, nên còn dư nếu phải bỏ một hai hình. Ba câu hỏi đều có hình riêng.

## 3.4 Thuật toán và độ đo, kèm lý do

**Bảng 3.2. Thuật toán và độ đo**

| Việc | Thuật toán | Độ đo | Lý do chọn |
|---|---|---|---|
| Luật kết hợp | Apriori, chỉ giữ luật có vế phải là `Load_Type` | support, confidence, lift | Chỉ có 15 mục và 28.032 giao dịch, Apriori chạy nhanh và dễ giải thích từng bước. FP-growth cho cùng kết quả nên không cần |
| Phân lớp `Load_Type` | Cây quyết định, k-NN, hồi quy logistic | F1 macro (chính); accuracy, precision, recall, F1 từng lớp; ma trận nhầm lẫn | Ba họ khác nhau: luật nếu–thì, khoảng cách, tuyến tính. Cây cho luật đọc được |
| Hồi quy `Usage_kWh` | Hồi quy tuyến tính, cây hồi quy | RMSE (chính); MAE, R² | Một mốc tuyến tính và một mô hình bắt được quan hệ phi tuyến |
| Phân cụm | k-means trên đặc trưng số đã chuẩn hóa | Inertia (khuỷu tay), silhouette | Đơn giản, chạy nhanh. Đối chiếu cụm với `Load_Type` cho biết cấu trúc tự nhiên của dữ liệu có khớp với nhãn không |
| Giảm chiều | PCA giữ 95% phương sai | Tỉ lệ phương sai giải thích; độ đo của mô hình trước và sau | Bỏ phần trùng thông tin giữa các cột tương quan mạnh; kiểm xem giảm chiều có làm mô hình kém đi không |

**Lý do chọn độ đo chính.** Lớp `Light_Load` chiếm 51,6% số mẫu, nên một mô hình luôn đoán "nhẹ" đã đạt accuracy khoảng một nửa. Accuracy vì vậy dễ đánh lừa. F1 macro tính F1 cho từng lớp rồi lấy trung bình không trọng số. Như vậy lớp `Maximum_Load` (20,8% số mẫu, quan trọng nhất với bên điện lực) được tính ngang với lớp lớn nhất. Nhóm vẫn báo chỉ số của từng lớp để thấy mô hình yếu ở lớp nào. Với hồi quy, RMSE có cùng đơn vị kWh với đích nên dễ hiểu. RMSE cũng phạt nặng các sai số lớn, mà sai số lớn rơi vào lúc phụ tải cao, đúng thời điểm cần dự báo đúng. MAE và R² được báo kèm để so sánh.

**Lý do chọn độ đo cho luật kết hợp.** Support cho biết luật phổ biến đến đâu, confidence cho biết luật đúng đến đâu. Lift so confidence với tỉ lệ nền của lớp ở vế phải. Lift lớn hơn 1 nghĩa là vế trái thực sự làm tăng khả năng của lớp đó, không chỉ do lớp ấy vốn đã phổ biến. Lift quan trọng vì `Light_Load` chiếm hơn một nửa dữ liệu: một luật dẫn tới `Light_Load` với confidence 0,6 thật ra gần như không thêm thông tin. Ngưỡng ban đầu là support 0,05, confidence 0,6, lift 1 (`MIN_SUPPORT`, `MIN_CONFIDENCE`, `MIN_LIFT`). Ngưỡng được chỉnh nếu ra quá nhiều hoặc quá ít luật. Đề yêu cầu diễn giải ít nhất 5 luật.

**Lý do chọn tham số k-means.** Thử k từ 2 đến 10 (`KMEANS_K_MIN`, `KMEANS_K_MAX`), mỗi k khởi tạo 10 lần (`N_KMEANS_INIT`) với hạt giống cố định. Chọn k ở chỗ đường inertia gãy (khuỷu tay) và đối chiếu với silhouette cao. Hai tiêu chí bổ sung cho nhau: inertia luôn giảm khi tăng k, còn silhouette phạt việc chia quá nhỏ. Tài liệu chương phân cụm của học phần nhóm chưa có (**UNKNOWN**), nên cách chọn tham số này dựa trên cách làm phổ biến và được ghi rõ để kiểm lại.

**Chọn tham số của các mô hình phân lớp và hồi quy.** Mỗi mô hình có một lưới tham số trong `src/config.py`: độ sâu của cây, số láng giềng của k-NN, hệ số điều chuẩn C của hồi quy logistic. Tham số được chọn bằng tìm kiếm lưới với kiểm định chéo trên tập huấn luyện, và mô hình tốt nhất cũng được chọn theo F1 macro kiểm định chéo. Không dùng tập kiểm tra để chọn tham số hay mô hình. Tập kiểm tra chỉ dùng để báo kết quả, gồm cả kết quả của các điều chỉnh đã thử ở mục 5.3.4.

## 3.5 Chiến lược chia tập

Dữ liệu là chuỗi thời gian 15 phút: hai mốc liền kề gần như giống nhau. Nếu chia ngẫu nhiên, một mốc nằm ở tập huấn luyện còn mốc ngay sau nó nằm ở tập kiểm tra. Khi đó mô hình chỉ cần "nhớ" mốc bên cạnh, và điểm số cao giả, không phản ánh khả năng dự báo thời điểm chưa thấy. Vì vậy nhóm **chia theo thời gian**, theo thứ tự dòng của tệp (`SPLIT_MODE`, `TEST_FRACTION`):

- **Tập huấn luyện:** 80% đầu năm, 28.032 dòng, đến hết ngày 19/10/2018.
- **Tập kiểm tra:** 20% cuối năm, 7.008 dòng, từ ngày 20/10/2018.

Chia theo thứ tự dòng thay vì theo chuỗi ngày vì trong tệp gốc, mốc 00:00 của mỗi ngày nằm ở cuối khối 96 dòng của ngày đó (mục 4.1.1).

Ba nguyên tắc đi kèm để không rò rỉ thông tin từ tập kiểm tra:

1. **Mọi phép khớp chỉ dùng tập huấn luyện**, rồi áp sang tập kiểm tra. Các phép khớp gồm chuẩn hóa, PCA, xếp hạng thuộc tính, tam phân vị để rời rạc hóa và chọn tham số. Chẳng hạn ngưỡng "tiêu thụ cao" tính từ tập huấn luyện, không nhìn tập kiểm tra.
2. **Kiểm định chéo 5 lần** (`CV_FOLDS`) chỉ chạy trong tập huấn luyện để chọn tham số. Với phân lớp, kiểm định chéo là phân tầng: mỗi lần giữ tỉ lệ ba lớp gần giống toàn tập. Với hồi quy, đích là số liên tục nên dùng kiểm định chéo thường. Thứ tự dòng không bị xáo trộn, nên mỗi phần gần với một đoạn thời gian liền nhau.
3. **Cố định ngẫu nhiên** bằng một hạt giống chung (`SEED = 4759`) cho mọi `random_state`, để chạy lại `python run_all.py` ra đúng các con số.

**Hạn chế đã biết.**

1. **Tập kiểm tra là cuối năm** (từ 20/10 đến 31/12). Tập huấn luyện có tháng 1 và 2 nhưng phần lớn là tháng 3 đến 10, nên mô hình chủ yếu học lịch phụ tải của các tháng này. Vì vậy kết quả trên tập kiểm tra có thể thấp hơn trường hợp chia ngẫu nhiên. Đổi lại, con số đó gần với cách dùng thật: học từ quá khứ để nhận biết tương lai.
2. **Tỉ lệ lớp chỉ gần nhau trên tổng thể.** `Light_Load` chiếm 51,3% ở tập huấn luyện và 52,9% ở tập kiểm tra. Nhưng chia theo khung giờ thì hai tập lệch nhiều: ở tập kiểm tra, buổi chiều ít phụ tải cực đại hơn hẳn còn buổi tối nhiều hơn hẳn so với tập huấn luyện, vì giờ cao điểm đổi theo mùa. Mô hình học "buổi chiều thường là cực đại" từ tập huấn luyện sẽ sai ở các giờ này.
3. **Kiểm định chéo không đi theo chiều thời gian.** Các lần chia không xáo trộn nhưng cũng không chỉ học từ quá khứ: trong bốn trên năm lần, một phần dữ liệu huấn luyện nằm sau phần dùng để đánh giá (lần đầu, đánh giá tháng 1 và 2, học hoàn toàn từ các tháng sau). Ngoài ra bốn trên năm phần đánh giá thuộc tháng 3 đến 10, chỉ phần đầu có lịch mùa lạnh giống tập kiểm tra, nên điểm trung bình chưa phản ánh đủ sự đổi mùa. Vì vậy điểm kiểm định chéo có thể cao hơn điểm trên tập kiểm tra; nhóm dùng nó để so các mô hình với nhau, còn kết quả cuối là điểm trên tập kiểm tra.

---

# CHƯƠNG 4. CÀI ĐẶT (phần của Việt)

## 4.1.4 Giảm chiều và xếp hạng thuộc tính (thuộc mục 4.1)

Nhóm thử hai cách giảm chiều trên 14 cột đặc trưng của mục 4.1.3, đều chỉ khớp trên tập huấn luyện rồi áp sang tập kiểm tra.

**PCA.** Nhóm chuẩn hóa 14 cột rồi giữ số thành phần chính nhỏ nhất đạt ít nhất 95% phương sai (`PCA_VARIANCE` trong `src/config.py`). Phải chuẩn hóa trước vì `NSM` lên tới 85.500 còn hệ số công suất chỉ từ 0 đến 100 [b_09]; nếu không, thành phần chính đầu tiên gần như chỉ là `NSM`. Kết quả còn 9 thành phần, giữ 97,5% phương sai; 8 thành phần mới đạt 93,7%, chưa đủ ngưỡng [b_04]. Hai thành phần đầu giải thích 27,1% và 16,5%, còn PC4 đến PC7 mỗi thành phần gần đúng 8,3%. Phương sai trải khá đều trên nhiều hướng, nên PCA chỉ bớt được 5 trong 14 cột.

**Xếp hạng thuộc tính.** Nhóm đo thông tin tương hỗ (mutual information) giữa từng cột và đích. Cách đo này bắt được cả quan hệ phi tuyến và không phụ thuộc mô hình nào [b_05].

- Với `Load_Type`, ba cột đứng đầu là `NSM` (0,627), hệ số công suất (HSCS) trễ (0,406) và công suất phản kháng trễ (0,328). Các cột thứ trong tuần đều dưới 0,03, cao nhất là chủ nhật (0,029).
- Với `Usage_kWh`, HSCS trễ (1,335) và công suất phản kháng trễ (0,874) đứng trên `NSM` (0,466), phù hợp với quan hệ kỹ thuật giữa điện năng và các đại lượng này (mục 4.4).
- Hai cột ngày thường và cuối tuần luôn có điểm bằng nhau vì cột này là phần bù của cột kia.

Xếp hạng này không hoàn toàn trùng với độ quan trọng của cây quyết định: cây cũng xếp `NSM` đầu (0,73) nhưng HSCS trễ chỉ được 0,029 [g_07]. Hai cách đo trả lời hai câu hỏi khác nhau: thông tin tương hỗ xét từng cột riêng lẻ, còn độ quan trọng của cây xét một cột khi mô hình đã có các cột khác. Nhóm dùng bảng xếp hạng để đối chiếu, không dùng để bỏ cột; quyết định có dùng PCA hay không dựa trên so sánh ở mục 4.4.3.

## 4.3 Mẫu thường xuyên, luật kết hợp và tương quan

### 4.3.1 Rời rạc hóa và khai phá luật

Mỗi mốc 15 phút là một giao dịch gồm năm mục: khung giờ (0–6h, 6–12h, 12–18h, 18–24h), mức tiêu thụ `Usage_kWh`, mức hệ số công suất (HSCS) trễ, loại ngày `WeekStatus` và nhãn `Load_Type`. Hai thuộc tính số được chia ba mức thấp, trung bình, cao theo tam phân vị của tập huấn luyện; tập kiểm tra dùng lại đúng các ngưỡng đó. HSCS sớm không chia được ba mức vì trung vị và tứ phân vị trên của nó đều bằng 100 [b_09].

Nhóm dùng Apriori (thư viện mlxtend) với support ≥ 0,05, confidence ≥ 0,6, lift ≥ 1,0 (`src/config.py`) và chỉ giữ luật có vế phải là `Load_Type`. Kết quả có 52 luật: 34 luật dẫn tới `Light_Load`, 12 tới `Medium_Load`, 6 tới `Maximum_Load` [d_01]. Để kiểm độ bền, nhóm tính lại 52 luật này trên tập kiểm tra (20/10 đến 31/12) [d_03]. Lift không vượt quá 1 chia tỉ lệ của lớp ở vế phải, nên luật dẫn tới `Light_Load` (khoảng một nửa số mốc) dù đúng 100% cũng chỉ có lift 1,95; lift cao của các luật dẫn tới cực đại không có nghĩa là chúng đáng tin hơn.

Hình 4.8 (`c_13_luat_ket_hop_support_confidence.png`) biểu diễn cả 52 luật theo support và confidence, màu theo vế phải, cỡ điểm theo lift. Các luật dẫn tới cực đại có lift cao nhất (3,54–3,76) nhưng support thấp (dưới 0,11) [d_01]; ngược lại, các luật dẫn tới `Light_Load` có lift thấp nhất nhưng chiếm hết các điểm có support trên 0,17.

**Bảng 4.3.** Sáu luật tiêu biểu trên tập huấn luyện và tập kiểm tra [d_01, d_03]

| # | Luật | Support | Confidence huấn luyện | Lift huấn luyện | Confidence kiểm tra |
|---|---|---|---|---|---|
| 1 | 12–18h, tiêu thụ cao → `Maximum_Load` | 0,106 | 0,746 | 3,57 | 0,279 |
| 2 | HSCS trễ cao, tiêu thụ trung bình, ngày thường → `Medium_Load` | 0,082 | 0,860 | 3,09 | 0,658 |
| 3 | 18–24h → `Medium_Load` | 0,161 | 0,646 | 2,32 | 0,344 |
| 4 | 0–6h → `Light_Load` | 0,250 | 1,000 | 1,95 | 1,000 |
| 5 | HSCS trễ thấp → `Light_Load` | 0,313 | 0,937 | 1,83 | 0,907 |
| 6 | Cuối tuần → `Light_Load` | 0,191 | 0,680 | 1,33 | 0,735 |

### 4.3.2 Diễn giải

**Luật 4.** Đúng 100% trên cả hai tập và chiếm một phần tư số mốc: cả 8.760 mốc từ 0h đến 6h trong năm đều là phụ tải nhẹ [b_06]. Ban đêm là nền phụ tải nhẹ ổn định của nhà máy.

**Luật 1.** Có lift cao nhất trong Bảng 4.3 nhưng confidence giảm từ 0,746 xuống 0,279 ở tập kiểm tra, và không luật nào trong 6 luật dẫn tới cực đại còn đạt 0,6 [d_03]. Ở tháng 3 và tháng 10, cực đại chiếm 64,0% và 61,7% khung 12–18h; ở tháng 11 và 12 chỉ còn 15,0% và 11,8% [b_08]. Luật đúng với lịch của phần lớn năm, không đúng với lịch cuối năm.

**Luật 3.** Là mặt còn lại của cùng hiện tượng: confidence giảm từ 0,646 xuống 0,344. Từ tháng 3 đến tháng 10, khung 18–24h không có mốc cực đại nào, còn ở tháng 11 và 12 cực đại chiếm 48,8% và 38,4% khung này [b_08]. Vì sao giờ cực đại dời sang tối thì chưa rõ (**UNKNOWN**, nguồn dữ liệu không mô tả cách gán nhãn); đây cũng là nguồn lỗi chính của mô hình phân lớp ở mục 4.4 [g_10, g_11].

**Luật 2.** Có confidence cao nhất trong các luật dẫn tới `Medium_Load` (0,860) và còn 0,658 ở tập kiểm tra. Chỉ 2 trong 12 luật dẫn tới `Medium_Load` còn đạt 0,6 ở tập kiểm tra, và cả hai đều không chứa khung giờ; các luật có khung 18–24h chỉ còn 0,344 đến 0,590 [d_03]. Như vậy mức HSCS trễ gắn với phụ tải trung bình ổn định hơn giờ trong ngày; nhóm chưa kiểm vì sao.

**Luật 5.** Có support cao nhất (0,313) và còn 0,907 ở tập kiểm tra. Cả 34 luật dẫn tới `Light_Load` vẫn đạt confidence ≥ 0,6 ở tập kiểm tra [d_03], nên phụ tải nhẹ là chế độ ổn định nhất trong năm.

**Luật 6.** Confidence 0,680 ở tập huấn luyện và 0,735 ở tập kiểm tra, khớp với tỉ lệ theo thứ: chủ nhật 80,9% là phụ tải nhẹ, thứ bảy 57,4%, ngày thường 43,9% đến 45,0% [b_07].

### 4.3.3 Tương quan giữa các thuộc tính số

Nhóm tính hệ số Pearson và Spearman cho 28 cặp trong 8 thuộc tính số trên tập huấn luyện [d_02]; ma trận tương quan ở Hình 4.7 (`c_06_ma_tran_tuong_quan.png`). `NSM` và `hour` gần như trùng nhau (0,999), nên mô hình chỉ dùng `NSM`. `Usage_kWh` và `CO2(tCO2)` tương quan 0,987, nên CO2 bị loại khỏi mô hình (mục 4.1). Công suất phản kháng sớm và HSCS sớm tương quan −0,939; bỏ một trong hai cột không cải thiện F1 macro của cây quyết định trên tập kiểm tra (0,657 khi giữ cả hai, 0,656 và 0,653 khi bỏ từng cột [g_14]), nên nhóm giữ cả hai. Với công suất phản kháng trễ và HSCS trễ, Pearson là 0,157 nhưng Spearman là −0,339, khác cả dấu, nên nhóm báo cả hai hệ số thay vì chỉ Pearson.

## 4.4.3 So sánh có và không giảm chiều (thuộc mục 4.4)

Nhóm huấn luyện lại đúng các mô hình của mục 4.4.2 trên 9 thành phần chính, với cùng tập chia, cùng lưới tham số và cùng độ đo, rồi so với bản 14 cột (Bảng 4.5) [e_04].

**Bảng 4.5.** Kết quả trên tập kiểm tra khi có và không giảm chiều bằng PCA [e_04]

| Bài toán (độ đo) | Mô hình | 14 cột gốc | 9 thành phần chính |
|---|---|---|---|
| Phân lớp (F1 macro) | Cây quyết định | 0,657 | 0,618 |
| Phân lớp (F1 macro) | k láng giềng | 0,647 | 0,647 |
| Phân lớp (F1 macro) | Hồi quy logistic | 0,602 | 0,586 |
| Hồi quy (RMSE, kWh) | Cây hồi quy | 1,04 | 4,92 |
| Hồi quy (RMSE, kWh) | Tuyến tính | 9,33 | 8,96 |

PCA không cải thiện mô hình phân lớp nào. Cây quyết định giảm rõ nhất (F1 macro từ 0,657 xuống 0,618, accuracy từ 0,746 xuống 0,699), k láng giềng gần như không đổi, hồi quy logistic giảm nhẹ. Với hồi quy, cây hồi quy kém đi rõ (RMSE từ 1,04 lên 4,92 kWh); chỉ hồi quy tuyến tính tốt lên một chút (từ 9,33 xuống 8,96 kWh). Vì sao cây kém đi thì nhóm chưa kiểm. Một khả năng là cây chia theo từng cột, còn mỗi thành phần chính trộn nhiều cột (trong đó có `NSM`), nên các ngưỡng rõ theo giờ trong ngày bị mờ đi.

Một giới hạn của phép so sánh: PCA được khớp một lần trên toàn bộ tập huấn luyện trước khi chia fold, nên điểm kiểm định chéo của bản PCA đã nhìn thấy phân phối (không có nhãn) của fold đánh giá. Điểm trên tập kiểm tra ở Bảng 4.5 không bị ảnh hưởng.

Vì vậy nhóm dùng 14 đặc trưng gốc cho mọi mô hình cuối: PCA không cho kết quả tốt hơn, và giữ cột gốc thì mới đọc được độ quan trọng theo từng thuộc tính ở mục 4.4.4.

## 4.5 Phân cụm

Nhóm chạy k-means theo hai cách, đều chỉ trên tập huấn luyện: theo từng mốc 15 phút, để xem cụm có trùng với `Load_Type` không; và theo ngày, để xem có tách được hai kiểu lịch phụ tải trong năm (mục 4.3, [b_08]) không.

### 4.5.1 Cách chọn tham số

Nội dung phân cụm của học phần nhóm chưa có tài liệu (**UNKNOWN**), nên cách chọn tham số được ghi rõ ở đây. Nhóm dùng k-means của scikit-learn với 10 lần khởi tạo (`N_KMEANS_INIT`) và hạt giống chung `SEED`, thử k từ 2 đến 10 (`KMEANS_K_MIN`, `KMEANS_K_MAX`) và lấy k có hệ số silhouette lớn nhất. Đường quán tính (khuỷu tay) chỉ dùng để đối chiếu, vì điểm gãy phải nhìn bằng mắt.

Phân cụm theo mốc dùng 5 đặc trưng số của mô hình (hai công suất phản kháng, hai HSCS, `NSM`), chuẩn hóa về trung bình 0 và độ lệch chuẩn 1. Nếu không chuẩn hóa, khoảng cách gần như chỉ đo `NSM` (tới 85.500) vì HSCS chỉ từ 0 đến 100 [b_09].

Hình 4.11 (`c_12_chon_k_phan_cum.png`) cho thấy silhouette lớn nhất ở k = 5 (0,544), nên nhóm chọn k = 5 [f_01]. Khuỷu tay rõ nhất ở k = 3: quán tính giảm từ 74.116 (k = 2) xuống 39.458 (k = 3), sau đó giảm chậm dần (27.295 ở k = 4, 21.299 ở k = 5). Silhouette của k = 3 là 0,533, chỉ kém k = 5 là 0,011; nhóm giữ k = 5 theo luật chọn và chưa so kết quả với k = 3.

### 4.5.2 Mô tả cụm và đối chiếu với `Load_Type`

**Bảng 4.6.** Năm cụm k-means trên 28.032 mốc của tập huấn luyện: trung bình đặc trưng và số mốc theo `Load_Type` [f_02, f_03]

| Cụm | Số mốc | Giờ trung bình (từ `NSM`) | CS phản kháng trễ (kVarh) | CS phản kháng sớm (kVarh) | HSCS trễ | Nhẹ / Trung bình / Cực đại | Lớp nhiều nhất |
|---|---|---|---|---|---|---|---|
| 1 | 9.352 | 4,1h | 5,07 | 0,00 | 57,9 | 9.352 / 0 / 0 | Nhẹ, 100% |
| 4 | 1.570 | 23,1h | 4,93 | 0,00 | 58,6 | 913 / 602 / 55 | Nhẹ, 58,2% |
| 3 | 6.331 | 13,1h | 40,23 | 0,02 | 87,2 | 1.205 / 1.856 / 3.270 | Cực đại, 51,7% |
| 0 | 5.400 | 15,6h | 11,32 | 1,96 | 96,2 | 466 / 2.604 / 2.330 | Trung bình, 48,2% |
| 2 | 5.379 | 16,9h | 0,12 | 18,12 | 99,7 | 2.432 / 2.746 / 201 | Trung bình, 51,1% |

CS: công suất. Số thứ tự cụm do k-means đặt, không mang ý nghĩa.

Cụm 1 là cụm "ban đêm": 9.352 mốc, toàn bộ là phụ tải nhẹ, giờ trung bình khoảng 4h và HSCS trễ thấp; cụm này khớp với luật 0–6h → `Light_Load` ở mục 4.3. Cụm 4 có đặc trưng điện gần giống cụm 1 nhưng rơi vào khoảng 23h, và chỉ 58,2% là phụ tải nhẹ.

Ba cụm ban ngày (0, 2, 3) đều không thuần; lớp nhiều nhất chỉ chiếm 48,2% đến 51,7%. Cụm 3 có công suất phản kháng trễ cao nhất (40,2 kVarh) và nghiêng về cực đại. Cụm 0 chia gần đều giữa trung bình và cực đại. Cụm 2 khác hẳn ở phía sớm (công suất phản kháng sớm 18,1 kVarh, HSCS sớm trung bình 24,0 so với trên 95 ở các cụm khác) và lẫn phụ tải nhẹ với trung bình (2.432 và 2.746 mốc), cực đại chỉ 201 mốc.

Nếu gán cho mỗi cụm lớp chiếm nhiều nhất thì đúng 67,4% số mốc (tính từ f_02). Như vậy k-means tách được phụ tải nhẹ ban đêm nhưng không tách được trung bình và cực đại, giống chỗ mô hình phân lớp hay nhầm (mục 4.4, [g_02]). Luật kết hợp thì khác: trên tập huấn luyện vẫn có luật dẫn tới phụ tải trung bình với confidence tới 0,860, chỉ ở tập kiểm tra mới còn 2 trong 12 luật đạt 0,6 (mục 4.3, [d_01, d_03]).

### 4.5.3 Phân cụm theo ngày

Mỗi ngày thường đủ mốc của tập huấn luyện là một vectơ 96 giá trị `Usage_kWh`, tổng cộng 210 ngày [f_05]. Nhóm bỏ cuối tuần vì khác biệt giữa ngày thường và cuối tuần đã rõ [b_07] và sẽ lấn át khác biệt theo giai đoạn. Nhóm không chuẩn hóa từng mốc vì mọi cột cùng đơn vị kWh. Silhouette lớn nhất ở k = 3 nhưng chỉ đạt 0,287 [f_04], tức các cụm ngày tách nhau kém. Theo f_05 và f_06:

- **Cụm 0** (127 ngày): 120 ngày thuộc tháng 3 đến 10.
- **Cụm 1** (69 ngày): tiêu thụ cao hơn cụm 0 ở mọi giờ, kể cả ban đêm (18,3 so với 4,5 kWh mỗi mốc lúc 0h). Cụm này chứa 32 trong 43 ngày thường của tháng 1 và 2, cùng 37 ngày rải từ tháng 3 đến 10.
- **Cụm 2** (14 ngày): ngày thường nhưng tiêu thụ rất thấp cả ngày (cao nhất 15,6 kWh mỗi mốc, lúc 10h); vì sao các ngày này thấp thì nhóm không biết (**UNKNOWN**).

Hai cụm chính khác nhau ở mức tiêu thụ hơn là ở hình dạng. Đường trung bình theo giờ của cả hai cụm đều giảm lúc 12h và có buổi tối thấp hơn buổi chiều: cụm 1 là 79,5 kWh mỗi mốc lúc 19h so với 93,3 lúc 14h, cụm 0 là 43,6 so với 61,2 [f_06]. Trong khi đó, nhãn cực đại ở tháng 1 và 2 lại dời sang 18–24h [b_08]. Vậy sự dời giờ cực đại thấy ở nhãn không hiện ra trong đường điện năng trung bình của các cụm ngày. Nhóm chưa xét riêng đường điện năng của tháng 1 và 2; cách nguồn gán nhãn cũng chưa rõ (**UNKNOWN**, mục 6.3).

---

# CHƯƠNG 6. KẾT LUẬN

## 6.1 Trả lời các câu hỏi phân tích

**Câu hỏi 1: chế độ phụ tải phụ thuộc thế nào vào khung giờ và ngày trong tuần?** Phụ thuộc mạnh vào cả hai. Từ 0h đến 6h, toàn bộ 8.760 mốc là `Light_Load`; khung 12–18h có tỉ lệ `Maximum_Load` cao nhất (44,7%) [b_06]. Chủ nhật 80,9% là phụ tải nhẹ, thứ bảy 57,4%, còn thứ hai đến thứ sáu chỉ 43,9% đến 45,0% [b_07]. Giờ cực đại không cố định trong năm: từ tháng 3 đến tháng 10, `Maximum_Load` rơi vào 12–18h (52,6% đến 66,3%) và 18–24h không có mốc cực đại nào; từ tháng 11 đến tháng 2, nó chuyển sang 18–24h (36,8% đến 48,8%) [b_08].

**Câu hỏi 2: mô hình nhận biết chế độ phụ tải chính xác đến mức nào?** Cây quyết định tốt nhất trong ba mô hình: accuracy 0,746 và F1 macro 0,657 trên tập kiểm tra (20/10 đến 31/12) [g_01], so với 0,529 nếu luôn đoán lớp nhiều nhất (tính từ số mẫu ở g_01: 3.704 trên 7.008 mốc là `Light_Load`). Mô hình nhận biết tốt phụ tải nhẹ (F1 0,963) nhưng kém ở trung bình (0,559) và cực đại (0,450); hai lớp này nhầm lẫn nhau: 775 mốc trung bình bị đoán là cực đại và 733 mốc cực đại bị đoán là trung bình [g_02]. Lỗi gắn với giai đoạn trong năm: 12 ngày cuối tháng 10 đúng 98,7%, tháng 11 và 12 chỉ 69,0% và 70,8% [g_10]; trong kiểm định chéo, phần đánh giá chứa tháng 1 và 2 chỉ đạt F1 macro 0,593 so với 0,914 đến 0,950 ở bốn phần còn lại [g_13]. Điểm kiểm định chéo (0,867) vì vậy cao hơn nhiều so với điểm trên tập kiểm tra.

**Câu hỏi 3: thuộc tính nào ảnh hưởng nhiều nhất đến điện năng mỗi 15 phút?** Khi có công suất phản kháng và hệ số công suất, cây hồi quy đạt R² 0,999 (RMSE 1,04 kWh) [g_03], vì `Usage_kWh` gần như tính được từ các đại lượng này; đó là quan hệ kỹ thuật điện, không phải phát hiện mới. Khi bỏ chúng, RMSE tăng lên 18,17 kWh và R² còn 0,665 [g_04]; khi đó thời điểm trong ngày `NSM` (độ quan trọng 0,77) và ngày thường hay cuối tuần (0,21) là hai thuộc tính chính [g_08].

## 6.2 Các kết quả khác

Luật "0h–6h → `Light_Load`" đúng 100% trên cả tập huấn luyện và tập kiểm tra, còn các luật dẫn tới `Maximum_Load` yếu đi rõ ở tập kiểm tra [d_03]. Phân cụm k-means tách được phụ tải nhẹ nhưng không tách được trung bình và cực đại [f_02]; phân cụm điện năng theo ngày cũng không tách được hai kiểu lịch [f_06]. Giảm chiều bằng PCA (14 cột còn 9 thành phần) không cải thiện mô hình phân lớp nào, nên nhóm giữ bản không giảm chiều [e_04]. Trọng số lớp cân bằng và đặc trưng trễ cũng không cải thiện kết quả trên tập kiểm tra [g_09].

## 6.3 Hạn chế

1. Dữ liệu của **một nhà máy trong một năm** (2018), với **tập kiểm tra là cuối năm**, chủ yếu thuộc kiểu lịch chỉ chiếm khoảng hai tháng của tập huấn luyện. Kết luận chưa kiểm được với nhà máy khác, năm khác hay giai đoạn khác.
2. **Nhãn `Load_Type` do nguồn dữ liệu gán** và cách gán không được mô tả, nên chưa giải thích được vì sao giờ cực đại đổi giữa hai giai đoạn (**UNKNOWN**).
3. **Hồi quy có quan hệ vật lý**: bản đủ cột gần như tính lại công thức, nên năng lực dự báo thật là bản bỏ cột vật lý (R² 0,665 [g_04]).

## 6.4 Hướng phát triển

Đề xuất, nhóm chưa thử: thêm đặc trưng cho biết giai đoạn trong năm và đánh giá trên nhiều đoạn thời gian thay vì một tập kiểm tra cuối năm (nhóm đã thấy lịch của tháng 11, 12 nên nếu thêm đặc trưng giai đoạn thì kết quả trên tập kiểm tra hiện tại sẽ lạc quan); thử Random Forest; dự báo chế độ phụ tải của giờ kế tiếp.
