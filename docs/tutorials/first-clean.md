# Bài học đầu tiên

1. Cài đặt dự án từ thư mục gốc: `python -m pip install -e .`.
2. Tạo DataFrame mẫu và chạy đoạn mã sau.

```python
import pandas as pd
from pydataclean import AutoCleaner

df = pd.DataFrame({"name": [None], "age": [None]})
print(AutoCleaner().fit_transform(df))
```

Kết quả mong đợi: name là Unknown và age là 0.
