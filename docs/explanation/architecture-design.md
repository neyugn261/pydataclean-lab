# Kiến trúc và thuật toán

AutoCleaner dùng `DataFrame.fillna` với ánh xạ giá trị mặc định theo cột.
Cách này đơn giản, dễ kiểm thử và không thay đổi trực tiếp dữ liệu gốc.
Hạn chế: giá trị mặc định cố định không phù hợp mọi tập dữ liệu.
