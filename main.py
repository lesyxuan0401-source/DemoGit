# ===== CHỦ ĐỀ 5.1: Tkinter =====
# File chính: giao diện. Chạy file này: python main.py
import tkinter as tk
from tkinter import ttk, messagebox

import db
import phan_tich

db.tao_bang()

cua_so = tk.Tk()
cua_so.title("Quản lý và phân tích điểm số đại học")

# ---------- Phần nhập liệu (Label + Entry) ----------
khung_nhap = tk.Frame(cua_so)
khung_nhap.pack(padx=10, pady=10)

nhan = ["MSSV", "Họ tên", "Môn học", "Điểm (0-10)"]
o_nhap = []                                   # lưu 4 ô Entry
for i, ten in enumerate(nhan):
    tk.Label(khung_nhap, text=ten).grid(row=0, column=i)
    o = tk.Entry(khung_nhap, width=18)
    o.grid(row=1, column=i, padx=4)
    o_nhap.append(o)

# ---------- Bảng hiển thị (Treeview) ----------
cot = ("id", "mssv", "ho_ten", "mon", "diem")
bang = ttk.Treeview(cua_so, columns=cot, show="headings", height=12)
for c, ten in zip(cot, ["ID", "MSSV", "Họ tên", "Môn", "Điểm"]):
    bang.heading(c, text=ten)
    bang.column(c, width=120)
bang.pack(padx=10)


def tai_bang():
    """Xóa bảng cũ rồi nạp lại dữ liệu từ SQLite."""
    for dong in bang.get_children():
        bang.delete(dong)
    for dong in db.lay_tat_ca():
        bang.insert("", "end", values=dong)


def lay_du_lieu_nhap():
    """Đọc 4 ô nhập, kiểm tra hợp lệ. Trả về None nếu sai."""
    mssv, ho_ten, mon, diem = [o.get().strip() for o in o_nhap]
    if not (mssv and ho_ten and mon and diem):
        messagebox.showwarning("Thiếu dữ liệu", "Hãy nhập đủ 4 ô")
        return None
    try:
        diem = float(diem)
    except ValueError:
        messagebox.showerror("Lỗi", "Điểm phải là số")
        return None
    if not 0 <= diem <= 10:
        messagebox.showerror("Lỗi", "Điểm phải từ 0 đến 10")
        return None
    return mssv, ho_ten, mon, diem


def chon_dong(event):
    """Bấm vào 1 dòng trong bảng thì đưa dữ liệu lên các ô nhập."""
    chon = bang.selection()
    if chon:
        gia_tri = bang.item(chon[0])["values"]
        for o, v in zip(o_nhap, gia_tri[1:]):
            o.delete(0, tk.END)
            o.insert(0, v)


def nut_them():
    d = lay_du_lieu_nhap()
    if d:
        db.them(*d)
        tai_bang()


def nut_sua():
    chon = bang.selection()
    if not chon:
        messagebox.showinfo("Thông báo", "Hãy chọn 1 dòng để sửa")
        return
    d = lay_du_lieu_nhap()
    if d:
        id_dong = bang.item(chon[0])["values"][0]
        db.sua(id_dong, *d)
        tai_bang()


def nut_xoa():
    chon = bang.selection()
    if chon and messagebox.askyesno("Xác nhận", "Xóa dòng này?"):
        db.xoa(bang.item(chon[0])["values"][0])
        tai_bang()


def nut_thong_ke():
    messagebox.showinfo("Thống kê", phan_tich.thong_ke())


def nut_mau():
    db.them_du_lieu_mau()
    tai_bang()


bang.bind("<<TreeviewSelect>>", chon_dong)

# ---------- Các nút bấm ----------
khung_nut = tk.Frame(cua_so)
khung_nut.pack(pady=10)
for ten, ham in [("Thêm", nut_them), ("Sửa", nut_sua), ("Xóa", nut_xoa),
                 ("Thống kê", nut_thong_ke), ("Vẽ biểu đồ", phan_tich.ve_bieu_do),
                 ("Thêm dữ liệu mẫu", nut_mau)]:
    tk.Button(khung_nut, text=ten, width=14, command=ham).pack(side="left", padx=4)

tai_bang()
cua_so.mainloop()
