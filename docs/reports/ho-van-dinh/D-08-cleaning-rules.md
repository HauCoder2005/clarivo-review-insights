# <D-08> – <Khảo sát nhiễu văn bản & chốt quy tắc làm sạch (Tiki vs UIT) (Dinh)>

| Người thực hiện | Ngày       | Jira | Notebook/Code liên quan                               |
| --------------- | ---------- | ---- | ----------------------------------------------------- |
| Hồ Văn Dinh     | 2026-08-12 | D-08 | `02_text_noise_audit.ipynb`, `01_field_mapping.ipynb` |

## 1. Mục tiêu

- Hoàn thiện `01_field_mapping.ipynb.ipynb`, kiểm tra các trường của 2 nguồn dữ liệu là UIT và Tiki, đề xuất drop và thống nhất trường khi gộp 2 bộ data
- Hoàn thiện `02_text_noise_audit.ipynb`, xác định các loại nhiễu cơ bản ảnh hưởng đến chất lượng dữ liệu, chạy mẫu thử, thống kê nhiễu và đề xuất giải quyết nhiễu

## 2. Dữ liệu sử dụng (nguồn, số lượng, phiên bản)

- Dữ liệu sử dụng: `LuongPhan/UIT-ViSFD`, `data/tiki`

## 3. Phương pháp

- Thao tác với file notebook `01_field_mapping.ipynb` và `02_text_noise_audit.ipynb`
- Tải dữ liệu
- Phân tích dữ liệu ở mức cơ bản, kiểm tra số lượng, kiểm tra giá trị thiếu, so khớp, xem kiểu dữ liệu, đề xuất giải pháp và đưa ra nhận xét

## 4. Kết quả (bảng, hình, con số)

## Kết quả đối chiếu trường dữ liệu

**Nhận xét:** Hoàn tất kiểm tra và đối chiếu mapping giữa UIT-ViSFD và Tiki.

| STT | field      | uit        | tiki       | Ghi chú                        |
| --: | ---------- | ---------- | ---------- | ------------------------------ |
|   0 | source     | 'uit'      | platform   | Chuẩn hóa thành uit hoặc tiki  |
|   1 | review_id  | comment_id | review_id  | Chuẩn hóa kiểu string          |
|   2 | content    | comment    | content    | Nội dung văn bản gốc           |
|   3 | rating     | n_star     | rating     | Kiểm tra giá trị từ 1 đến 5    |
|   4 | created_at | date_time  | created_at | Kiểm tra định dạng và timezone |
|   5 | product_id | NULL       | product_id | UIT không cung cấp trường này  |
|   6 | variant    | NULL       | attributes | UIT không cung cấp trường này  |

### Các trường cần loại bỏ

| Trường          | Lý do                         |
| --------------- | ----------------------------- |
| tiki.title      | Nguy cơ rò rỉ tín hiệu rating |
| tiki.author     | Thông tin cá nhân             |
| tiki.images     | Ngoài phạm vi mô hình văn bản |
| tiki.crawled_at | Thời điểm thu thập dữ liệu    |

## Kiểm thử bộ phát hiện nhiễu

### Quy ước

| Ký hiệu | Loại nhiễu                        |
| ------- | --------------------------------- |
| EMO     | Emoji / emoticon                  |
| REP     | Ký tự kéo dài                     |
| TEE     | Teencode / viết tắt               |
| LNG     | Lẫn tiếng Anh / ngôn ngữ khác     |
| NFC     | Unicode chưa NFC                  |
| URL     | URL / số điện thoại / mã giảm giá |
| SPM     | Spam / tự quảng cáo               |
| SHT     | Review dưới 3 từ                  |
| DUP     | Trùng lặp nguyên văn              |

### Kết quả kiểm thử

| STT | Text                                 | EMO   | REP   | TEE   | LNG   | NFC   | URL   | SPM   | SHT   | DUP   |
| --: | ------------------------------------ | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- |
|   0 | Sản phẩm đẹp quá 😍                  | True  | False | False | False | False | False | False | False | False |
|   1 | Đẹppppp lắm luôn                     | False | True  | False | False | False | False | False | False | False |
|   2 | Sp ko tốt như mong đợi               | False | False | True  | False | False | False | False | False | False |
|   3 | Chất lượng very good                 | False | False | False | True  | False | False | False | False | False |
|   4 | Inbox để mua hàng                    | False | False | False | False | False | False | True  | False | False |
|   5 | Tốt                                  | False | False | False | False | False | False | False | True  | True  |
|   6 | Xem tại https://example.com          | False | False | False | False | False | True  | False | False | False |
|   7 | Sản phẩm chất lượng, giao hàng nhanh | False | False | False | False | False | False | False | False | False |

