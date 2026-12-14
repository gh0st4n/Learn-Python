"""
02variable.py — contoh kode untuk catatan src/00Basic/02variable.md

Jalankan dengan:
    python3 src/00Basic/02variable.py
"""

# =========================================================
# 1. Membuat dan Mengubah Variabel
# =========================================================

x = 10           # `x` bertipe integer (angka)
print(x, type(x))
x = "Sepuluh"    # sekarang `x` berubah menjadi string (teks)
print(x, type(x))

# =========================================================
# 2. Memberi Nilai ke Banyak Variabel Sekaligus
# =========================================================

# Banyak nilai sekaligus
kota, provinsi, kode_pos = "Takengon", "Aceh", 24519
print(kota, provinsi, kode_pos)

# Satu nilai untuk semua
a = b = c = 10
print("a:", a, "| b:", b, "| c:", c)

# =========================================================
# 3. Aturan Penamaan Variabel
# =========================================================

# Penamaan yang BENAR
nama_lengkap = "Andi"
_umur = 20
nilai2 = 95
print(nama_lengkap, _umur, nilai2)

# Penamaan yang SALAH (akan memicu SyntaxError saat dijalankan)
# 2nilai = 95
# nama-lengkap = "Andi"
# nama lengkap = "Andi"

# Case-sensitive: tiga variabel berbeda
nama = "Budi"
Nama = "Andi"
NAMA = "Citra"
print("nama:", nama, "| Nama:", Nama, "| NAMA:", NAMA)

# =========================================================
# 4. Gaya Penulisan (Naming Convention)
# =========================================================

# Snake case untuk variabel biasa
total_harga = 50000
jumlah_barang = 3
print("Total:", total_harga, "| Jumlah:", jumlah_barang)

# Konstanta ditulis HURUF KAPITAL semua
PI = 3.14
MAX_USER = 100
print("PI:", PI, "| MAX_USER:", MAX_USER)

# =========================================================
# 5. Mengecek Tipe Data Variabel
# =========================================================

harga = 15000
print(type(harga))
print(type(harga) is int)
