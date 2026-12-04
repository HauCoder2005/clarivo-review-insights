# <D-06> – <Tải & kiểm tra UIT-ViSFD từ Hugging Face (Dinh)>

| Người thực hiện | Ngày | Jira | Notebook/Code liên quan |
|---|---|---|---|
| Hồ Văn Dinh | 2026-05-12 | D-06 | `01_load_and_inspect.ipynb`, `uit_visfd.md` |

## 1. Mục tiêu

- Chạy notebook `01_load_and_inspect.ipynb`, tải dữ liệu và viết nhận xét
- Viết data card `uit_visfd.md` đảm bảo tôn trọng quy tắc về dữ liệu
- Bước đầu làm quen các thao tác hoàn thành task được giao

## 2. Dữ liệu sử dụng (nguồn, số lượng, phiên bản)

- Dữ liệu sử dụng: `LuongPhan/UIT-ViSFD`
- Các thông tin về bản quyền dữ liệu được cung cấp trong: `uit_visfd.md`

## 3. Phương pháp

- Thao tác với file notebook `01_load_and_inspect.ipynb`
- Tải dữ liệu
- Phân tích dữ liệu ở mức cơ bản, kiểm tra số lượng, kiểm tra giá trị thiếu, so khớp, xem kiểu dữ liệu và đưa ra nhận xét

## 4. Kết quả (bảng, hình, con số)

```
<class 'pandas.DataFrame'>
RangeIndex: 11122 entries, 0 to 11121
Data columns (total 7 columns):
 #   Column      Non-Null Count  Dtype 
---  ------      --------------  ----- 
 0   comment_id  11122 non-null  str   
 1   split       11122 non-null  str   
 2   index       11122 non-null  int64 
 3   comment     11122 non-null  string
 4   n_star      11122 non-null  Int64 
 5   date_time   11122 non-null  string
 6   label       11122 non-null  string
dtypes: Int64(1), int64(1), str(2), string(3)
memory usage: 3.7 MB
```
| thực tế | bài báo | khớp |
| --- | --- | --- |
|train | 7786 | 7786 | True
|dev | 1112 | 1112 | True
|test|2224|2224 |True
|tổng | 11122 | 11122| True

- Giá trị thiếu theo cột:

||số null|
|---|---|
|comment_id|0|
|split|	0|
|index|	0|
|comment|0|
|n_star|0|
|date_time|	0|
|label|	0|

- Bình luận trùng nội dung (tính cả bản gốc): 0

- Số bình luận trùng giữa các split: {'train∩dev': 0, 'train∩test': 0, 'dev∩test': 0}

## 5. Nhận xét / Insight

- Số dòng khớp với báo cáo
- Không có bình luận trùng nội dung
- Không có bình luận trùng giữa các split train và test
- Các cột đều không có giá trị thiếu
- Cột `date_time` chưa có định dạng thống nhất, có 2 dạng VD: `3 tuần trước`, `24/07/2019`

**Nguồn và Trích dẫn:** `Luc Phan, L., Huynh Pham, P., Thi-Thanh Nguyen, K., Khai Huynh, S., Thi Nguyen, T., Thanh Nguyen, L., Van Huynh, T., & Van Nguyen, K. (2021). SA2SL: From Aspect-Based Sentiment Analysis to Social Listening System for Business Intelligence. In Knowledge Science, Engineering and Management (KSEM 2021), LNCS 12816, pp. 647–658. Springer.`

## 6. Vấn đề gặp phải & cách xử lý

- Chưa phát sinh vấn đề nào

## 7. Đề xuất bước tiếp theo

- Xử lý icon trong dữ liệu ở cột `comment`
- Chốt định dạng ở cột `data_time` nếu có sử dụng trong dự án, hoặc loại bỏ nếu không cần
