"""
10sets.py — contoh kode untuk catatan src/00Basic/10sets.md

Mencakup: membuat set, sifat unik dan tidak berurutan, metode
tambah/hapus, operasi himpunan (union, intersection, difference,
symmetric difference), subset/superset, frozenset, dan set
comprehension.

Jalankan dengan:
    python3 src/00Basic/10sets.py
"""


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Membuat Set
# =========================================================
judul("1. Membuat Set")

buah = {"apel", "jeruk", "mangga"}
angka = set([1, 2, 3, 3, 2, 1])
kosong = set()

print("buah     :", buah)
print("angka    :", angka)
print("kosong   :", kosong, type(kosong))
print("set()    : harus pakai set(), bukan {} (itu dict)")

# dari string -> karakter unik
print("set('halo'):", set("halo"))


# =========================================================
# 2. Data Duplikat Otomatis Hilang
# =========================================================
judul("2. Data Duplikat Hilang")

daftar = ["apel", "jeruk", "apel", "mangga", "jeruk"]

print("list        :", daftar)
print("set(list)   :", set(daftar))
print("jumlah list :", len(daftar))
print("jumlah set  :", len(set(daftar)))


# =========================================================
# 3. Tidak Berurutan (Tidak Ada Indeks)
# =========================================================
judul("3. Tidak Ada Indeks")

try:
    print(buah[0])
except TypeError as e:
    print("buah[0] -> TypeError")
    print("pesan:", e)

print("urutan cetak bisa berbeda tiap jalan.")
print("untuk urutan pasti, pakai sorted():", sorted(buah))


# =========================================================
# 4. Menambah Data
# =========================================================
judul("4. Menambah Data")

warna = {"merah", "biru"}

warna.add("hijau")
print("add('hijau')        :", sorted(warna))

warna.update(["kuning", "merah"])
print("update([...])       :", sorted(warna))   # 'merah' tidak dobel


# =========================================================
# 5. Menghapus Data
# =========================================================
judul("5. Menghapus Data")

angka = {1, 2, 3, 4, 5}

angka.remove(2)
print("remove(2)   :", sorted(angka))

angka.discard(99)                          # tidak error walau tidak ada
print("discard(99) :", sorted(angka))

try:
    angka.remove(99)
except KeyError as e:
    print("remove(99)  -> KeyError:", e)

hilang = angka.pop()                       # ambil sembarang item
print("pop()       :", hilang, "->", sorted(angka))

angka.clear()
print("clear()     :", angka)


# =========================================================
# 6. Keanggotaan (in)
# =========================================================
judul("6. Keanggotaan")

huruf = set("python")

print("huruf          :", sorted(huruf))
print("'p' in huruf   :", "p" in huruf)
print("'z' in huruf   :", "z" in huruf)
print("'z' not in huruf:", "z" not in huruf)


# =========================================================
# 7. Union (Gabungan)
# =========================================================
judul("7. Union")

a = {1, 2, 3}
b = {3, 4, 5}

print("a           :", a)
print("b           :", b)
print("a | b       :", a | b)
print("a.union(b)  :", a.union(b))

# union tidak mengubah a maupun b
print("a tetap     :", a)


# =========================================================
# 8. Intersection (Irisan)
# =========================================================
judul("8. Intersection")

print("a & b               :", a & b)
print("a.intersection(b)   :", a.intersection(b))


# =========================================================
# 9. Difference (Selisih)
# =========================================================
judul("9. Difference")

print("a - b               :", a - b)   # ada di a, tidak di b
print("b - a               :", b - a)   # ada di b, tidak di a
print("a.difference(b)     :", a.difference(b))


# =========================================================
# 10. Symmetric Difference
# =========================================================
judul("10. Symmetric Difference")

print("a ^ b                          :", a ^ b)
print("a.symmetric_difference(b)      :", a.symmetric_difference(b))
print("sama dengan (a | b) - (a & b)  :", (a | b) - (a & b))


# =========================================================
# 11. Update In-Place
# =========================================================
judul("11. Update In-Place")

x = {1, 2, 3}

x |= {4}
print("x |= {4}        :", sorted(x))

x &= {2, 3, 4}
print("x &= {2, 3, 4}  :", sorted(x))

x -= {2}
print("x -= {2}        :", sorted(x))

x ^= {3, 5}
print("x ^= {3, 5}     :", sorted(x))


# =========================================================
# 12. Subset dan Superset
# =========================================================
judul("12. Subset dan Superset")

kecil = {1, 2}
besar = {1, 2, 3, 4}

print("kecil <= besar            :", kecil <= besar)
print("kecil.issubset(besar)     :", kecil.issubset(besar))
print("besar >= kecil            :", besar >= kecil)
print("besar.issuperset(kecil)   :", besar.issuperset(kecil))

print("subset sejati (<)         :", kecil < besar)
print("sama dengan diri sendiri  :", kecil <= kecil, kecil < kecil)

print("isdisjoint({7, 8})        :", kecil.isdisjoint({7, 8}))


# =========================================================
# 13. Data yang Tidak Bisa Jadi Anggota
# =========================================================
judul("13. Data Tidak Hashable")

try:
    salah = {[1, 2], [3, 4]}
except TypeError as e:
    print("set berisi list -> TypeError")
    print("pesan:", e)

print("pakai tuple sebagai ganti:", {(1, 2), (3, 4)})


# =========================================================
# 14. frozenset (Set Immutable)
# =========================================================
judul("14. frozenset")

beku = frozenset([1, 2, 3])
print("beku          :", beku)
print("tipe          :", type(beku).__name__)

try:
    beku.add(4)
except AttributeError as e:
    print("beku.add(4) -> AttributeError")
    print("pesan:", e)

# frozenset bisa jadi anggota set atau kunci dict
kumpulan = {frozenset({1, 2}), frozenset({3, 4})}
print("set berisi frozenset :", kumpulan)


# =========================================================
# 15. Set Comprehension
# =========================================================
judul("15. Set Comprehension")

kuadrat = {n ** 2 for n in range(1, 6)}
print("kuadrat 1..5     :", sorted(kuadrat))

genap = {n for n in range(10) if n % 2 == 0}
print("genap < 10       :", sorted(genap))

kata = "belajar python"
vokal = {huruf for huruf in kata if huruf in "aiueo"}
print("vokal unik       :", sorted(vokal))


# =========================================================
# 16. Studi Kasus: Hapus Duplikat dan Bandingkan Dua Daftar
# =========================================================
judul("16. Studi Kasus")

peserta_a = ["andi", "budi", "citra", "andi"]
peserta_b = ["budi", "dodi", "citra", "eka"]

set_a = set(peserta_a)
set_b = set(peserta_b)

print("peserta unik A        :", sorted(set_a))
print("ikut di kedua kelas   :", sorted(set_a & set_b))
print("hanya di A            :", sorted(set_a - set_b))
print("hanya di B            :", sorted(set_b - set_a))
print("semua peserta unik    :", sorted(set_a | set_b))
print("total peserta unik    :", len(set_a | set_b))
