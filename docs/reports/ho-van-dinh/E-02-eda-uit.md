# <E-02> – <Phân tích khám phá dữ liệu UIT-ViSFD (Dinh)>

| Người thực hiện | Ngày | Jira | Notebook/Code liên quan |
|---|---|---|---|
| Hồ Văn Dinh | 2026-12-07 | E-02 | `02_eda.ipynb` |

## 1. Mục tiêu

- Hoàn thiện notebook `02_eda.ipynb`
- Khảo sát phân bố số sao đánh giá theo từng split
- Phân tích độ dài bình luận theo số từ và số ký tự
- Thống kê tần suất xuất hiện của các khía cạnh (aspect)
- Phân tích phân bố cảm xúc (polarity) theo từng khía cạnh
- Khảo sát mối liên hệ giữa các khía cạnh thông qua ma trận đồng xuất hiện (co-occurrence matrix)
- Xác định các đặc điểm, vấn đề mất cân bằng dữ liệu

## 2. Dữ liệu sử dụng (nguồn, số lượng, phiên bản)

- Nguồn dữ liệu: `LuongPhan/UIT-ViSFD`
- Tổng số bình luận: 11.122
- Sử dụng dữ liệu đã được tải và kiểm tra tại task D-06

## 3. Phương pháp

- Sử dụng notebook `02_eda.ipynb`.

## 4. Kết quả (bảng, hình, con số)

### 4.1. Phân bố số sao theo từng split

![Phân bố số sao theo split](./figures/uit_stars.png)

*Hình 1. Phân bố số sao đánh giá theo train, dev và test.*

**Nhận xét:**

- Bình luận 5 sao chiếm số lượng cao nhất ở cả ba tập train, dev và test
- Bình luận 2 sao có số lượng thấp nhất
- Ba tập dữ liệu có xu hướng phân bố số sao tương tự nhau
- Số lượng bình luận giữa các mức đánh giá không phân bố đồng đều
- Dữ liệu có xu hướng tập trung vào mức đánh giá 5 sao

### 4.2. Phân bố độ dài bình luận

![Phân bố độ dài bình luận](./figures/uit_length.png)

*Hình 2. Phân bố số từ và số ký tự của bình luận theo train, dev và test.*

**Nhận xét:**

- Bình luận tập trung nhiều ở khoảng 15–50 từ
- Mật độ cao nhất nằm gần khoảng 20 từ
- Bình luận có số ký tự tập trung nhiều trong khoảng 80–200 ký tự
- Phân bố độ dài có dạng lệch phải (right-skewed)
- Một số bình luận có độ dài trên 100 từ hoặc trên 400 ký tự
- Xuất hiện bình luận dài hơn 200 từ và hơn 800 ký tự

### 4.3. Tần suất xuất hiện các khía cạnh

![Tần suất xuất hiện khía cạnh](./figures/uit_aspect_freq.png)

*Hình 3. Số lần mỗi khía cạnh được nhắc đến
trong dữ liệu UIT-ViSFD.*

Bộ dữ liệu gồm 10 nhóm khía cạnh.

| STT | Aspect | Ý nghĩa | Số lượng |
|---:|---|---|---:|
| 1 | GENERAL | Đánh giá tổng thể | 6.936 |
| 2 | PERFORMANCE | Hiệu năng | 5.894 |
| 3 | BATTERY | Pin và thời lượng sử dụng | 5.122 |
| 4 | FEATURES | Tính năng | 3.734 |
| 5 | CAMERA | Camera | 3.030 |
| 6 | PRICE | Giá cả | 2.882 |
| 7 | SER&ACC | Dịch vụ và phụ kiện | 2.878 |
| 8 | DESIGN | Thiết kế | 1.963 |
| 9 | SCREEN | Màn hình | 1.339 |
| 10 | STORAGE | Bộ nhớ | 132 |

**Nhận xét:**

