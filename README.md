# PyDataClean

![License](https://img.shields.io/badge/license-MIT-blue)
![Project](https://img.shields.io/badge/project-lab-indigo)

Thư viện minh họa làm sạch dữ liệu thiếu bằng Pandas.

## QuickStart (MWE)

```python
from pydataclean import AutoCleaner
import pandas as pd

df = pd.DataFrame({"name": ["Alice", "Bob", None], "age": [25, None, 30]})
print(AutoCleaner().fit_transform(df))
```

## Cài đặt

```bash
python -m pip install -e .
```

## Tài liệu chi tiết

Xem [trang tài liệu](docs/index.md). Website GitHub Pages sẽ được bổ sung sau khi deploy.

## Giấy phép và đóng góp

MIT License. Đọc [CONTRIBUTING.md](CONTRIBUTING.md) trước khi gửi PR.
