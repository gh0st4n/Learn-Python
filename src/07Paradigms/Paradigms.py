"""
Paradigms.py — contoh kode untuk catatan src/07Paradigms/Paradigms.md

Membandingkan tiga paradigma pada masalah yang sama (hitung total
belanja dengan diskon):
1. Prosedural / imperatif
2. Fungsional
3. Berorientasi objek (OOP)
Lalu contoh menggabungkan ketiganya.

Jalankan dengan:
    python3 "src/07Paradigms/Paradigms.py"
"""

from functools import reduce


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


# Data yang dipakai semua contoh: (nama, harga, jumlah)
belanjaan = [
    ("apel", 10_000, 3),
    ("jeruk", 8_000, 2),
    ("mangga", 15_000, 1),
]


# =========================================================
# 1. Prosedural / imperatif: langkah demi langkah
# =========================================================
judul("1. Prosedural / Imperatif")

def total_prosedural(items, persen_diskon=0):
    """Langkah jelas: jumlahkan, hitung diskon, kembalikan total."""
    subtotal = 0
    for nama, harga, jumlah in items:
        subtotal += harga * jumlah          # state berubah tiap loop

    diskon = subtotal * persen_diskon / 100
    total = subtotal - diskon
    return total


print("subtotal 0%     :", total_prosedural(belanjaan))
print("dengan diskon 10%:", total_prosedural(belanjaan, 10))
print("ciri            : 'bagaimana' langkahnya, urutan perintah jelas")


# =========================================================
# 2. Fungsional: fungsi murni, tanpa state berubah
# =========================================================
judul("2. Fungsional")

def total_baris(item):
    """Fungsi murni: hasil hanya tergantung argumen."""
    _, harga, jumlah = item
    return harga * jumlah


def total_fungsional(items, persen_diskon=0):
    """Susun fungsi kecil: map -> sum -> hitung diskon."""
    subtotal = sum(map(total_baris, items))
    return reduce(lambda a, b: a + b, [subtotal, -(subtotal * persen_diskon / 100)])


print("subtotal 0%     :", total_fungsional(belanjaan))
print("dengan diskon 10%:", total_fungsional(belanjaan, 10))

# Data tidak berubah (immutable): tuple tetap seperti semula
print("data tetap      :", belanjaan)

# Fungsi murni mudah diuji: input sama -> output sama
print("total_baris     :", total_baris(("apel", 10_000, 3)))
print("total_baris     :", total_baris(("apel", 10_000, 3)))

# Higher-order function: fungsi menerima/mengembalikan fungsi
buat_diskon = lambda persen: lambda harga: harga * (100 - persen) / 100
diskon_10 = buat_diskon(10)
print("diskon_10(10000):", diskon_10(10_000))


# =========================================================
# 3. OOP: data dan perilaku dalam objek
# =========================================================
judul("3. Berorientasi Objek (OOP)")

class Barang:
    def __init__(self, nama, harga, jumlah):
        self.nama = nama
        self.harga = harga
        self.jumlah = jumlah

    @property
    def subtotal(self):
        """Hasil terhitung dari atribut objek."""
        return self.harga * self.jumlah

    def __str__(self):
        return f"{self.nama} x{self.jumlah} = {self.subtotal}"


class Keranjang:
    def __init__(self, persen_diskon=0):
        self._items = []
        self.persen_diskon = persen_diskon

    def tambah(self, barang):
        self._items.append(barang)
        return self

    @property
    def subtotal(self):
        return sum(b.subtotal for b in self._items)

    @property
    def total(self):
        return self.subtotal * (100 - self.persen_diskon) / 100

    def __str__(self):
        isi = "; ".join(str(b) for b in self._items)
        return f"{isi} -> total {self.total}"


keranjang = Keranjang(persen_diskon=10)
for nama, harga, jumlah in belanjaan:
    keranjang.tambah(Barang(nama, harga, jumlah))

print("isi keranjang   :", keranjang)
print("ciri            : data (Barang) dan aturan (Keranjang) menyatu")


# =========================================================
# 4. Masalah sama, tiga gaya
# =========================================================
judul("4. Masalah Sama, Tiga Gaya")

print("prosedural      :", total_prosedural(belanjaan, 10))
print("fungsional      :", total_fungsional(belanjaan, 10))
print("OOP             :", keranjang.total)
print("semua sama?     :",
      total_prosedural(belanjaan, 10)
      == total_fungsional(belanjaan, 10)
      == keranjang.total)


# =========================================================
# 5. Menggabungkan paradigma
# =========================================================
judul("5. Menggabungkan Paradigma")

# OOP untuk struktur data, fungsional untuk olah data,
# prosedural untuk alur program.
class Toko:
    def __init__(self):
        self.barang = []

    def tambah(self, nama, harga, jumlah):
        self.barang.append({"nama": nama, "harga": harga, "jumlah": jumlah})
        return self

    def laporan(self, persen_diskon=0):
        # fungsional: ambil subtotal dari tiap dict
        subtotal = sum(
            item["harga"] * item["jumlah"]
            for item in self.barang
        )
        # fungsional: daftar nama barang mahal
        mahal = [item["nama"] for item in self.barang if item["harga"] >= 10_000]
        # prosedural: urutan langkah laporan
        total = subtotal * (100 - persen_diskon) / 100
        return {
            "subtotal": subtotal,
            "total": total,
            "barang_mahal": mahal,
        }


toko = Toko()
for nama, harga, jumlah in belanjaan:
    toko.tambah(nama, harga, jumlah)

print("laporan         :", toko.laporan(10))


# =========================================================
# 6. Perbandingan singkat
# =========================================================
judul("6. Perbandingan Singkat")

print("prosedural : fokus 'bagaimana', memakai loop dan state")
print("fungsional : fokus fungsi murni, sedikit state, mudah diuji")
print("OOP        : fokus objek yang punya data dan perilaku")
print("Python     : mendukung ketiganya, pilih sesuai masalah")
