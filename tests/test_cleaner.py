import pandas as pd
from pydataclean import AutoCleaner


def test_cleaner():
    df = pd.DataFrame({"name": [None], "age": [None]})
    result = AutoCleaner().fit_transform(df)
    assert result.loc[0, "name"] == "Unknown"
    assert result.loc[0, "age"] == 0
