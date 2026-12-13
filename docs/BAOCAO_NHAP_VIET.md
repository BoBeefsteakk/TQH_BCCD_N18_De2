# Báo cáo — phần của Việt (bản viết để chép sang Google Docs)

Gồm: Chương 3 (T011), mục 4.3 (T016), Chương 6 (T012). Sau này thêm phần giảm chiều của 4.1, 4.5. Số liệu lấy từ `results/tables/` (tên bảng trong ngoặc vuông); số về chia tập lấy từ `src/config.py` và `data_prep.time_split`, khớp mục 4.4.1 của Phi. Nhãn **UNKNOWN** giữ nguyên đến khi có bằng chứng. Dấu phẩy thập phân trong văn bản.

Trạng thái (07/12/2026): bản nháp đầy đủ của Chương 3 (Bảng 3.1 chờ Huấn xác nhận; Hình 3.1 chưa vẽ) và bản nháp đầu của Chương 6.

Cập nhật 13/12/2026: bản nháp đầu của mục 4.3 (T016). Chưa có hình trực quan luật kết hợp (Hình 4.8 trong dàn ý); xem task T016.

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

## 4.3 Mẫu thường xuyên, luật kết hợp và tương quan

Mục này tìm các tổ hợp điều kiện (khung giờ, mức tiêu thụ, mức hệ số công suất, loại ngày) hay đi cùng một chế độ phụ tải, rồi kiểm xem các luật học từ tập huấn luyện có còn đúng ở tập kiểm tra cuối năm hay không. Phần cuối mục xét tương quan giữa các thuộc tính số để biết cặp nào trùng thông tin.

### 4.3.1 Rời rạc hóa và cách khai phá

Luật kết hợp làm việc trên các mục rời rạc, nên mỗi mốc 15 phút được coi là một giao dịch gồm năm mục:

- **Khung giờ**: bốn khung 0–6h, 6–12h, 12–18h, 18–24h (`HOUR_BIN_EDGES` trong `src/config.py`).
- **Mức tiêu thụ** (`Usage_kWh`) và **mức hệ số công suất trễ** (`Lagging_Current_Power_Factor`): mỗi thuộc tính chia ba mức thấp, trung bình, cao theo tam phân vị. Ngưỡng tam phân vị chỉ tính trên tập huấn luyện rồi áp nguyên cho tập kiểm tra, để bước rời rạc hóa không nhìn thấy dữ liệu kiểm tra. Nhóm không dùng hệ số công suất sớm vì giá trị của nó dồn ở 100: trung vị và tứ phân vị trên đều bằng 100 [b_09], nên các ngưỡng tam phân vị trùng nhau và không chia được ba mức.
- **Loại ngày** (`WeekStatus`: ngày thường hay cuối tuần).
- **Chế độ phụ tải** (`Load_Type`).

Nhóm dùng thuật toán Apriori của thư viện mlxtend với ngưỡng support ≥ 0,05, confidence ≥ 0,6 và lift ≥ 1,0 (`MIN_SUPPORT`, `MIN_CONFIDENCE`, `MIN_LIFT` trong `src/config.py`), và chỉ giữ luật có vế phải là đúng một mục `Load_Type`. Với luật X → Y: support là tỉ lệ mốc có cả X và Y; confidence là tỉ lệ mốc có Y trong số các mốc có X; lift là confidence chia cho tỉ lệ của Y trong toàn tập, lift lớn hơn 1 nghĩa là X làm Y hay gặp hơn mức bình thường.

Trên tập huấn luyện thu được **52 luật**: 34 luật dẫn tới `Light_Load`, 12 luật dẫn tới `Medium_Load` và 6 luật dẫn tới `Maximum_Load` [d_01]. Để kiểm độ bền, nhóm tính lại support, confidence và lift của đúng 52 luật này trên tập kiểm tra (20/10 đến 31/12), với ngưỡng mức cắt từ tập huấn luyện [d_03].

Cần lưu ý khi đọc lift: lift bị chặn trên bởi 1 chia tỉ lệ lớp. `Light_Load` chiếm khoảng một nửa số mốc, nên một luật dẫn tới `Light_Load` dù đúng 100% cũng chỉ có lift 1,95 [d_01], trong khi luật dẫn tới hai lớp ít hơn có thể đạt lift trên 3. Vì vậy sắp theo lift đưa các luật của `Maximum_Load` và `Medium_Load` lên đầu, chưa chắc vì chúng đáng tin hơn.

**Bảng 4.3.** Một số luật tiêu biểu trong 52 luật, kèm kết quả trên tập kiểm tra [d_01, d_03]

