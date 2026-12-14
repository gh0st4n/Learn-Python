"""
01syntax.py — contoh kode untuk catatan src/00Basic/01syntax.md

Jalankan dengan:
    python3 src/00Basic/01syntax.py
"""

# =========================================================
# 1. Output dan Komentar
# =========================================================

# Komentar satu baris: diawali tanda pagar.
print("Halo, Gh0sT4n")

"""
Komentar banyak baris.
Python mengabaikan semua teks di dalam tanda kutip tiga ini.
"""

# =========================================================
# 2. Variabel dan Tipe Data
# =========================================================

nama = "Budi"    # String (teks)
umur = 25        # Integer (bilangan bulat)
tinggi = 179.5   # Float (bilangan desimal)
_siswa = True    # Boolean (True / False)

print(nama, umur, tinggi, _siswa)
print("Tipe data:", type(nama), type(umur), type(tinggi), type(_siswa))

# Case-sensitive: dua variabel berbeda.
umur = 25
Umur = 50
print("umur:", umur, "| Umur:", Umur)

# =========================================================
# 3. Indentasi dan Percabangan (Conditionals)
# =========================================================

nilai = 85

if nilai >= 90:
    print("Nilai: A")
elif nilai >= 80:
    print("Nilai: B")
else:
    print("Terus Belajar")

# =========================================================
# 4. Perulangan (Loops)
# =========================================================

# For loop
buah = ["Apel", "Anggur", "Semangka"]
for i in buah:
    print(i)

# While loop
count = 0
while count < 3:
    print("count:", count)
    count += 1

# =========================================================
# 5. Fungsi (Functions)
# =========================================================


def sapa(user):
    """Mengembalikan sapaan untuk `user`."""
    return f"Halo {user}!"


pesan = sapa("Lisna")
print(pesan)
print(sapa("Gh0sT4n"))