## Kết quả audit trên dữ liệu thực tế

| STT | Source | Text                                                                                                                                                  | EMO   | REP   | TEE   | LNG   | NFC   | URL   | SPM   | SHT   | DUP   |
| --: | ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- |
|   0 | uit    | Mới mua máy này Tại thegioididong thốt nốt cảm thấy ok bin trâu chụp ảnh đẹp loa nghe to bắt wf khỏe sóng ổn định, giá thành vừa với túi tiền, nhâ... | False | False | True  | False | False | False | False | False | False |
|   1 | uit    | Pin kém còn lại miễn chê mua 8/3/2019 tình trạng pin còn 88% có ai giống tôi không                                                                    | False | False | False | False | False | False | False | False | False |
|   2 | uit    | Sao lúc gọi điện thoại màn hình bị chấm nhỏ nháy gần camera trước vậy(lúc có lúc không)                                                               | False | False | False | False | False | False | False | False | False |
|   3 | uit    | Mọi người cập nhật phần mềm lại, nó sẽ bớt tốn pin, mình đã thử rồi, mọi thứ cũng ok, nhưng vân tay ko nhạy                                           | False | False | True  | False | False | False | False | False | False |
|   4 | uit    | Mới mua Sài được 1 tháng thấy pin rất trâu, Sài bao mượt. Nhưng có 1 lỗi nhỏ là mình nghe nhạc bằng tai nghe nghe hơi lâu ko biết sao nó ko nghe ...  | False | True  | True  | False | False | False | False | False | False |

## Thống kê nhiễu văn bản

### Tổng quan dữ liệu

| Nguồn         | Số lượng review |
| ------------- | --------------: |
| UIT-ViSFD     |          11.122 |
| Tiki          |          67.415 |
| **Tổng cộng** |      **78.537** |

### Số lượng review chứa từng loại nhiễu

| Loại nhiễu                        |   UIT |   Tiki |
| --------------------------------- | ----: | -----: |
| Emoji / emoticon                  |   682 |    689 |
| Ký tự kéo dài                     | 1.634 |  1.950 |
| Teencode / viết tắt               | 5.661 |  8.369 |
| Lẫn tiếng Anh / ngôn ngữ khác     |    71 |  1.029 |
| Unicode chưa NFC                  |   331 |    329 |
| URL / số điện thoại / mã giảm giá |     6 |     41 |
| Spam / tự quảng cáo               |     4 |     22 |
| Review dưới 3 từ                  |     2 | 41.951 |
| Trùng lặp nguyên văn              |     1 | 27.565 |

### Tỷ lệ review chứa từng loại nhiễu

| Loại nhiễu                        | UIT (%) | Tiki (%) |
| --------------------------------- | ------: | -------: |
| Emoji / emoticon                  |    6,13 |     1,02 |
| Ký tự kéo dài                     |   14,69 |     2,89 |
| Teencode / viết tắt               |   50,90 |    12,41 |
| Lẫn tiếng Anh / ngôn ngữ khác     |    0,64 |     1,53 |
| Unicode chưa NFC                  |    2,98 |     0,49 |
| URL / số điện thoại / mã giảm giá |    0,05 |     0,06 |
| Spam / tự quảng cáo               |    0,04 |     0,03 |
| Review dưới 3 từ                  |    0,02 |    62,23 |
| Trùng lặp nguyên văn              |    0,01 |    40,89 |

### Nhận xét

- UIT có tỷ lệ teencode cao nhất, chiếm 50,90%.
- Tiki có tỷ lệ review dưới 3 từ cao nhất, chiếm 62,23%.
- Tỷ lệ trùng lặp nguyên văn của Tiki là 40,89%, cao hơn đáng kể so với UIT (0,01%).
- UIT có tỷ lệ emoji, ký tự kéo dài và Unicode chưa NFC cao hơn Tiki.
- Hai nguồn có đặc điểm nhiễu khác nhau, cần áp dụng thống nhất quy tắc làm sạch để tránh tạo domain shift giả.
- Kết quả phản ánh các trường hợp được bộ phát hiện dựa trên luật gắn cờ, chưa phải kết quả xác minh thủ công toàn bộ dữ liệu.

