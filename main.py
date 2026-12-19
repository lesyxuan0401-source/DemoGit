# ===== CHỦ ĐỀ 5.1: Tkinter =====
# File chính: giao diện. Chạy file này: python main.py
import tkinter as tk
from tkinter import ttk, messagebox

import db
import phan_tich

db.tao_bang()

cua_so = tk.Tk()
cua_so.title("Quản lý và phân tích điểm số đại học")

# Mở cửa sổ ở giữa màn hình, kích thước 1000x620, không cho thu nhỏ quá 800x500
rong, cao = 1000, 620
x = (cua_so.winfo_screenwidth() - rong) // 2
y = (cua_so.winfo_screenheight() - cao) // 2
cua_so.geometry(f"{rong}x{cao}+{x}+{y}")
cua_so.minsize(800, 500)
cua_so.configure(bg="#eef2f7")

# Cột 0 giãn theo chiều ngang, hàng 2 (bảng điểm) giãn theo chiều dọc
cua_so.columnconfigure(0, weight=1)
cua_so.rowconfigure(2, weight=1)

# ---------- Kiểu dáng (màu sắc, phông chữ) ----------
kieu = ttk.Style()
kieu.theme_use("clam")
kieu.configure("TLabelframe", background="#eef2f7")
kieu.configure("TLabelframe.Label", background="#eef2f7", foreground="#2b5b8a", font=("Segoe UI", 10, "bold"))
kieu.configure("TLabel", background="#eef2f7", font=("Segoe UI", 10))
kieu.configure("TFrame", background="#eef2f7")
kieu.configure("Treeview", rowheight=28, font=("Segoe UI", 10))
kieu.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#2b5b8a", foreground="white")
kieu.map("Treeview.Heading", background=[("active", "#2b5b8a")])

# ---------- Tiêu đề ----------
tk.Label(cua_so, text="QUẢN LÝ VÀ PHÂN TÍCH ĐIỂM SỐ ĐẠI HỌC", bg="#2b5b8a", fg="white",
         font=("Segoe UI", 16, "bold"), pady=14).grid(row=0, column=0, sticky="ew")

# ---------- Phần nhập liệu (Label + Entry) ----------
khung_nhap = ttk.LabelFrame(cua_so, text=" Thông tin điểm ")
khung_nhap.grid(row=1, column=0, sticky="ew", padx=20, pady=(14, 6))

nhan = ["MSSV", "Họ tên", "Môn học", "Điểm (0-10)"]
o_nhap = []                                   # lưu 4 ô Entry
for i, ten in enumerate(nhan):
    khung_nhap.columnconfigure(i, weight=1)   # 4 cột chia đều chiều ngang
    ttk.Label(khung_nhap, text=ten).grid(row=0, column=i, sticky="w", padx=8, pady=(8, 0))
    o = ttk.Entry(khung_nhap, font=("Segoe UI", 11))
    o.grid(row=1, column=i, sticky="ew", padx=8, pady=(2, 10))
    o_nhap.append(o)

# ---------- Bảng hiển thị (Treeview) ----------
khung_bang = ttk.Frame(cua_so)
khung_bang.grid(row=2, column=0, sticky="nsew", padx=20, pady=6)
khung_bang.columnconfigure(0, weight=1)
khung_bang.rowconfigure(0, weight=1)

cot = ("id", "mssv", "ho_ten", "mon", "diem")
bang = ttk.Treeview(khung_bang, columns=cot, show="headings", height=10)
rong_cot = [60, 120, 280, 160, 100]
for c, ten, w in zip(cot, ["ID", "MSSV", "Họ tên", "Môn", "Điểm"], rong_cot):
    bang.heading(c, text=ten)
    bang.column(c, width=w, anchor="center")
bang.column("ho_ten", anchor="w")             # họ tên canh trái cho dễ đọc
bang.tag_configure("le", background="#eaf1f8")  # dòng xen kẽ có màu nền
bang.tag_configure("chan", background="white")

thanh_cuon = ttk.Scrollbar(khung_bang, orient="vertical", command=bang.yview)
bang.configure(yscrollcommand=thanh_cuon.set)
bang.grid(row=0, column=0, sticky="nsew")
thanh_cuon.grid(row=0, column=1, sticky="ns")


def tai_bang():
    """Xóa bảng cũ rồi nạp lại dữ liệu từ SQLite."""
    for dong in bang.get_children():
        bang.delete(dong)
    for i, dong in enumerate(db.lay_tat_ca()):
        mau = "le" if i % 2 else "chan"        # tô màu xen kẽ từng dòng
        bang.insert("", "end", values=dong, tags=(mau,))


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
khung_nut = ttk.Frame(cua_so)
khung_nut.grid(row=3, column=0, sticky="ew", padx=20, pady=(6, 18))

ds_nut = [("Thêm", nut_them, "#2e7d32"), ("Sửa", nut_sua, "#1565c0"), ("Xóa", nut_xoa, "#c62828"),
          ("Thống kê", nut_thong_ke, "#6a1b9a"), ("Vẽ biểu đồ", phan_tich.ve_bieu_do, "#ef6c00"),
          ("Thêm dữ liệu mẫu", nut_mau, "#546e7a")]
for i, (ten, ham, mau) in enumerate(ds_nut):
    kieu.configure(f"Nut{i}.TButton", background=mau, foreground="white",
                   font=("Segoe UI", 10, "bold"), padding=9)
    kieu.map(f"Nut{i}.TButton", background=[("active", mau)])
    khung_nut.columnconfigure(i, weight=1, uniform="nut")   # 6 nút rộng bằng nhau
    ttk.Button(khung_nut, text=ten, style=f"Nut{i}.TButton", command=ham).grid(
        row=0, column=i, sticky="ew", padx=4)

tai_bang()
cua_so.mainloop()
