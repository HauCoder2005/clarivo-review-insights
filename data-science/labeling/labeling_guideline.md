# Hướng dẫn gắn nhãn theo khía cạnh (khung)

> Bản khung. Các mục **[THẢO LUẬN]** cần cả hai thống nhất trong task J-01 trước vòng luyện J-03.
> Bộ nhãn theo UIT-ViSFD để kết quả so sánh được với tập huấn luyện.

## 1. Nhiệm vụ
Với mỗi review, xác định **những khía cạnh được nhắc đến** và **cảm xúc** của người viết với từng khía cạnh đó.
- Một review có thể có nhiều khía cạnh, mỗi khía cạnh **một** cực cảm xúc.
- Khía cạnh không được nhắc → để `none` (không chọn gì).
- Review không nói về khía cạnh nào trong danh sách → chọn `OTHERS`.

## 2. Cực cảm xúc

| Nhãn | Khi nào dùng |
|---|---|
| `positive` | Khen, hài lòng, kỳ vọng được đáp ứng |
| `negative` | Chê, thất vọng, phàn nàn, gặp lỗi |
| `neutral` | Nhắc đến nhưng không khen không chê, hoặc khen chê ngang nhau, hoặc chỉ mô tả/hỏi |

## 3. Khía cạnh

| Khía cạnh | Bao gồm | Ví dụ từ khóa |
|---|---|---|
| `SCREEN` | Màn hình: độ sáng, màu, kích thước, cảm ứng | màn hình, hiển thị, cảm ứng, ám màu |
| `CAMERA` | Camera trước/sau, chụp, quay | camera, chụp, selfie, quay phim, xoá phông |
| `FEATURES` | Tính năng: vân tay, Face ID, sóng, wifi, bluetooth, loa, NFC, phần mềm | vân tay, sóng, wifi, loa, nhận diện |
| `BATTERY` | Pin, sạc, nóng khi sạc | pin, sạc, trâu, tụt pin |
| `PERFORMANCE` | Tốc độ, chơi game, lag, đơ, nóng khi dùng | mượt, lag, giật, chơi game, chip |
| `STORAGE` | Bộ nhớ trong, thẻ nhớ | bộ nhớ, GB, thẻ nhớ, đầy bộ nhớ |
| `DESIGN` | Kiểu dáng, màu vỏ, chất liệu, cầm nắm | đẹp, mỏng, nhẹ, sang, vỏ, màu |
| `PRICE` | Giá, đáng tiền, khuyến mãi | giá, rẻ, đắt, đáng tiền, trả góp |
| `GENERAL` | Nhận xét chung về sản phẩm | máy tốt, ok, ưng, đáng mua, tệ |
| `SER&ACC` | Dịch vụ & phụ kiện: nhân viên, cửa hàng, giao hàng, đóng gói, bảo hành, phụ kiện | giao hàng, shop, nhân viên, bảo hành, tai nghe, sạc kèm |

## 4. Quy tắc chung
1. Gắn nhãn theo **ý người viết**, không theo hiểu biết của mình về sản phẩm.
2. Chỉ gắn khía cạnh được **nhắc rõ hoặc ngụ ý rõ** ("dùng cả ngày không phải sạc" → `BATTERY#positive`).
3. Một khía cạnh có cả khen lẫn chê trong cùng câu → **[THẢO LUẬN]** chọn cực nổi trội hay `neutral`?
4. Câu hỏi, so sánh với máy khác, mong muốn ("mong pin trâu hơn") → **[THẢO LUẬN]**
5. Mỉa mai ("pin trâu thật, 2 tiếng hết") → gắn theo nghĩa thật (`negative`).
6. Phủ định ("không tệ", "chẳng nóng") → hiểu đúng nghĩa (`không tệ` thường là `positive` nhẹ).
7. Review chỉ có "ok", "tốt", "5 sao" → `GENERAL`.

## 5. Ca khó (ví dụ)

| Review | Nhãn đề xuất | Ghi chú |
|---|---|---|
| "Pin kém còn lại miễn chê" | `BATTERY#negative`, `GENERAL#positive` | "còn lại miễn chê" là nhận xét chung |
| "Giá hơi cao nhưng máy dùng sướng" | `PRICE#negative`, `GENERAL#positive` | |
| "Giao hàng nhanh, đóng gói cẩn thận" | `SER&ACC#positive` | Giao hàng thuộc SER&ACC |
| "Máy nóng khi chơi game" | `PERFORMANCE#negative` | Nóng khi **dùng** là hiệu năng; nóng khi **sạc** → **[THẢO LUẬN]** BATTERY? |
| "Shop đăng giá này mà bán giá khác" | **[THẢO LUẬN]** `PRICE` hay `SER&ACC`? | Gặp nhiều trên Tiki |
| "Mới dùng 2 ngày chưa biết" | `OTHERS` | Không nói về khía cạnh nào |
| _(thêm ≥ 20 ca khó từ UIT và Tiki trong J-01)_ | | |

## 6. Khác biệt Tiki so với UIT-ViSFD [THẢO LUẬN]
- Review Tiki hay nói về **giao hàng, đóng gói, người bán** → đều thuộc `SER&ACC`?
- Sản phẩm không phải điện thoại (phụ kiện, laptop) → có dùng được bộ khía cạnh này không, hay chỉ gắn nhãn review điện thoại?
- Review về **hàng giả / không chính hãng** → `GENERAL` hay `SER&ACC`?

## 7. Quy trình
1. Đọc hết review trước khi chọn nhãn.
2. Không chắc → đánh dấu "cần thảo luận" trong Label Studio (trường comment), không đoán.
3. Sau vòng luyện 200 câu (J-03): tính Cohen's Kappa từng khía cạnh, họp thống nhất các câu lệch, cập nhật tài liệu này.