- GENERAL là khía cạnh được nhắc đến nhiều nhất với 6.936 lượt
- PERFORMANCE và BATTERY là hai khía cạnh có tần suất xuất hiện cao tiếp theo
- Người dùng tập trung đánh giá tổng thể, hiệu năng và thời lượng pin của sản phẩm
- STORAGE là khía cạnh ít xuất hiện nhất, chỉ có 132 lượt
- Phân bố giữa các khía cạnh không đồng đều

### 4.4. Phân bố cảm xúc theo từng khía cạnh

![Phân bố cảm xúc theo khía cạnh](./figures/uit_polarity_by_aspect.png)

*Hình 4. Tỷ lệ positive, neutral và negative theo từng khía cạnh.*

Các nhãn cảm xúc bao gồm:

| Polarity | Ý nghĩa |
|---|---|
| Positive | Cảm xúc tích cực |
| Neutral | Cảm xúc trung tính |
| Negative | Cảm xúc tiêu cực |

Tỷ lệ cảm xúc được ước lượng từ biểu đồ:

| Aspect | Positive (%) | Neutral (%) | Negative (%) |
|---|---:|---:|---:|
| SCREEN | ~53 | ~6 | ~41 |
| CAMERA | ~58 | ~13 | ~29 |
| FEATURES | ~29 | ~8 | ~63 |
| BATTERY | ~56 | ~10 | ~34 |
| PERFORMANCE | ~54 | ~9 | ~37 |
| STORAGE | ~66 | ~12 | ~22 |
| DESIGN | ~72 | ~6 | ~22 |
| PRICE | ~29 | ~56 | ~15 |
| GENERAL | ~74 | ~6 | ~20 |
| SER&ACC | ~69 | ~5 | ~26 |

**Nhận xét:**

- Phần lớn các khía cạnh có tỷ lệ positive cao hơn neutral và negative
- GENERAL và DESIGN có tỷ lệ positive cao
- FEATURES có tỷ lệ negative cao nhất, chiếm khoảng 63%
- PRICE có tỷ lệ neutral cao nhất, chiếm khoảng 56%
- SCREEN, BATTERY và PERFORMANCE có tỷ lệ negative đáng kể

### 4.5. Ma trận đồng xuất hiện giữa các khía cạnh

![Ma trận đồng xuất hiện khía cạnh](./figures/uit_cooccurrence.png)

*Hình 5. Ma trận đồng xuất hiện giữa các khía cạnh trong dữ liệu UIT-ViSFD.*

Quy ước viết tắt:

| Ký hiệu | Aspect |
|---|---|
| SCR | SCREEN |
| CAM | CAMERA |
| FEA | FEATURES |
| BAT | BATTERY |
| PER | PERFORMANCE |
| STO | STORAGE |
| DES | DESIGN |
| PRI | PRICE |
| GEN | GENERAL |
| SER | SER&ACC |

#### Ma trận đồng xuất hiện

| Aspect | SCR | CAM | FEA | BAT | PER | STO | DES | PRI | GEN | SER |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SCR | 1339 | 548 | 506 | 774 | 736 | 23 | 344 | 401 | 826 | 309 |
| CAM | 548 | 3030 | 1077 | 1823 | 1926 | 59 | 731 | 930 | 1965 | 723 |
| FEA | 506 | 1077 | 3734 | 1633 | 1823 | 34 | 562 | 862 | 2183 | 770 |
| BAT | 774 | 1823 | 1633 | 5122 | 2972 | 66 | 982 | 1385 | 3296 | 1200 |
| PER | 736 | 1926 | 1823 | 2972 | 5894 | 91 | 1094 | 1629 | 3648 | 1350 |
| STO | 23 | 59 | 34 | 66 | 91 | 132 | 42 | 46 | 86 | 33 |
| DES | 344 | 731 | 562 | 982 | 1094 | 42 | 1963 | 575 | 1110 | 569 |
| PRI | 401 | 930 | 862 | 1385 | 1629 | 46 | 575 | 2882 | 2289 | 769 |
| GEN | 826 | 1965 | 2183 | 3296 | 3648 | 86 | 1110 | 2289 | 6936 | 1864 |
| SER | 309 | 723 | 770 | 1200 | 1350 | 33 | 569 | 769 | 1864 | 2878 |

