class AutoCleaner:
    def fit_transform(self, data_frame):
        return data_frame.fillna({"name": "Unknown", "age": 0})
