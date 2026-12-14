"""
05strings.py — contoh kode untuk catatan src/00Basic/05strings.md

Mencakup: membuat string, escape character, indexing, slicing,
concatenation, f-string, metode string, dan konversi.

Jalankan dengan:
    python3 src/00Basic/05strings.py
"""


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Membuat String
# =========================================================
judul("1. Membuat String")

satu = 'Halo'
dua = "Halo"
tiga = """Baris pertama
Baris kedua"""

print(satu, "|", dua)
print("satu == dua :", satu == dua)
print(tiga)

# Kutip berbeda supaya tidak perlu escape
print("It's mine")
print('Dia bilang "halo"')

# =========================================================
# 2. Escape Character dan Raw String
# =========================================================
judul("2. Escape Character")

print("Nama:\tBudi")
print("Baris 1\nBaris 2")
print("Lokasi: C:\\Users\\Budi")
print(r"C:\Users\Budi")          # raw string: \ dibaca apa adanya

# =========================================================
# 3. Panjang dan Pengindeksan
# =========================================================
judul("3. Panjang dan Pengindeksan")

teks = "Python"

print("teks       :", teks)
print("len(teks)  :", len(teks))
print("teks[0]    :", teks[0])
print("teks[-1]   :", teks[-1])

# Indeks di luar jangkauan memicu IndexError
# teks[10]

# =========================================================
# 4. Slicing (Memotong String)
# =========================================================
judul("4. Slicing")

print("teks[0:3]  :", teks[0:3])
print("teks[:3]   :", teks[:3])
print("teks[3:]   :", teks[3:])
print("teks[::2]  :", teks[::2])
print("teks[::-1] :", teks[::-1])
print("teks[0:100]:", teks[0:100])   # slicing aman, tidak error

# =========================================================
# 5. Menggabungkan dan Mengulang
# =========================================================
judul("5. Menggabungkan dan Mengulang")

depan = "Halo"
belakang = "Budi"

print(depan + " " + belakang)
print("-" * 20)

# `+` butuh string di kedua sisi
# "Umur: " + 20          # TypeError
print("Umur: " + str(20))
print(f"Umur: {20}")

# =========================================================
# 6. f-string (Format String)
# =========================================================
judul("6. f-string")

nama = "Budi"
umur = 20
harga = 12500.5

print(f"Nama saya {nama}, umur {umur} tahun.")
print(f"{harga:.2f}")
print(f"{harga:,.2f}")
print(f"{nama:>10}|")
print(f"{nama:<10}|")
print(f"{3.14159:.3f}")
print(f"{255:x}")
print(f"{0.75:.0%}")

# =========================================================
# 7. Metode String: Ubah Huruf
# =========================================================
judul("7. Metode String: Ubah Huruf")

print("halo".upper())
print("HALO".lower())
print("budi santoso".title())
print("halo dunia".capitalize())
print("HaLO".swapcase())

# =========================================================
# 8. Metode String: Memeriksa Isi
# =========================================================
judul("8. Metode String: Memeriksa Isi")

print('"Python".startswith("Py") :', "Python".startswith("Py"))
print('"file.py".endswith(".py") :', "file.py".endswith(".py"))
print('"12345".isdigit()         :', "12345".isdigit())
print('"abc".isalpha()           :', "abc".isalpha())
print('"abc12".isalnum()         :', "abc12".isalnum())

# =========================================================
# 9. Metode String: Bersihkan Spasi
# =========================================================
judul("9. Metode String: Bersihkan Spasi")

kotor = "  Halo Budi  "

print("asal       :", repr(kotor))
print("strip()    :", repr(kotor.strip()))
print("lstrip()   :", repr(kotor.lstrip()))
print("rstrip()   :", repr(kotor.rstrip()))
print("strip('x') :", repr("xxHaloxx".strip("x")))

# =========================================================
# 10. Metode String: Cari dan Ganti
# =========================================================
judul("10. Metode String: Cari dan Ganti")

kata = "banana"

print("kata              :", kata)
print('find("an")        :', kata.find("an"))
print('find("xyz")       :', kata.find("xyz"))
print('count("an")       :', kata.count("an"))
print('replace("a", "o") :', kata.replace("a", "o"))
print('"nan" in kata     :', "nan" in kata)
print('replace(..., 2)   :', "aaaa".replace("a", "b", 2))

# index() memicu ValueError kalau tidak ditemukan
# kata.index("xyz")

# =========================================================
# 11. Metode String: Split dan Join
# =========================================================
judul("11. Metode String: Split dan Join")

data = "apel,anggur,semangka"

print("data              :", data)
print('split(",")        :', data.split(","))
print("'a b  c'.split()  :", "a b  c".split())

buah = ["apel", "anggur", "semangka"]
print('", ".join(buah)   :', ", ".join(buah))
print('"-".join("ABC")   :', "-".join("ABC"))

# join() butuh list berisi string
# ", ".join([1, 2])   # TypeError
print(", ".join(map(str, [1, 2])))

# =========================================================
# 12. Metode String: Menyusun Teks
# =========================================================
judul("12. Metode String: Menyusun Teks")

print("Judul".center(20, "="))
print("42".zfill(5))
print("{} dan {}".format("apel", "anggur"))

# =========================================================
# 13. Iterasi Karakter
# =========================================================
judul("13. Iterasi Karakter")

for huruf in "ABC":
    print(huruf)

for i, huruf in enumerate("ABC", start=1):
    print(i, huruf)

# =========================================================
# 14. Membandingkan String
# =========================================================
judul("14. Membandingkan String")

print('"apel" == "apel"  :', "apel" == "apel")
print('"apel" == "Apel"  :', "apel" == "Apel")
print('"apel" < "jeruk"  :', "apel" < "jeruk")
print('lower() == lower() :', "apel".lower() == "APEL".lower())

# =========================================================
# 15. Konversi ke dan dari String
# =========================================================
judul("15. Konversi")

print('int("123") + 1  :', int("123") + 1)
print('str(123) + "4"  :', str(123) + "4")
print('float("3.5")    :', float("3.5"))
print('list("abc")     :', list("abc"))
print('ord("A")        :', ord("A"))
print('chr(65)         :', chr(65))

# int("abc")   # ValueError

# =========================================================
# 16. String Bersifat Immutable
# =========================================================
judul("16. String Immutable")

asli = "halo"

# asli[0] = "H"    # TypeError: 'str' object does not support item assignment

baru = "H" + asli[1:]
print("asli :", asli)     # tidak berubah
print("baru :", baru)

# replace() juga tidak mengubah variabel asli
asli.replace("h", "H")
print("setelah replace tanpa simpan :", asli)
asli = asli.replace("h", "H")
print("setelah replace dan simpan   :", asli)
