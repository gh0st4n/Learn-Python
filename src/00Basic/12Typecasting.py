"""
12Typecasting.py — contoh kode untuk catatan src/00Basic/12Typecasting.md

Mencakup: type casting implisit dan eksplisit, konversi ke int,
float, str, bool, list, tuple, set, dict, konversi dengan basis,
konversi gagal, dan pengecekan tipe.

Jalankan dengan:
    python3 src/00Basic/12Typecasting.py
"""


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Cek Tipe Data
# =========================================================
judul("1. Cek Tipe Data")

nilai = [42, 3.14, "halo", True, [1, 2], (1, 2), {1, 2}, {"a": 1}]

for item in nilai:
    print(f"{str(item):12} -> {type(item).__name__}")


# =========================================================
# 2. Type Casting Implisit
# =========================================================
judul("2. Type Casting Implisit")

a = 5        # int
b = 2.5      # float

hasil = a + b
print("5 + 2.5        :", hasil, type(hasil).__name__)
print("5 / 2          :", 5 / 2, type(5 / 2).__name__)
print("5 // 2         :", 5 // 2, type(5 // 2).__name__)
print("True + True    :", True + True, type(True + True).__name__)


# =========================================================
# 3. Konversi ke int()
# =========================================================
judul("3. Konversi ke int()")

print("int(3.9)       :", int(3.9))        # dibulatkan ke bawah
print("int(-3.9)      :", int(-3.9))       # ke arah nol
print('int("42")      :', int("42"))
print('int("  42  ")  :', int("  42  "))   # spasi diabaikan
print("int(True)      :", int(True))
print("int(False)     :", int(False))

# konversi dengan basis
print('int("101", 2)  :', int("101", 2))
print('int("17", 8)   :', int("17", 8))
print('int("ff", 16)  :', int("ff", 16))


# =========================================================
# 4. Konversi Gagal ke int()
# =========================================================
judul("4. Konversi Gagal ke int()")

gagal = ["3.5", "abc", "1,000", ""]

for teks in gagal:
    try:
        int(teks)
    except ValueError as e:
        print(f'int({teks!r}) -> ValueError: {e}')

# solusi untuk string desimal
print('int(float("3.5")) :', int(float("3.5")))


# =========================================================
# 5. Konversi ke float()
# =========================================================
judul("5. Konversi ke float()")

print('float("3.14")  :', float("3.14"))
print('float("10")    :', float("10"))
print('float("1e3")   :', float("1e3"))
print("float(7)       :", float(7))
print("float(True)    :", float(True))

print("0.1 + 0.2      :", 0.1 + 0.2)      # bukan 0.3 tepat
print("round(0.1+0.2, 2):", round(0.1 + 0.2, 2))


# =========================================================
# 6. Konversi ke str()
# =========================================================
judul("6. Konversi ke str()")

print("str(42)        :", str(42), type(str(42)).__name__)
print("str(3.14)      :", str(3.14))
print("str(True)      :", str(True))
print("str([1, 2])    :", str([1, 2]))
print("str(None)      :", str(None))

# gabung angka ke teks
umur = 20
print("umur: " + str(umur) + " tahun")
print(f"umur: {umur} tahun")


# =========================================================
# 7. Konversi ke bool()
# =========================================================
judul("7. Konversi ke bool()")

print("bool(1)        :", bool(1))
print("bool(0)        :", bool(0))
print("bool(-5)       :", bool(-5))
print("bool(0.0)      :", bool(0.0))
print('bool("")       :', bool(""))
print('bool("0")      :', bool("0"))       # string tidak kosong -> True
print("bool([])       :", bool([]))
print("bool([0])      :", bool([0]))
print("bool(None)     :", bool(None))

# nilai yang dianggap False
falsy = [0, 0.0, "", [], (), {}, set(), None, False]
print("semua falsy    :", all(not bool(x) for x in falsy))


# =========================================================
# 8. Konversi ke list(), tuple(), set()
# =========================================================
judul("8. Konversi ke list(), tuple(), set()")

teks = "halo"
print("list('halo')     :", list(teks))
print("tuple('halo')    :", tuple(teks))
print("set('halo')      :", sorted(set(teks)))

angka = [3, 1, 2, 1]
print("tuple(angka)     :", tuple(angka))
print("set(angka)       :", set(angka))
print("list(set(angka)) :", sorted(set(angka)))   # hapus duplikat

print("list(range(3))   :", list(range(3)))
print("list({'a': 1})   :", list({"a": 1}))       # hanya key


# =========================================================
# 9. Konversi ke dict()
# =========================================================
judul("9. Konversi ke dict()")

pasangan = [("a", 1), ("b", 2)]
print("dict(pasangan)   :", dict(pasangan))

print("dict(a=1, b=2)   :", dict(a=1, b=2))

# key dobel tidak error, nilai terakhir menang
print("key dobel        :", dict([("a", 1), ("a", 2)]))

try:
    dict([("a", 1), ("b", 2, 3)])
except ValueError as e:
    print("pasangan > 2     -> ValueError:", e)


# =========================================================
# 10. Bilangan dan Karakter
# =========================================================
judul("10. Karakter dan Kode Angka")

print("ord('A')         :", ord("A"))
print("chr(65)          :", chr(65))
print("ord('a') - ord('A'):", ord("a") - ord("A"))


# =========================================================
# 11. isinstance() dan type()
# =========================================================
judul("11. isinstance() dan type()")

print("type(5) is int       :", type(5) is int)
print("isinstance(5, int)   :", isinstance(5, int))
print("isinstance(True, int):", isinstance(True, int))   # bool turunan int
print("isinstance(3.0, int) :", isinstance(3.0, int))

angka = 10
teks = str(angka)
print("sebelum :", angka + 5)
print("sesudah :", teks + "5")