#### Các cặp khía cạnh đồng xuất hiện nhiều nhất

| STT | Khía cạnh 1 | Khía cạnh 2 | Số lần đồng xuất hiện |
|---:|---|---|---:|
| 1 | GENERAL | PERFORMANCE | 3.648 |
| 2 | GENERAL | BATTERY | 3.296 |
| 3 | BATTERY | PERFORMANCE | 2.972 |
| 4 | GENERAL | PRICE | 2.289 |
| 5 | GENERAL | FEATURES | 2.183 |
| 6 | GENERAL | CAMERA | 1.965 |
| 7 | CAMERA | PERFORMANCE | 1.926 |
| 8 | GENERAL | SER&ACC | 1.864 |
| 9 | CAMERA | BATTERY | 1.823 |
| 10 | FEATURES | PERFORMANCE | 1.823 |

**Nhận xét:**

- GENERAL thường xuyên xuất hiện cùng các khía cạnh khác
- GENERAL và PERFORMANCE có số lần đồng xuất hiện cao nhất, đạt 3.648
- GENERAL và BATTERY đồng xuất hiện 3.296 lần
- BATTERY và PERFORMANCE đồng xuất hiện 2.972 lần
- STORAGE có số lần đồng xuất hiện thấp do tần suất của khía cạnh này trong dữ liệu thấp
- Một bình luận có thể đề cập đồng thời nhiều đặc điểm của sản phẩm


## 5. Nhận xét / Insight

- Khía cạnh STORAGE hiếm nhất, điều này sẽ làm cho mô hình học lệch về phần nhiều hơn phần hiếm
- PRICE giá cả có tỉ lệ trung lập Neutral cao bất thường vì có nhiều tệp khách hàng có khả năng chi trả cho món đồ mình mua, có người muốn mua đồ rẻ nhưng ngon, người muốn mua đồ rẻ nhưng hài lòng với chất lượng nó mang lại vừa tầm giá, có người bỏ ra số tiền lớn để mua sản phẩm chất lượng nhưng có thể trúng sản phẩm tốt và không may mua phải sản phầm mang lại giá trị không xưng với số tiền bỏ ra... chịu ảnh hưởng bới nhiều yếu tố ngoại cảnh khác
- Số sao và cảm xúc có sự tương quan, có khách chỉ muốn góp ý chê nhưng cho đánh giá cao, có khách đánh giá 1 sao nhưng khen vì bấm nhầm hoặc muốn người khác đọc đánh giá của mình ở mục 1 sao... chịu ảnh hưởng mạnh từ người dùng ngoại cảnh
- Độ dài câu UIT không giống review Tiki

## 6. Vấn đề gặp phải & cách xử lý

| Vấn đề | Ảnh hưởng tiềm năng | Đề xuất xử lý |
|---|---|---|
| Mất cân bằng số sao | Dữ liệu tập trung vào một số mức đánh giá | Theo dõi phân bố khi lấy mẫu |
| Mất cân bằng aspect | Mô hình có thể nhận diện kém các khía cạnh hiếm | Đánh giá theo từng aspect |
| Mất cân bằng polarity | Mô hình có thể thiên về nhãn phổ biến | Sử dụng Macro-F1 và F1 từng lớp |
| Bình luận có độ dài lớn | Có nguy cơ bị cắt mất thông tin khi tokenization | Khảo sát token length trước khi chọn max_length |
| Nhiều aspect trong một bình luận | Tăng độ phức tạp của bài toán phân loại | Bảo toàn cấu trúc nhãn đa khía cạnh |
| Nhiễu văn bản | Có thể ảnh hưởng đến biểu diễn ngữ nghĩa | Tham chiếu quy tắc làm sạch từ D-08 |


## 7. Đề xuất bước tiếp theo

- Tiến hành task tiếp theo sau khi báo cáo được review và thống nhất.