| # | Luật (vế trái → vế phải) | Support (huấn luyện) | Confidence (huấn luyện) | Lift (huấn luyện) | Confidence (kiểm tra) | Lift (kiểm tra) |
|---|---|---|---|---|---|---|
| 1 | 12–18h, HSCS trễ trung bình, tiêu thụ cao → `Maximum_Load` | 0,082 | 0,785 | 3,76 | 0,285 | 1,41 |
| 2 | 12–18h, tiêu thụ cao → `Maximum_Load` | 0,106 | 0,746 | 3,57 | 0,279 | 1,38 |
| 3 | HSCS trễ cao, tiêu thụ trung bình, ngày thường → `Medium_Load` | 0,082 | 0,860 | 3,09 | 0,658 | 2,44 |
| 4 | 18–24h, HSCS trễ cao, ngày thường → `Medium_Load` | 0,075 | 0,832 | 2,99 | 0,590 | 2,19 |
| 5 | 18–24h → `Medium_Load` | 0,161 | 0,646 | 2,32 | 0,344 | 1,28 |
| 6 | 0–6h → `Light_Load` | 0,250 | 1,000 | 1,95 | 1,000 | 1,89 |
| 7 | HSCS trễ thấp → `Light_Load` | 0,313 | 0,937 | 1,83 | 0,907 | 1,72 |
| 8 | Tiêu thụ thấp → `Light_Load` | 0,310 | 0,922 | 1,80 | 0,978 | 1,85 |
| 9 | Cuối tuần → `Light_Load` | 0,191 | 0,680 | 1,33 | 0,735 | 1,39 |

HSCS: hệ số công suất. Danh sách đủ 52 luật ở tệp `d_01_luat_ket_hop.csv` và `d_03_luat_tren_tap_kiem_tra.csv`.

### 4.3.2 Diễn giải các luật

**Luật 6: 0–6h → `Light_Load`.** Đúng 100% trên cả hai tập, với support 0,25, tức một phần tư số mốc. Điều này khớp với bảng tỉ lệ lớp theo khung giờ: toàn bộ 8.760 mốc từ 0h đến 6h trong năm đều là phụ tải nhẹ [b_06]. Về vận hành, ban đêm là nền phụ tải nhẹ ổn định của nhà máy, không đổi giữa đầu và cuối năm.

**Luật 1 và 2: chiều 12–18h, tiêu thụ cao → `Maximum_Load`.** Đây là các luật có lift cao nhất (3,57 đến 3,76) và confidence 0,75 đến 0,79 trên tập huấn luyện. Trên tập kiểm tra, confidence chỉ còn khoảng 0,28; cả 6 luật dẫn tới `Maximum_Load` đều không còn đạt ngưỡng 0,6 [d_03]. Bảng tỉ lệ lớp theo tháng cho thấy vì sao luật mất hiệu lực: tháng 3 và tháng 10, `Maximum_Load` chiếm 64,0% và 61,7% khung 12–18h, nhưng tháng 11 và 12 chỉ còn 15,0% và 11,8% [b_08]. Luật mô tả đúng lịch của phần lớn tập huấn luyện, không mô tả lịch cuối năm. Lift trên tập kiểm tra vẫn lớn hơn 1 (khoảng 1,4), nên khung chiều với mức tiêu thụ cao vẫn hay là cực đại hơn mức trung bình, chỉ không còn là phần lớn. Cả 6 luật dẫn tới `Maximum_Load` đều có khung 12–18h ở vế trái; không có luật nào dẫn tới cực đại từ khung 18–24h [d_01], phù hợp với việc từ tháng 3 đến tháng 10, khung 18–24h không có mốc cực đại nào [b_08].

**Luật 5: 18–24h → `Medium_Load`.** Đây là mặt còn lại của cùng hiện tượng. Trên tập huấn luyện, buổi tối nghiêng về phụ tải trung bình (confidence 0,646), nhưng trên tập kiểm tra chỉ còn 0,344. Theo b_08, `Medium_Load` chiếm 79,0% và 76,2% khung 18–24h ở tháng 3 và tháng 10, còn ở tháng 11 và 12 chỉ 30,0% và 23,7%, trong khi `Maximum_Load` lên 48,8% và 38,4%. Như vậy ở cuối năm, giờ cực đại dời từ chiều sang tối; nguyên nhân của sự đổi lịch này nhóm không biết (**UNKNOWN**), vì nguồn dữ liệu không mô tả cách gán nhãn. Hiện tượng này cũng là nguồn lỗi chính của mô hình phân lớp ở mục 4.4 [g_10, g_11].

