class AutoCleaner:
    def fit_transform(self, input_data):
        return input_data.fillna({"name": "Unknown", "age": 0})