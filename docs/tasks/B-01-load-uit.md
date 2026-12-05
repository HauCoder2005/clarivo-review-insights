# B-01 – Tải & kiểm tra UIT-ViSFD

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member B (Hồ Văn Dinh) | E3 – Xử lý dữ liệu UIT-ViSFD (CLV-? (chưa tạo)) | High | 0,5 ngày | [A-03](A-03-env-guide-member-b.md) |

**Trạng thái:** To Do · **Labels:** `member-b`, `e3-uit-data` · **Mở khoá cho:** [B-02](B-02-eda-uit.md), [B-04](B-04-text-normalization.md)

**Notebook:** `data-science/notebooks/uit/01_load_and_inspect.ipynb`

## Bối cảnh
UIT-ViSFD (11.122 bình luận điện thoại, 10 khía cạnh) là tập có nhãn chính để huấn luyện. Bước đầu là tải về và kiểm tra.

## Việc cần làm (checklist)
- [ ] Chạy `data-science/notebooks/uit/01_load_and_inspect.ipynb`
- [ ] Đối chiếu số dòng với bài báo (7.786 / 1.112 / 2.224)
- [ ] Ghi nhận null, trùng, rò rỉ giữa split
- [ ] Trả lời các câu TODO trong notebook

## Input / Output (đường dẫn cụ thể)
- **Input:** Hugging Face `visolex/ViSFD`
- **Output:** `data/uit/raw/{train,dev,test}.parquet`

## Definition of Done
- [ ] Notebook chạy hết, cell kiểm tra cuối in OK
- [ ] Báo cáo có bảng số dòng và trích dẫn bài báo
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-b/B-01-load-uit.md`
