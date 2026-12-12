# Hệ thống quản lý và phân tích điểm số đại học
Ứng dụng các chủ đề 5.1 (Tkinter), 5.3 (SQLite), 5.5 (NumPy, Pandas, Matplotlib)

## Chạy
    pip install pandas numpy matplotlib
    python main.py
Bấm "Thêm dữ liệu mẫu" để có sẵn dữ liệu demo.

## 3 file = 3 chủ đề
- db.py        : SQLite - tạo bảng, INSERT / UPDATE / DELETE / SELECT
- main.py      : Tkinter - giao diện (Label, Entry, Button, Treeview)
- phan_tich.py : Pandas đọc dữ liệu, NumPy xếp loại, Matplotlib vẽ biểu đồ

## Luồng hoạt động
Nhập điểm (Tkinter) -> lưu vào file diem.db (SQLite) -> Pandas đọc ra để tính toán -> Matplotlib vẽ

## Câu giáo viên hay hỏi
1. Vì sao dùng SQLite? -> Có sẵn trong Python, không cần cài server, dữ liệu lưu thành 1 file.
2. Dấu ? trong câu SQL để làm gì? -> Truyền giá trị an toàn, tránh lỗi SQL injection.
3. conn.commit() để làm gì? -> Lưu thay đổi vào file; thiếu thì INSERT/UPDATE/DELETE không được ghi.
4. DataFrame là gì? -> Bảng dữ liệu của Pandas, giống bảng Excel, có hàng và cột.
5. groupby làm gì? -> Gom các dòng cùng giá trị (vd cùng môn) rồi tính trung bình.
6. np.select làm gì? -> Chọn giá trị theo nhiều điều kiện, như if/elif nhưng áp dụng cho cả cột.
7. mainloop() là gì? -> Vòng lặp giữ cửa sổ mở và chờ người dùng bấm nút.
8. command=ham trong Button? -> Hàm sẽ chạy khi bấm nút (không có dấu ngoặc khi truyền vào).
9. Vì sao tách 3 file? -> Mỗi file làm 1 việc, dễ sửa và dễ giải thích.