**Luật 3 và 4: hệ số công suất trễ cao → `Medium_Load`.** Luật 3 có confidence cao nhất trong nhóm `Medium_Load` (0,860) và giữ được 0,658 trên tập kiểm tra. Trong 12 luật dẫn tới `Medium_Load`, chỉ hai luật còn đạt ngưỡng 0,6 ở tập kiểm tra, và cả hai đều không chứa khung giờ: luật 3 và luật "HSCS trễ cao, ngày thường" (0,601) [d_03]. Các luật có khung 18–24h, như luật 4, giảm xuống 0,344 đến 0,590. Nói cách khác, mức hệ số công suất giữ quan hệ với phụ tải trung bình tốt hơn so với giờ trong ngày; nhóm chưa kiểm vì sao. Đây là thông tin cho mục 4.4: hệ số công suất trễ là một đặc trưng của mô hình phân lớp, còn khung giờ thì đổi theo giai đoạn.

**Luật 7 và 8: tiêu thụ thấp hoặc hệ số công suất trễ thấp → `Light_Load`.** Hai luật có support cao nhất (khoảng 0,31) và giữ confidence 0,907 đến 0,978 trên tập kiểm tra. Cả 34 luật dẫn tới `Light_Load` đều vẫn đạt confidence ≥ 0,6 ở tập kiểm tra [d_03], nên phụ tải nhẹ là chế độ ổn định nhất trong năm. Lưu ý: `Usage_kWh` không được dùng làm đặc trưng của mô hình phân lớp (`CLS_EXCLUDE_COLS`), nên luật 8 chỉ có giá trị mô tả, còn luật 7 dùng thuộc tính mà mô hình có.

**Luật 9: cuối tuần → `Light_Load`.** Confidence 0,680 ở tập huấn luyện và 0,735 ở tập kiểm tra. Luật này khớp với bảng theo thứ: chủ nhật 80,9% là phụ tải nhẹ, thứ bảy 57,4%, còn ngày thường chỉ 43,9% đến 45,0% [b_07]. Confidence của luật thấp hơn của luật 0–6h vì thứ bảy vẫn có 42,6% số mốc không phải phụ tải nhẹ [b_07].

**Tóm lại**, luật kết hợp cho cùng một bức tranh với phân lớp: phụ tải nhẹ rõ ràng và ổn định (ban đêm, cuối tuần, tiêu thụ thấp); phụ tải trung bình và cực đại phụ thuộc vào khung giờ, mà khung giờ của chúng đổi giữa đầu và cuối năm. Luật có lift cao trên tập huấn luyện không chắc đúng ở giai đoạn sau; vì vậy cần kiểm luật trên một đoạn thời gian khác như nhóm đã làm ở d_03.

### 4.3.3 Tương quan giữa các thuộc tính số

Nhóm tính hệ số Pearson (quan hệ tuyến tính) và Spearman (quan hệ đơn điệu, kể cả phi tuyến) cho mọi cặp trong 8 thuộc tính số trên tập huấn luyện, được 28 cặp [d_02]; ma trận tương quan được vẽ ở Hình 4.7 (`c_06_ma_tran_tuong_quan.png`). Các cặp đáng chú ý:

- **`NSM` và `hour`: 0,999.** Hai cột cùng là thời điểm trong ngày. `hour` chỉ dùng để tạo khung giờ cho luật kết hợp và biểu đồ; mô hình dùng `NSM` (`FEATURE_COLS_NUMERIC`).
- **`Usage_kWh` và `CO2(tCO2)`: 0,987.** CO2 gần như suy ra được từ điện năng, nên nhóm loại cột này khỏi mọi mô hình để tránh rò rỉ thông tin (mục 4.1, [b_03]).
- **`Usage_kWh` và công suất phản kháng trễ: 0,888.** Điện năng có quan hệ kỹ thuật với công suất phản kháng; đây là lý do mô hình hồi quy được báo cáo thêm bản bỏ các cột vật lý (mục 4.4, [g_03, g_04]).
- **Công suất phản kháng sớm và hệ số công suất sớm: −0,939 (Spearman −0,967).** Hai cột gần như trùng thông tin. Nhóm thử bỏ từng cột: F1 macro của cây quyết định trên tập kiểm tra là 0,657 khi giữ cả hai, 0,656 khi bỏ công suất phản kháng sớm và 0,653 khi bỏ hệ số công suất sớm [g_14]. Bỏ cột không cải thiện kết quả, nên nhóm giữ cả hai.
- **Pearson và Spearman có thể khác nhau nhiều.** Với công suất phản kháng trễ và hệ số công suất trễ, Pearson là 0,157 nhưng Spearman là −0,339, khác cả dấu [d_02]. Chỉ nhìn Pearson sẽ kết luận hai cột gần như không liên quan; vì vậy nhóm báo cả hai hệ số.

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
