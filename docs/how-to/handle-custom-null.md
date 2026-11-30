# Xử lý Null tùy chỉnh

Khi dữ liệu chứa ký hiệu thiếu riêng như N/A, chuẩn hóa trước khi làm sạch.

```python
import pandas as pd
from pydataclean import AutoCleaner

df = pd.DataFrame({"name": ["N/A"], "age": [None]})
df = df.replace("N/A", pd.NA)
result = AutoCleaner().fit_transform(df)
```
