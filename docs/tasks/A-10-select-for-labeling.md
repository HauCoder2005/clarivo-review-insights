# A-10 – Chọn ~1.500 review điện thoại để gắn nhãn

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member A (Huỳnh Hậu) | E4 – Xử lý dữ liệu Tiki (CLV-? (chưa tạo)) | High | 0,5 ngày | [A-09](A-09-tiki-cleaning.md), [A-07](A-07-new-sources-survey.md) |

**Trạng thái:** To Do · **Labels:** `member-a`, `e4-tiki-data` · **Mở khoá cho:** [J-02](J-02-label-studio-setup.md)

**Notebook:** `data-science/notebooks/tiki/03_select_for_labeling.ipynb`

## Bối cảnh
**Vướng dữ liệu:** sau làm sạch, danh mục điện thoại Tiki (1789) chỉ còn **154 review**, thiếu ~1.350 so với mục tiêu. Danh mục con smartphone (1795) nằm trong 1789 nên cào riêng không thêm được. Cần chọn hướng bổ sung trước khi xuất file.

## Việc cần làm (checklist)
- [ ] Chọn hướng bổ sung: (a) nguồn mới từ A-07 (Thế Giới Di Động/CellphoneS), (b) Shopee/Lazada (A-05, A-06), (c) mở rộng sang review laptop/phụ kiện với bộ khía cạnh điều chỉnh
- [ ] Thêm dữ liệu mới vào `configs/paths.yaml` và notebook
- [ ] Chạy `data-science/notebooks/tiki/03_select_for_labeling.ipynb` với `CATEGORY_IDS`/nguồn đã chọn
- [ ] Kiểm tra mẫu: đa dạng thương hiệu, số sao, thời gian; 200 câu chung

## Input / Output (đường dẫn cụ thể)
- **Input:** `data/processed/tiki_reviews.parquet` (+ nguồn bổ sung)
- **Output:** `data/labeling/tiki_labeling_tasks.json`, `.csv`

## Definition of Done
- [ ] ~1.500 câu + 200 câu chung đã xuất
- [ ] Báo cáo nêu rõ nguồn và phân bố của mẫu
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-a/A-10-select-for-labeling.md`