## Ví dụ thực tế theo từng loại nhiễu

### 1. Emoji / Emoticon

| STT | Source | Text                                                                                                                                                  |
| --: | ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
|   0 | uit    | Mình mới mua iPhone 8plus128gd hôm 13/9/2020 tại cửa hàng ... Nhân viên phục vụ chu đáo dễ thư...                                                     |
|   1 | uit    | Máy khá ngon biết cách dùng ko gì là ko thể, pin dùng lâu hay nhanh tụt do người dùng cả 😆 😆                                                        |
|   2 | uit    | Quảng cáo vài phút lại hiện lên. Cảm thấy rất phiền 😞. Không biết có cách nào khắc phục không. Pin ổn, xạc nhanh                                     |
|   3 | uit    | Mình mới mua hồi sáng. Nhìn chung máy khá ổn. Camera chụp theo mình thấy rõ nét (rõ quá k che dc khuyết điểm trên mặt) 😂. Vân tay k nhạy. Pin tạm... |
|   4 | uit    | Quá tuyệt vời, đúng là tiền nào của đấy mà. Lựa chọn Apple quả là không sai, sang chảnh ❤️ ❤️ ❤️                                                      |
|   5 | tiki   | Cắm điện vào xài vivu, tốc độ cao, rất thích :D                                                                                                       |
|   6 | tiki   | Em chào chị, e tên [NAME] làm việc tại Giaohangtietkiem! Em có gọi cho chị để xin tư vấn dịch vụ gửi hàng Em mong được trao đổi hợp tác phụ chăm...   |
|   7 | tiki   | mua Wi-Fi về để có dữ liệu di động mà lại không có:))                                                                                                 |
|   8 | tiki   | Phát mạnh mẫu mã đẹp nhưng pin yếu :)) xài dc 8 tiếng thôi.                                                                                           |
|   9 | tiki   | Ok. Đã in được từ Iphone :)                                                                                                                           |

### 2. Ký tự kéo dài

| STT | Source | Text                                                                                                                                                  |
| --: | ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
|  10 | uit    | Có cách nào giúp đỡ hao pin k.. con mình pin k ổn................................                                                                     |
|  11 | uit    | Sản phẩm pua xuất sắc màn hình đẹp, cấu hình mạnh, camera chụp ảnh rất đẹp,pin trâu sạc nhanh, nhiều tính năng thú vị, giá púa rẻ. Tốt nhất trong ... |
|  12 | uit    | Thik nhất là tắt máy game vẫn chạy.máy thì quá ok trong tầm giá ko có đối thủ...                                                                      |
|  13 | uit    | Sản phẩm vượt trội...công nghệ mới nhất cho người dùng không thể thiếu trong cuộc sống của chúng ta                                                   |
|  14 | uit    | Tùy theo yêu cầu sử dụng mỗi người, trước khi mua một dòng máy nào ta cần kiểm chứng thông tin cụ thể từng sản phẩm có phù hợp không?. Tôi dùng ip... |
|  15 | tiki   | giao hàng nhanh, đóng gói rất cẩn thận, ủng hộ shop 5×××××                                                                                            |
|  16 | tiki   | hàng ổn, tuy nhiên mode ap không thấy chức năng \*\*\* wifi, chắc mode này ko có chỉ có ở mode router                                                 |
|  17 | tiki   | Mình ngồi ở trung tâm mà sao sóng có vẻ yếu aaaaaaaaa                                                                                                 |
|  18 | tiki   | good ddddd                                                                                                                                            |
|  19 | tiki   | Mua hàng ở tiki chưa bao giờ thất vọng, đặc biệt là đóng gói và ship hàng, giao siêu nhanh, đặt tối là 9h30 sáng đã giao rồi. Hàng đúng mô tả, bắt... |

### 3. Teencode / Viết tắt

