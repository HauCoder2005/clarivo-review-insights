# <E-03> – <EDA Tiki 50k+ review (Dinh)>

| Người thực hiện | Ngày | Jira | Notebook/Code liên quan |
|---|---|---|---|
| Hồ Văn Dinh | 2026-08-12 | E-03 | tiki `02_eda_ipynb` |

## 1. Mục tiêu

- Hiểu 50k+ review Tiki: phân bố theo danh mục, thương hiệu, thời gian; chất lượng dữ liệu (null, trùng, rỗng)

## 2. Dữ liệu sử dụng (nguồn, số lượng, phiên bản)

- Dữ liệu sử dụng: tiki

## 3. Phương pháp

- Kiểm tra số dòng gốc và sau khi bỏ trùng
- Xem danh mục và thương hiệu, theo thời gian và số sao
- Kiểm tra độ dài, review rỗng / quá ngắn / trùng

## 4. Kết quả (bảng, hình, con số)

![Số từ mỗi review có nội dung](./figures/tiki_length.png)

**Nhận xét:** 
- X: số từ trong review - Y: Số lượng review
- Số review rỗng cao: 20690
- Số từ trung bình là: 15

||số lượng|
|---|---|
|review rỗng (chỉ chấm sao)|	20690|
|có nội dung	|17584|
|< 3 từ	|3106|
|> 250 từ	|14|
|trùng nội dung	|3212|

||số từ|
|---|---|
|count	|17584.000000|
|mean	|15.747896|
|std	|22.235829|
|min	|1.000000|
|50%	|10.000000|
|90%	|35.000000|
|99%	|101.000000|
|max	|663.000000|

![Số review theo năm và theo sao](./figures/tiki_year_rating.png)

**Nhận xét:**
- X1: Năm - Y1: số lượng review // X2: Số sao - Y2: Số lượng review
- Review xuất hiện tập trung ở năm 2021
- Review xuất hiện nhiều ở mức đánh giá 5 sao

| Đối tượng | Dòng trong file | Sau bỏ trùng |
|---|---:|---:|
| Review | 67.415 | 38.274 |
| Sản phẩm (có review) | 1.145 | 372 |

| category_id | category_name | Review | Có nội dung | Sản phẩm |
|---:|---|---:|---:|---:|
| 1789 | Điện Thoại - Máy Tính Bảng | 531 | 204 | 25 |
| 1846 | Laptop - Máy Vi Tính - Linh kiện | 37.743 | 17.380 | 347 |
| **Tổng cộng** | | **38.274** | **17.584** | **372** |

| STT | Brand | Review | Có nội dung |
|---:|---|---:|---:|
| 1 | TP-Link | 17.642 | 8.486 |
| 2 | Kaspersky | 2.353 | 961 |
| 3 | Microsoft | 2.152 | 742 |
| 4 | Brother | 2.066 | 1.060 |
| 5 | Bkav | 2.042 | 838 |
| 6 | Orico | 1.901 | 1.055 |
| 7 | Canon | 1.762 | 984 |
| 8 | OEM | 1.665 | 714 |
| 9 | Mercusys | 1.114 | 568 |
| 10 | Xiaomi | 1.060 | 430 |
| 11 | UGREEN | 947 | 287 |
| 12 | TOTOLINK | 941 | 432 |
| 13 | Panasonic | 196 | 73 |
| 14 | Kingston | 191 | 73 |
| 15 | HA | 172 | 55 |

| Rating | Số review | Tỷ lệ (%) |
|---:|---:|---:|
| 1 | 1.053 | 2,75 |
| 2 | 442 | 1,15 |
| 3 | 1.022 | 2,67 |
| 4 | 4.809 | 12,56 |
| 5 | 30.948 | 80,86 |
| **Tổng cộng** | **38.274** | **100** |

## 5. Nhận xét / Insight

- Danh mục điện thoại không đủ để gẵn nhãn 1500 câu, bộ data theo số liệu được thấy là 531, thu thập thêm
- Review Tiki lệch 5 sao mạnh, mô hình sẽ học thiên về 5 sao nhiều hơn so với các trường hợp còn lại
- Các review trùng nội dung là câu mẫu, spam hoặc câu ngắn đơn giản, hoặc 1 từ mô tả đơn giãn

## 6. Vấn đề gặp phải & cách xử lý

- Chưa phát sinh vấn đề nào

## 7. Đề xuất bước tiếp theo
