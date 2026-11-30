from pydataclean import AutoCleaner
import pandas as pd

df = pd.DataFrame({"name": ["Alice", "Bob", None], "age": [25, None, 30]})
print(AutoCleaner().fit_transform(df))