| STT | Source | Text                                                                                                                                                  |
| --: | ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
|  20 | uit    | Máy khá tệ mình mua được tầm 2 tháng. bắt yếu cực ngồi bên cục wifi mà ping cao vcl không thể nào chơi được ngồi bên cục wifi cũng vô dụng :(( ...    |
|  21 | uit    | Ad cho hỏi nếu mình mua màu tím mới dc vài tuần. Giờ mang ra đổi màu xanh được ko. Mất thêm tiền ko. Mình thích màu xanh hơn.                         |
|  22 | uit    | Mới dùng dc mấy tháng thấy máy cũng dc, nghe fm ko tai nghe rất tốt, pin thì ko dc trâu ngày nào cũng phải sạc. Còn bền ko thì c...                   |
|  23 | uit    | máy dùng thì mượt mà tuy nhiên rất nhanh nóng. thỉnh thoảng lại xuất hiện nhiều lỗi vặt rất khó chịu. loa nghe không được hay. camara trước rất ả...  |
|  24 | uit    | Không hiểu s các bạn mua đánh giá thế này thế kia còn riêng mình cảm thấy khá là tốt vs dòng này chụp bảo đẹp chơi game Bảo ngon pin khá ổn lướt w... |
|  25 | tiki   | tôi đã mua và sử dụng thấy chất lượng sản phẩm như mong đợi. thiết bị phát wifi ổn định. tuy nhiên thời lượng pin chưa cao lắm. thanh toán qua mom... |
|  26 | tiki   | dùng ổn nhưng không bật mà vẫn nóng ko hiểu tại sao                                                                                                   |
|  27 | tiki   | Ok                                                                                                                                                    |
|  28 | tiki   | Các bạn đã làm rất tốt khi bán 1 SP giá tốt, giao hàng nhanh và xuất cả HĐTC cho khách hàng là Doanh nghiệp. Cảm ơn TIKI.                             |
|  29 | tiki   | sp tuyệt vời, dễ sử dụng. tưởng cn mới giao hn đã nhận được                                                                                           |

### 4. Lẫn tiếng Anh / Ngôn ngữ khác

| STT | Source | Text                                                                                                                                                   |
| --: | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
|  30 | uit    | \_VỀ SẢN PHẨM:\nSản phẩm tốt trong tầm giá\nGame rất mượt..đôi lúc loag do k ăn mạng\nPin khoẻ..\n_VỀ TGDD:\nNhân viên nhiệt tình, chu đáo, vui vẻ ... |
|  31 | uit    | Good máy dùng mượt pin thì hơi kém tí nói chung ok nhân viên nhiệt tình thanks thế giới di động                                                        |
|  32 | uit    | Tot chup anh dep pin trau mh dung ca ngay mang hinh dep may ban cu noi ko on pin nay kia nhug mh thay mh dung hon 2 tuan thay may muot on tat ca       |
|  33 | uit    | Trải nghiệm 20 ngày cho sản phẩm :Sản phẩm đẹp,pin sạc bao nhanh, mượt mà... rất thích sản phẩm này... nói chung những thứ tốt nhất điều ở đây...h...  |
|  34 | uit    | Sử dụng được 3 ngày thấy cấu hình đẹp, mượt ko giật lag như mọi người đánh giá pin khá trâu có thể sử dụng một ngày mở khóa vân tay khá nhanh..th...   |
|  35 | tiki   | great                                                                                                                                                  |
|  36 | tiki   | Great                                                                                                                                                  |
|  37 | tiki   | Good                                                                                                                                                   |
|  38 | tiki   | Cai driver linux dc. Monitor va packet injection yeu. Chip 8811au. Chua hai long lam. Tam dc.                                                          |
|  39 | tiki   | Good!                                                                                                                                                  |

### 5. Unicode chưa NFC

| STT | Source | Text                                                                                                                                                |
| --: | ------ | --------------------------------------------------------------------------------------------------------------------------------------------------- |
|  40 | uit    | Hôm nay mình mới lấy về Nhượt điểm:hiện laz nhẹ, nhận diện khuôn mặt không nhạy lắm,cài cân bằng sáng bị lỗi,Ưu điểm: came ra to...                 |
|  41 | uit    | Điện thoại mua 1 tuần dài tốt, không có gì bàn cãi, nhân viên nhiệt tình.......                                                                     |
|  42 | uit    | Bin mau hết. Kg xai vẫn vậy.vân tay qua yếu, theo gia sản phẩm thì chưa được hài lòng                                                               |
|  43 | uit    | Sài cũng rất ok máy chạy mượt, nhưng còn vân tay thì không tốt mấy,cứ báo không đúng làm bực cả mình. Còn lại tất cả đều tốt                        |
|  44 | uit    | Sản phẩm này rất tuyệt vời tôi rất Ứng. Nhân viên thì nhiệt tình                                                                                    |
|  45 | tiki   | Đóng gói cẩn thận, cài đặt dễ dàng. Bảo vệ toàn diện, đủ ngày sử dụng. Cảm ơn Tiki.                                                                 |
|  46 | tiki   | ok ổn định bắt sóng ok                                                                                                                              |
|  47 | tiki   | sau thời gian sử dụng máy xài ok nhưng dung lượng pin ít nên hết khá nhanh                                                                          |
|  48 | tiki   | Mình đã mua và sử dụng bộ thu sóng wifi TP-LINK TL-WN822N - USB Wifi (high gain) chuẩn N tốc độ 300Mbps rất tốt. Sóng bắt rất khỏe :D Bạn nào sử... |
|  49 | tiki   | hàng tốt, mạng ổn định, shop nhiệt tình                                                                                                             |

### 6. URL / Số điện thoại / Mã giảm giá

| STT | Source | Text                                                                                                                                                |
| --: | ------ | --------------------------------------------------------------------------------------------------------------------------------------------------- |
|  50 | uit    | Mẹ mình tên [NAME] số đt [PHONE], hôm qua có đặt onl 1 ViVo Y91C. Hôm nay sao chưa thấy giao ạ. Em cảm ơn. \nCó gì liên hệ gmail ...                |
|  51 | uit    | Máy xài tuyệt vời ko chê game liên quân thì test thử xog xóa máy chủ yếu xài lướt web lm vc rất là mượt mặc dù chỉ là con chip mediatek g90t như... |
|  52 | uit    | Đang xài và mình có làm một bài tes về game pubg các bạn tham khảo nhé [URL]                                                                        |
|  53 | uit    | Hơi giật nhưng mượt mà chạy ứng dụng tốt nhân viên OK hài lòng [PHONE]\n[PHONE] là số phone của mình đã từng mua hàng ở thế giới Di Động máy...     |
|  54 | uit    | Mọi người vào xem giúp mình cái clip xem có cách nào giống mình ko nhé. \nTrước khi màn hình tắt hẳn thì nó nháy 1 phát rất sáng.\nNhư trong ...    |
|  55 | tiki   | ngon bổ rẻ trong tầm giá. vì mình cũng dùng qua con này rồi. print chất lượng màu ok. giấy hơi ẩm sau print. chậm, thích hợp sử dụng trong gia...   |
|  56 | tiki   | Các bạn vào trang này tải Diver cài và sử dụng được luôn nhé, nhớ cắm sản phẩm vào lỗ usb trước khi cài! [URL]                                      |
|  57 | tiki   | Hàng nét. Sinh Đôi Shop - Quà Tặng & Phụ Kiện Chi nhánh 1: [ADDRESS] [URL]                                                                          |
|  58 | tiki   | ngon bổ rẻ trong tầm giá. vì mình cũng dùng qua con này rồi. print chất lượng màu ok. giấy hơi ẩm sau print. chậm, thích hợp sử dụng trong gia...   |
|  59 | tiki   | Tiki giao hàng nhanh, 365 dùng tiện, nên đc tặng mình mua tiếp,săn sale và thêm mã giảm giá nên thấy hài lòng                                       |

### 7. Spam / Tự quảng cáo

| STT | Source | Text                                                                                                                                                    |
| --: | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
|  60 | uit    | Máy này dùng quá ok luôn hôm qua mình mới mua và cảm nhận được hàng đẹp nói chung là OK                                                                 |
|  61 | uit    | Pin trâu,game mượt, có điều cảm ứng hơi liệt... mà họ qua mình coi đb nửa tiếng thoát ra chơi game thì hình nền bị đen ứng dụng còn thì cho mình hỏi... |
|  62 | uit    | Hôm qua mình mới mua ip 7 plus. Cảm giác máy bắt sóng rất kém, không bao giờ đủ 4 vạch sóng cho dù là ngay cột phát sóng. Chỉ đc 1 hay 2 vạch thôi.     |
|  63 | uit    | Máy mình mua ở chi nhánh Võ văn ngân hôm qua, tạm thời máy xài chưa thấy bị gì, lúc đầu tính chọn 9s nhưng nghe review nhiều lỗi quá nên chọn con...    |
|  64 | tiki   | TỐP NHẬN HÀNG ĐẦU TIÊN 😍. [NAME] ❤️ Shop đăng 37.990k mà bán tận 39.990k. Bịp lắm nha. Hehe. AE săn sale qua mình nhé. Mình là [NAME] 🤗 🤗 🤗         |
|  65 | tiki   | Mình săn sale 11.11 nên mua với giá 2.2tr. Tiki giao hàng nhanh. Mình vừa in thử 1 lần thì thấy máy in chất lượng, mực ra đều rõ. Hi vọng bền lâu ...   |
|  66 | tiki   | Tiki giao hàng nhanh, 365 dùng tiện, nên đc tặng mình mua tiếp,săn sale và thêm mã giảm giá nên thấy hài lòng                                           |
|  67 | tiki   | Săn sale nó phải như này. AE qua nhóm mình săn sale mình trả công cao nhé. 500k 1 đơn 😍 😍 😍                                                          |
|  68 | tiki   | Cho 1 sao vì các lí do sau 1. Năm lần 7 lượt đặt xong bị huỷ, or đê treo (đặt - huỷ - đặt - bị treo đơn hàng ... từ 9/9 đến khoảng 17/12 mới mua đc)... |

### 8. Review dưới 3 từ

| STT | Source | Text                                                                              |
| --: | ------ | --------------------------------------------------------------------------------- |
|  69 | uit    | Hài lòng.                                                                         |
|  70 | uit    | Tuyệt vời 👍 👍 👍 👍 👍 👍 👍 👍 👍 👍 👍 👍 👍 👍 👍 👍 👍 👍 👍 👍 👍 👍 👍 👍 |
|  71 | tiki   |                                                                                   |
|  72 | tiki   |                                                                                   |
|  73 | tiki   |                                                                                   |
|  74 | tiki   |                                                                                   |
|  75 | tiki   |                                                                                   |

**Nhận xét:**

- UIT có 2 review được xác định dưới 3 từ.
- Tiki có 41.951 review dưới 3 từ, chiếm 62,23%.
- Các mẫu Tiki được trích xuất đều có nội dung hiển thị rỗng.
- Cần phân biệt review rỗng và review ngắn nhưng vẫn chứa thông tin cảm xúc.
- Gắn cờ is_short thay vì loại bỏ trực tiếp.

### 9. Trùng lặp nguyên văn

| STT | Source | Text                                                                                                                                                  |
| --: | ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
|  76 | uit    | Sản phẩm tuyệt vời.                                                                                                                                   |
|  77 | tiki   | sóng tốt, dễ sử dụng, pin ko đc 8h như qc.                                                                                                            |
|  78 | tiki   | mình mua ngày 30/9, thấy hộp bị mở, ko thấy giấy key, mà có đĩa, mình tưởng nay cày key trong đĩa, loay hoay nay 30/10 mới cài, phát hiện yêu cầu ... |
|  79 | tiki   | Ở quê mà tốc độ cao quá, hơi ấm thôi                                                                                                                  |
|  80 | tiki   | June.8.2021: mới lắp xong, mình **_ trên speed_** thì đường 5G nhanh hơn 2 đường kia. nhà mình đang dùng gói 50mb của vnpt. (2 đường kia là: 1 đườ... |
|  81 | tiki   | truyền sóng tốt                                                                                                                                       |

## Từ điển Teencode ban đầu

| STT | original | normalized |
| --: | -------- | ---------- |
|   0 | ko       | không      |
|   1 | dc       | được       |
|   2 | đc       | được       |
|   3 | sp       | sản phẩm   |
|   4 | khum     | không      |
|   5 | hok      | không      |
|   6 | mn       | mọi người  |
|   7 | mik      | mình       |
|   8 | cx       | cũng       |

**Tổng số ánh xạ:** 9.

**File lưu trữ:** `configs/teencode.json`

## 5. Vấn đề gặp phải & cách xử lý

- Chưa phát sinh vấn đề nào

## 6. Đề xuất bước tiếp theo

- Tiến đến task tiếp theo sau khi task này được duyệt và chuyển sang Done
