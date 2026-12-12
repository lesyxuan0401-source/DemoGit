# ===== CHỦ ĐỀ 5.5: NumPy, Pandas, Matplotlib =====
# File này lo việc phân tích điểm và vẽ biểu đồ.
import sqlite3
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import db


def doc_du_lieu():
    """Pandas đọc bảng 'diem' từ SQLite thành DataFrame (giống 1 bảng Excel)."""
    conn = db.ket_noi()
    df = pd.read_sql_query("SELECT * FROM diem", conn)
    conn.close()
    # NumPy: chọn xếp loại theo điều kiện, điều kiện nào đúng trước thì lấy
    dieu_kien = [df["diem"] >= 8.5, df["diem"] >= 7.0, df["diem"] >= 5.5, df["diem"] >= 4.0]
    xep_loai = ["Giỏi", "Khá", "Trung bình", "Yếu"]
    df["xep_loai"] = np.select(dieu_kien, xep_loai, default="Kém")
    return df


def thong_ke():
    """Trả về đoạn văn bản thống kê tổng quan."""
    df = doc_du_lieu()
    if df.empty:
        return "Chưa có dữ liệu."
    tb = df["diem"].mean()                      # điểm trung bình
    cao, thap = df["diem"].max(), df["diem"].min()
    ty_le_dat = (df["diem"] >= 4.0).mean() * 100  # % điểm từ 4 trở lên
    tb_sv = df.groupby("ho_ten")["diem"].mean().sort_values(ascending=False)
    return (f"Số bản ghi: {len(df)}\n"
            f"Điểm trung bình: {tb:.2f}\n"
            f"Cao nhất: {cao}  |  Thấp nhất: {thap}\n"
            f"Tỉ lệ đạt (>= 4.0): {ty_le_dat:.1f}%\n"
            f"Sinh viên điểm TB cao nhất: {tb_sv.index[0]} ({tb_sv.iloc[0]:.2f})")


def ve_bieu_do():
    """Matplotlib: vẽ 2 biểu đồ cạnh nhau."""
    df = doc_du_lieu()
    if df.empty:
        return
    plt.figure(figsize=(10, 4))

    # Biểu đồ 1: điểm trung bình theo môn (cột)
    plt.subplot(1, 2, 1)
    tb_mon = df.groupby("mon")["diem"].mean()
    plt.bar(tb_mon.index, tb_mon.values, color="steelblue")
    plt.title("Điểm trung bình theo môn")
    plt.ylabel("Điểm")
    plt.ylim(0, 10)

    # Biểu đồ 2: số lượng từng xếp loại (tròn)
    plt.subplot(1, 2, 2)
    dem = df["xep_loai"].value_counts()
    plt.pie(dem.values, labels=dem.index, autopct="%1.0f%%")
    plt.title("Tỉ lệ xếp loại")

    plt.tight_layout()
    plt.show()
