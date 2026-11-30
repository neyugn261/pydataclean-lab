# AutoCleaner API

## fit_transform

- Chữ ký: `fit_transform(data_frame)`.
- Đầu vào: pandas DataFrame.
- Đầu ra: DataFrame đã điền giá trị thiếu cho cột name và age nếu có.
- Lỗi: đối tượng không có phương thức fillna có thể gây AttributeError.

Bản minh họa không hỗ trợ tự suy luận kiểu dữ liệu hay phát hiện outlier.
