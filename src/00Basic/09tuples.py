"""
09tuples.py — contoh kode untuk catatan src/00Basic/09tuples.md

Mencakup: membuat tuple, indeks, slicing, sifat immutable,
metode tuple, unpacking, tuple di fungsi, dan kunci dict.

Jalankan dengan:
    python3 src/00Basic/09tuples.py
"""


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Membuat Tuple
# =========================================================
judul("1. Membuat Tuple")

angka = (10, 20, 30)
tanpa_kurung = 10, 20, 30
satu_item = (10,)
kosong = ()

print("angka        :", angka)
print("tanpa_kurung :", tanpa_kurung)
print("satu_item    :", satu_item)
print("kosong       :", kosong)

print("type(angka)      :", type(angka))
print("type((10))       :", type((10)))       # int, bukan tuple
print("type((10,))      :", type((10,)))      # tuple
print("type(10, 20)     :", type((10, 20)))

print("tuple('abc')     :", tuple("abc"))
print("tuple(range(3))  :", tuple(range(3)))

# =========================================================
# 2. Panjang, Indeks, Slicing
# =========================================================
judul("2. Panjang, Indeks, Slicing")

buah = ("Apel", "Anggur", "Semangka", "Mangga")

print("len(buah)  :", len(buah))
print("buah[0]    :", buah[0])
print("buah[-1]   :", buah[-1])
print("buah[1:3]  :", buah[1:3])
print("buah[::-1] :", buah[::-1])

# Indeks di luar jangkauan memicu IndexError
# buah[10]

# =========================================================
# 3. Tuple Tidak Bisa Diubah
# =========================================================
judul("3. Tuple Immutable")

buah = ("Apel", "Anggur")

# buah[0] = "Nanas"
# TypeError: 'tuple' object does not support item assignment

# buah.append("Mangga")
# AttributeError: 'tuple' object has no attribute 'append'

# Ubah lewat list, lalu kembali ke tuple
data = (1, 2, 3)
sementara = list(data)
sementara.append(4)
data = tuple(sementara)

print("setelah list -> tuple :", data)

# =========================================================
# 4. Metode Tuple
# =========================================================
judul("4. Metode Tuple")

angka = (1, 2, 2, 3, 2)

print("count(2) :", angka.count(2))
print("index(3) :", angka.index(3))
print("2 in     :", 2 in angka)
print("9 in     :", 9 in angka)

# Hanya ada dua metode
print("metode   :", [m for m in dir(angka) if not m.startswith("_")])

# =========================================================
# 5. Unpacking
# =========================================================
judul("5. Unpacking")

koordinat = (10, 20)
x, y = koordinat
print("x, y :", x, y)

awal, *tengah, akhir = (1, 2, 3, 4, 5)
print("awal   :", awal)
print("tengah :", tengah)
print("akhir  :", akhir)

# Jumlah variabel harus sama
# a, b = (1, 2, 3)
# ValueError: too many values to unpack

# =========================================================
# 6. Tukar Nilai
# =========================================================
judul("6. Tukar Nilai")

a = 1
b = 2
print("sebelum :", a, b)

a, b = b, a
print("sesudah :", a, b)

# =========================================================
# 7. Operator pada Tuple
# =========================================================
judul("7. Operator pada Tuple")

print("(1,2) + (3,4) :", (1, 2) + (3, 4))
print("('x',) * 3    :", ("x",) * 3)
print("2 in (1,2)    :", 2 in (1, 2))

# =========================================================
# 8. Tuple di dalam Fungsi
# =========================================================
judul("8. Tuple di dalam Fungsi")


def bagi(a, b):
    """Kembalikan hasil bagi bulat dan sisa."""
    return a // b, a % b


print("bagi(7, 2)   :", bagi(7, 2))
print("type hasil   :", type(bagi(7, 2)))

bagi_bulat, sisa = bagi(7, 2)
print("unpacking    :", bagi_bulat, sisa)


def jumlahkan(*angka):
    """*args berupa tuple."""
    print("type(angka)  :", type(angka))
    return sum(angka)


print("jumlahkan    :", jumlahkan(1, 2, 3))

# =========================================================
# 9. Tuple sebagai Kunci Dictionary
# =========================================================
judul("9. Tuple sebagai Kunci Dict")

jarak = {}
jarak[(0, 0)] = "titik asal"
jarak[(1, 2)] = "titik A"

print("jarak        :", jarak)
print("jarak[(1,2)] :", jarak[(1, 2)])

# Kunci harus hashable
# jarak[([1, 2], 3)] = "x"
# TypeError: unhashable type: 'list'

# =========================================================
# 10. Tuple Bersarang
# =========================================================
judul("10. Tuple Bersarang")

data = (1, [2, 3])

# data[0] = 9
# TypeError: 'tuple' object does not support item assignment

data[1].append(4)      # list di dalam tuple masih mutable
print("setelah append :", data)

nested = ((1, 2), (3, 4))
print("nested         :", nested)
print("nested[1][0]   :", nested[1][0])

# =========================================================
# 11. Perbandingan Tuple dan List
# =========================================================
judul("11. Tuple dan List")


def proses(data):
    """Tuple dan list sama-sama bisa diulang."""
    for item in data:
        print(item)


proses((1, 2, 3))
proses([4, 5])

print("tuple ke list :", list((1, 2, 3)))
print("list ke tuple :", tuple([1, 2, 3]))

# =========================================================
# 12. Contoh Nyata: Data Tetap
# =========================================================
judul("12. Contoh Nyata: Data Tetap")

WARNA = ("merah", "hijau", "biru")
TITIK = (10, 20)

print("WARNA       :", WARNA)
print("WARNA[1]    :", WARNA[1])
print("TITIK       :", TITIK)

# Warna sebagai kunci pasangan
pasangan = {("merah", "hijau"): "kuning"}
print("pasangan    :", pasangan[("merah", "hijau")])

# Fungsi mengembalikan statistik sebagai tuple
def statistik(angka):
    """Kembalikan min, max, dan rata-rata."""
    return min(angka), max(angka), sum(angka) / len(angka)


nilai = [85, 90, 70]
terendah, tertinggi, rata = statistik(nilai)
print(f"nilai {nilai} -> min={terendah}, max={tertinggi}, rata={rata:.2f}")
