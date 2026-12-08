# <D-06> – <Tải & kiểm tra UIT-ViSFD từ Hugging Face (Dinh)>

| Người thực hiện | Ngày | Jira | Notebook/Code liên quan |
|---|---|---|---|
| Hồ Văn Dinh | 2026-08-12 | D-07 | `01_intake.ipynb` |

## 1. Mục tiêu

- Chạy notebook `01_intake.ipynb`, tải dữ liệu và viết nhận xét
- Đọc dữ liệu, in shape và dtypes
- Kiểm tra review không nối được sản phẩm
- Đối chiếu số dòng với data card

## 2. Dữ liệu sử dụng (nguồn, số lượng, phiên bản)

- Dữ liệu sử dụng: `LuongPhan/UIT-ViSFD`, `data tiki`

## 3. Phương pháp

- Thao tác với file notebook `01_intake.ipynb`
- Tải dữ liệu
- Đọc và đối chiếu trường giữa 2 bộ dữ liệu UIT và Tiki

## 4. Kết quả (bảng, hình, con số)

```
reviews: (67415, 12) | products: (1145, 13)
platform                       str
review_id                      str
product_id                     str
rating                       int64
title                          str
content                        str
author                         str
created_at     datetime64[us, UTC]
thank_count                  int64
images                      object
attributes                  object
crawled_at     datetime64[us, UTC]
dtype: object
```
```
platform                          str
product_id                        str
name                              str
url                               str
price                           int64
original_price                  int64
rating_average                float64
review_count                    int64
brand                             str
seller                        float64
category_id                     int64
spid                            int64
crawled_at        datetime64[us, UTC]
dtype: object
```
```
product_id trong reviews không có trong products: 0
```

## 5. Nhận xét / Insight

- Đọc 67.415 review với 12 trường dữ liệu
- Đọc 1.145 sản phẩm với 13 trường dữ liệu
- Không phát hiện product_id trong reviews bị thiếu trong products

## 6. Vấn đề gặp phải & cách xử lý

- Chưa phát sinh vấn đề nào

## 7. Đề xuất bước tiếp theo

