# A-01 – Chuẩn hoá cấu trúc repo, shared/clarivo, configs, pyproject

| Jira | Owner | Epic | Ưu tiên | Ước lượng | Phụ thuộc |
|---|---|---|---|---|---|
| CLV-? (chưa tạo) | Member A (Huỳnh Hậu) | E1 – Setup & Docs (CLV-? (chưa tạo)) | High | 1 ngày | — |

**Trạng thái:** Review · **Labels:** `member-a`, `e1-setup-docs` · **Mở khoá cho:** [A-02](A-02-core-docs.md), [A-03](A-03-env-guide-member-b.md)

## Bối cảnh
Repo ban đầu chỉ có crawler. Cần package dùng chung `shared/clarivo` để notebook không chứa logic, và `configs/paths.yaml` để không ai viết đường dẫn cứng.

## Việc cần làm (checklist)
- [ ] Tạo `pyproject.toml` để `pip install -e .`
- [ ] Tạo `configs/paths.yaml` + `clarivo.config.get_path()`
- [ ] Tạo `clarivo.aspects`, `clarivo.schemas`, `clarivo.text.*`, `clarivo.data.*`, `clarivo.baselines.*`
- [ ] Cập nhật `.gitignore`, `requirements.txt`
- [ ] Review lại toàn bộ trước khi commit

## Input / Output (đường dẫn cụ thể)
- **Input:** Repo hiện tại
- **Output:** `pyproject.toml`, `configs/paths.yaml`, `shared/clarivo/`

## Definition of Done
- [ ] `pip install -e .` chạy được
- [ ] `from clarivo.config import get_path` dùng được trong notebook
- [ ] Đã review và commit
- [ ] Đã viết báo cáo và chuyển Jira sang Done

## Báo cáo: `docs/reports/member-a/A-01-repo-structure.md`
