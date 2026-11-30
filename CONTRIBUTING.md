# Hướng dẫn đóng góp

## Thiết lập môi trường

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e . pytest mkdocs-material
```

## Quy tắc commit

- `feat:` thêm tính năng.
- `fix:` sửa lỗi.
- `docs:` cập nhật tài liệu.

## Trước khi gửi PR

```bash
python -m pytest
mkdocs build --strict
```

Cập nhật tài liệu và changelog cùng thay đổi mã nguồn. Chỉ gửi PR khi kiểm thử đạt.
