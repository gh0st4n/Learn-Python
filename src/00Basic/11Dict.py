"""
11Dict.py — contoh kode untuk catatan src/00Basic/11Dict.md

Mencakup: membuat dictionary, akses item, menambah/mengubah,
menghapus, keys/values/items, looping, cek key, dict bersarang,
dict comprehension, menyalin, dan menggabungkan dict.

Jalankan dengan:
    python3 src/00Basic/11Dict.py
"""


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Membuat Dictionary
# =========================================================
judul("1. Membuat Dictionary")

mahasiswa = {
    "nama": "Andi",
    "umur": 20,
    "jurusan": "Informatika",
}
kosong = {}
dari_pasangan = dict(nama="Budi", umur=21)
dari_list = dict([("nama", "Citra"), ("umur", 22)])

print("mahasiswa    :", mahasiswa)
print("kosong       :", kosong, type(kosong))
print("dari_pasangan:", dari_pasangan)
print("dari_list    :", dari_list)
print("jumlah key   :", len(mahasiswa))


# =========================================================
# 2. Akses Item
# =========================================================
judul("2. Akses Item")

print("mahasiswa['nama']    :", mahasiswa["nama"])
print("mahasiswa['umur']    :", mahasiswa["umur"])

try:
    print(mahasiswa["alamat"])
except KeyError as e:
    print("mahasiswa['alamat']  -> KeyError:", e)


# =========================================================
# 3. get() — Akses Aman
# =========================================================
judul("3. Metode get()")

print("get('nama')          :", mahasiswa.get("nama"))
print("get('alamat')        :", mahasiswa.get("alamat"))
print("get('alamat', '-')   :", mahasiswa.get("alamat", "-"))
print("'alamat' in dict     :", "alamat" in mahasiswa)


# =========================================================
# 4. Menambah dan Mengubah Item
# =========================================================
judul("4. Menambah dan Mengubah")

nilai = {"matematika": 80}

nilai["fisika"] = 90              # key baru -> tambah
print("tambah fisika    :", nilai)

nilai["matematika"] = 85          # key lama -> ubah
print("ubah matematika  :", nilai)

nilai.setdefault("kimia", 70)     # tambah jika belum ada
nilai.setdefault("fisika", 0)     # tidak berubah
print("setdefault       :", nilai)


# =========================================================
# 5. Menghapus Item
# =========================================================
judul("5. Menghapus Item")

data = {"a": 1, "b": 2, "c": 3, "d": 4}
print("awal         :", data)

del data["a"]
print("del a        :", data)

hilang = data.pop("b")
print("pop('b')     :", hilang, "->", data)

nilai_pop = data.pop("z", "tidak ada")
print("pop('z', ...) :", nilai_pop, "->", data)

key, value = data.popitem()       # ambil pasangan terakhir
print("popitem()    :", (key, value), "->", data)

data.clear()
print("clear()      :", data)


# =========================================================
# 6. keys(), values(), items()
# =========================================================
judul("6. keys(), values(), items()")

buah = {"apel": 5000, "jeruk": 7000, "mangga": 10000}

print("keys()   :", list(buah.keys()))
print("values() :", list(buah.values()))
print("items()  :", list(buah.items()))

print("total    :", sum(buah.values()))


# =========================================================
# 7. Looping pada Dictionary
# =========================================================
judul("7. Looping")

print("-- loop key --")
for nama in buah:
    print(" ", nama)

print("-- loop key + value --")
for nama, harga in buah.items():
    print(f"  {nama:8} = {harga}")

print("-- enumerate --")
for nomor, (nama, harga) in enumerate(buah.items(), start=1):
    print(f"  {nomor}. {nama} -> {harga}")


# =========================================================
# 8. Cek Key
# =========================================================
judul("8. Cek Key")

print("'apel' in buah        :", "apel" in buah)
print("'durian' in buah      :", "durian" in buah)
print("'durian' not in buah  :", "durian" not in buah)

# cek value harus lewat values()
print("5000 in values()      :", 5000 in buah.values())


# =========================================================
# 9. Dictionary Bersarang
# =========================================================
judul("9. Dictionary Bersarang")

sekolah = {
    "kelas_10": {"jumlah": 30, "wali": "Bu Ani"},
    "kelas_11": {"jumlah": 28, "wali": "Pak Budi"},
}

print("wali kelas 11 :", sekolah["kelas_11"]["wali"])
print("jumlah kelas 10:", sekolah["kelas_10"]["jumlah"])

sekolah["kelas_12"] = {"jumlah": 25, "wali": "Bu Citra"}
print("semua kelas   :", list(sekolah.keys()))


# =========================================================
# 10. Dict Comprehension
# =========================================================
judul("10. Dict Comprehension")

kuadrat = {n: n ** 2 for n in range(1, 6)}
print("kuadrat   :", kuadrat)

genap = {n: "genap" for n in range(6) if n % 2 == 0}
print("genap     :", genap)

# tukar key dan value
harga = {"apel": 5000, "jeruk": 7000}
kebalik = {v: k for k, v in harga.items()}
print("kebalik   :", kebalik)


# =========================================================
# 11. Menyalin Dictionary
# =========================================================
judul("11. Menyalin Dictionary")

asli = {"a": 1, "b": 2}
salinan = asli.copy()

salinan["c"] = 3
print("asli    :", asli)
print("salinan :", salinan)
print("sama?   :", asli == salinan)
print("objek sama? :", asli is salinan)


# =========================================================
# 12. Menggabungkan Dictionary
# =========================================================
judul("12. Menggabungkan Dictionary")

d1 = {"a": 1, "b": 2}
d2 = {"b": 20, "c": 3}

gabung = {**d1, **d2}             # d2 menimpa d1
print("{**d1, **d2} :", gabung)

union = d1 | d2                   # Python 3.9+
print("d1 | d2       :", union)

d1 |= d2                          # update in-place
print("d1 |= d2      :", d1)

d3 = {"a": 1, "b": 2}
d3.update({"c": 3})
print("update()      :", d3)


# =========================================================
# 13. fromkeys()
# =========================================================
judul("13. fromkeys()")

kunci = ["apel", "jeruk", "mangga"]
stok = dict.fromkeys(kunci, 0)
print("fromkeys      :", stok)

stok["apel"] = 10
print("isi apel      :", stok["apel"])


# =========================================================
# 14. Studi Kasus: Hitung Frekuensi Kata
# =========================================================
judul("14. Studi Kasus: Frekuensi Kata")

teks = "apel jeruk apel mangga jeruk apel"
hitung = {}

for kata in teks.split():
    hitung[kata] = hitung.get(kata, 0) + 1

print("teks   :", teks)
print("hitung :", hitung)

# urutkan dari yang paling sering
urut = sorted(hitung.items(), key=lambda item: item[1], reverse=True)
print("urut   :", urut)
