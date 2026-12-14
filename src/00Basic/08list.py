"""
08list.py — contoh kode untuk catatan src/00Basic/08list.md

Mencakup: membuat list, indeks, slicing, ubah item, tambah/hapus,
cari, urutkan, salin, operator, dan list comprehension.

Jalankan dengan:
    python3 src/00Basic/08list.py
"""


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Membuat List
# =========================================================
judul("1. Membuat List")

angka = [10, 20, 30]
buah = ["Apel", "Anggur", "Semangka"]
kosong = []
campur = [1, "dua", 3.5, True]

print(angka, buah, kosong, campur)
print("type(angka)  :", type(angka))
print("list('abc')  :", list("abc"))
print("list(range3) :", list(range(3)))

matriks = [[1, 2], [3, 4]]
print("matriks      :", matriks)
print("matriks[1][0]:", matriks[1][0])

# =========================================================
# 2. Panjang, Indeks, Slicing
# =========================================================
judul("2. Panjang, Indeks, Slicing")

buah = ["Apel", "Anggur", "Semangka", "Mangga"]

print("len(buah)   :", len(buah))
print("buah[0]     :", buah[0])
print("buah[-1]    :", buah[-1])
print("buah[1:3]   :", buah[1:3])
print("buah[::-1]  :", buah[::-1])

# Indeks di luar jangkauan memicu IndexError
# buah[10]

# =========================================================
# 3. Mengubah Isi List
# =========================================================
judul("3. Mengubah Isi List")

buah = ["Apel", "Anggur", "Semangka"]

buah[1] = "Jeruk"
print("setelah ganti [1] :", buah)

buah[0:2] = ["Nanas", "Pisang"]
print("setelah ganti slice:", buah)

# =========================================================
# 4. Menambah Item
# =========================================================
judul("4. Menambah Item")

buah = ["Apel"]

buah.append("Anggur")
print("append      :", buah)

buah.insert(1, "Nanas")
print("insert(1)   :", buah)

buah.extend(["Semangka", "Mangga"])
print("extend      :", buah)

print("buah + [x]  :", buah + ["Jeruk"])

# Beda append dan extend
a = [1]
a.append([2, 3])
print("append list :", a)      # [1, [2, 3]]

b = [1]
b.extend([2, 3])
print("extend list :", b)      # [1, 2, 3]

# =========================================================
# 5. Menghapus Item
# =========================================================
judul("5. Menghapus Item")

buah = ["Apel", "Anggur", "Semangka"]

buah.remove("Anggur")
print("remove      :", buah)

terakhir = buah.pop()
print("pop         :", terakhir, "| sisa:", buah)

buah = ["Apel", "Anggur", "Semangka"]
print("pop(0)      :", buah.pop(0), "| sisa:", buah)

del buah[0]
print("del buah[0] :", buah)

buah.clear()
print("clear       :", buah)

# remove() nilai yang tidak ada memicu ValueError
# buah.remove("Jeruk")

# =========================================================
# 6. Mencari dan Menghitung
# =========================================================
judul("6. Mencari dan Menghitung")

angka = [1, 2, 2, 3, 2]

print("index(2)    :", angka.index(2))
print("count(2)    :", angka.count(2))
print("3 in angka  :", 3 in angka)
print("9 in angka  :", 9 in angka)

# index() memicu ValueError kalau tidak ada
# angka.index(9)

# =========================================================
# 7. Mengurutkan dan Membalik
# =========================================================
judul("7. Mengurutkan dan Membalik")

angka = [3, 1, 4, 2]

angka.sort()
print("sort()            :", angka)

angka.sort(reverse=True)
print("sort(reverse=True):", angka)

angka.reverse()
print("reverse()         :", angka)

asli = [3, 1, 2]
print("sorted()          :", sorted(asli), "| asli:", asli)
print("list(reversed())  :", list(reversed(asli)))

# Tipe berbeda tidak bisa diurutkan
# [1, "dua"].sort()

# =========================================================
# 8. Menyalin List
# =========================================================
judul("8. Menyalin List")

a = [1, 2, 3]
b = a           # objek yang sama
c = a.copy()    # salinan baru
d = a[:]        # salinan baru juga

b.append(4)
print("a setelah b.append :", a)
print("b                  :", b)

c.append(9)
d.append(7)
print("a                  :", a)
print("c                  :", c)
print("d                  :", d)

# Shallow copy: list di dalam list masih dipakai bersama
dalam = [[1, 2], [3, 4]]
salinan = dalam.copy()
salinan[0][0] = 99
print("dalam setelah ubah salinan :", dalam)

# =========================================================
# 9. Operator pada List
# =========================================================
judul("9. Operator pada List")

print("[1, 2] + [3, 4]  :", [1, 2] + [3, 4])
print('["x"] * 3        :', ["x"] * 3)

salah = [[0] * 2] * 2
salah[0][0] = 9
print("[[0]*2]*2        :", salah)    # baris saling terkait

benar = [[0] * 2 for _ in range(2)]
benar[0][0] = 9
print("comprehension    :", benar)    # baris terpisah

# =========================================================
# 10. Mengulang List
# =========================================================
judul("10. Mengulang List")

buah = ["Apel", "Anggur"]

for item in buah:
    print(item)

for i, item in enumerate(buah, start=1):
    print(i, item)

# =========================================================
# 11. List Comprehension
# =========================================================
judul("11. List Comprehension")

angka = [1, 2, 3, 4, 5]

print("kali 2      :", [n * 2 for n in angka])
print("genap       :", [n for n in angka if n % 2 == 0])
print("kuadrat     :", [n ** 2 for n in angka])

# =========================================================
# 12. Contoh Nyata: Daftar Nilai
# =========================================================
judul("12. Contoh Nyata: Daftar Nilai")

nilai = [85, 90, 70, 95, 60]

print("nilai     :", nilai)
print("jumlah    :", len(nilai))
print("total     :", sum(nilai))
print("rata-rata :", sum(nilai) / len(nilai))
print("tertinggi :", max(nilai))
print("terendah  :", min(nilai))

lulus = [n for n in nilai if n >= 75]
print("lulus     :", lulus)

nilai.sort(reverse=True)
print("urut turun:", nilai)

print("dua teratas:", nilai[:2])
