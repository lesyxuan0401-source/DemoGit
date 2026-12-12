# ===== CHỦ ĐỀ 5.3: SQLite =====
# File này chỉ lo việc làm việc với cơ sở dữ liệu.
import sqlite3

FILE_DB = "diem.db"          # tên file CSDL, tự tạo nếu chưa có


def ket_noi():
    """Mở kết nối tới file CSDL."""
    return sqlite3.connect(FILE_DB)


def tao_bang():
    """Tạo bảng 'diem' nếu chưa có."""
    conn = ket_noi()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS diem (
            id     INTEGER PRIMARY KEY AUTOINCREMENT,
            mssv   TEXT NOT NULL,
            ho_ten TEXT NOT NULL,
            mon    TEXT NOT NULL,
            diem   REAL NOT NULL
        )""")
    conn.commit()
    conn.close()


def them(mssv, ho_ten, mon, diem):
    """INSERT: thêm một dòng điểm."""
    conn = ket_noi()
    conn.execute("INSERT INTO diem (mssv, ho_ten, mon, diem) VALUES (?, ?, ?, ?)",
                 (mssv, ho_ten, mon, diem))
    conn.commit()
    conn.close()


def sua(id, mssv, ho_ten, mon, diem):
    """UPDATE: sửa dòng có id tương ứng."""
    conn = ket_noi()
    conn.execute("UPDATE diem SET mssv=?, ho_ten=?, mon=?, diem=? WHERE id=?",
                 (mssv, ho_ten, mon, diem, id))
    conn.commit()
    conn.close()


def xoa(id):
    """DELETE: xóa dòng có id tương ứng."""
    conn = ket_noi()
    conn.execute("DELETE FROM diem WHERE id=?", (id,))
    conn.commit()
    conn.close()


def lay_tat_ca():
    """SELECT: lấy toàn bộ bảng điểm."""
    conn = ket_noi()
    ds = conn.execute("SELECT id, mssv, ho_ten, mon, diem FROM diem").fetchall()
    conn.close()
    return ds


def them_du_lieu_mau():
    """Thêm vài dòng mẫu để demo cho nhanh."""
    mau = [("B001", "Nguyễn Văn An", "Python", 8.5), ("B001", "Nguyễn Văn An", "CSDL", 7.0),
           ("B002", "Trần Thị Bình", "Python", 9.2), ("B002", "Trần Thị Bình", "CSDL", 6.5),
           ("B003", "Lê Minh Cường", "Python", 5.0), ("B003", "Lê Minh Cường", "CSDL", 3.5),
           ("B004", "Phạm Thu Dung", "Python", 7.8), ("B004", "Phạm Thu Dung", "CSDL", 8.8)]
    for m in mau:
        them(*m)
