"""
15comments.py — contoh kode untuk catatan src/00Basic/15comments.md

Mencakup: komentar satu baris, komentar inline, komentar blok,
komentar untuk menonaktifkan kode, docstring, __doc__, help(),
dan penanda TODO/FIXME.

Jalankan dengan:
    python3 src/00Basic/15comments.py
"""


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Komentar Satu Baris
# =========================================================
judul("1. Komentar Satu Baris")

# Komentar dimulai dengan tanda pagar.
# Python mengabaikan semua teks setelah #.
print("baris ini tercetak")  # komentar di sini tidak mengubah output

# Komentar boleh berisi kode yang mirip perintah:
# print("baris ini tidak dijalankan")

panjang = len("# bukan komentar")  # # di dalam string bukan komentar
print("panjang string :", panjang)


# =========================================================
# 2. Komentar Inline
# =========================================================
judul("2. Komentar Inline")

sisi = 4        # satuan: cm
luas = sisi ** 2
print("luas persegi   :", luas, "cm2")

# Spasi dua sebelum # membuat kode lebih mudah dibaca.
harga = 50000   # rupiah
pajak = 0.11    # PPN 11%
print("total          :", int(harga * (1 + pajak)))


# =========================================================
# 3. Komentar Blok
# =========================================================
judul("3. Komentar Blok")

# Komentar blok dipakai untuk menjelaskan beberapa baris kode.
# Setiap baris tetap diawali tanda pagar.
# Tidak ada komentar blok khusus di Python.
#
# Alur perhitungan di bawah:
# 1. ambil harga dasar
# 2. kurangi diskon
# 3. tambahkan pajak
harga_dasar = 100000
diskon = 0.1
harga_akhir = harga_dasar * (1 - diskon) * 1.11
print("harga akhir    :", round(harga_akhir, 2))


# =========================================================
# 4. Menonaktifkan Kode
# =========================================================
judul("4. Menonaktifkan Kode")

nilai = 10
# nilai = 20            # versi lama, disimpan sementara
print("nilai          :", nilai)

"""
Tiga tanda kutip TIDAK dipakai sebagai komentar.
Ini string biasa yang tidak disimpan ke variabel,
jadi Python tetap membuatnya lalu membuangnya.
Pakai # untuk komentar.
"""

print("string tanpa variabel di atas tidak dicetak")


# =========================================================
# 5. Docstring Fungsi
# =========================================================
judul("5. Docstring Fungsi")


def hitung_diskon(harga, persen):
    """Hitung harga setelah diskon.

    Parameter:
        harga (int | float): harga awal.
        persen (int | float): besar diskon dalam persen.

    Return:
        float: harga setelah diskon.
    """
    return harga * (1 - persen / 100)


print("hitung_diskon(100000, 10) :", hitung_diskon(100000, 10))
print("__doc__ baris 1           :", hitung_diskon.__doc__.splitlines()[0])


# =========================================================
# 6. Docstring Satu Baris
# =========================================================
judul("6. Docstring Satu Baris")


def kuadrat(n):
    """Kembalikan n pangkat dua."""
    return n * n


print("kuadrat(7)     :", kuadrat(7))
print("docstring      :", kuadrat.__doc__)


# =========================================================
# 7. Docstring Kelas dan Modul
# =========================================================
judul("7. Docstring Kelas dan Modul")


class Rekening:
    """Rekening bank sederhana.

    Atribut:
        pemilik (str): nama pemilik rekening.
        saldo (int): saldo saat ini.
    """

    def __init__(self, pemilik, saldo=0):
        """Buat rekening baru dengan saldo awal."""
        self.pemilik = pemilik
        self.saldo = saldo

    def setor(self, jumlah):
        """Tambah saldo sebanyak jumlah."""
        self.saldo += jumlah
        return self.saldo


rek = Rekening("Andi", 50000)
print("pemilik        :", rek.pemilik)
print("setor(25000)   :", rek.setor(25000))
print("docstring kelas:", Rekening.__doc__.splitlines()[0])
print("docstring setor:", Rekening.setor.__doc__)
print("docstring modul:", __doc__.strip().splitlines()[0])


# =========================================================
# 8. help()
# =========================================================
judul("8. help()")

# help() mencetak docstring secara rapi.
help(kuadrat)


# =========================================================
# 9. Penanda TODO dan FIXME
# =========================================================
judul("9. Penanda TODO dan FIXME")


def kirim_email(alamat):
    # TODO: tambahkan validasi format email
    # FIXME: belum menangani alamat kosong
    # NOTE: fungsi ini masih tiruan
    return f"email dikirim ke {alamat}"


print(kirim_email("andi@example.com"))
print("cari penanda   : grep -rn 'TODO' src/")


# =========================================================
# 10. Komentar yang Buruk vs Baik
# =========================================================
judul("10. Komentar yang Buruk vs Baik")

# Buruk: mengulang kode.
x = x_awal = 5  # set x menjadi 5

# Baik: menjelaskan alasan.
y = x_awal * 60  # ubah menit ke detik

print("x              :", x)
print("y (detik)      :", y)

# Buruk: komentar sudah tidak sesuai kode.
# hapus data lama
data = [1, 2, 3] * 2      # sebenarnya menggandakan data
print("data           :", data)


# =========================================================
# 11. Komentar untuk Tipe Data
# =========================================================
judul("11. Komentar untuk Tipe Data")

# Cara lama: tulis tipe di komentar.
def tambah_lama(a, b):
    # type: (int, int) -> int
    return a + b


# Cara sekarang: pakai type hint, bukan komentar.
def tambah_baru(a: int, b: int) -> int:
    return a + b


print("tambah_lama(2, 3) :", tambah_lama(2, 3))
print("tambah_baru(2, 3) :", tambah_baru(2, 3))
print("anotasi           :", tambah_baru.__annotations__)


# =========================================================
# 12. Komentar Khusus di Awal File
# =========================================================
judul("12. Komentar Khusus di Awal File")

# Baris pertama file bisa berisi shebang, untuk skrip Linux/macOS:
#   #!/usr/bin/env python3
#
# Baris kedua bisa berisi encoding, walau Python 3 default-nya UTF-8:
#   # -*- coding: utf-8 -*-
#
# File ini tidak memakainya karena dijalankan dengan: python3 namafile.py
print("shebang dipakai untuk skrip yang dieksekusi langsung")


# =========================================================
# 13. Cek Docstring dengan Bantuan Modul
# =========================================================
judul("13. Cek Docstring")

import inspect

print("fungsi         :", inspect.getdoc(kuadrat))
print("ada docstring  :", inspect.getdoc(hitung_diskon) is not None)
print("jumlah baris   :", len(inspect.getdoc(hitung_diskon).splitlines()))

# Komentar tepat di atas def bisa dibaca modul inspect.
def fungsi_berkomentar():
    """Fungsi dengan komentar di atasnya."""
    return "ok"


print("komentar kode  :", inspect.getcomments(fungsi_berkomentar))


# =========================================================
# 14. Ringkasan Aturan
# =========================================================
judul("14. Ringkasan Aturan")

aturan = [
    "Komentar menjelaskan MENGAPA, bukan APA.",
    "Docstring menjelaskan fungsi, parameter, dan return.",
    "Pakai # untuk komentar, bukan string tiga kutip.",
    "Jangan tinggalkan kode mati tanpa alasan.",
    "Perbarui komentar saat kode berubah.",
    "Pakai bahasa yang sama dengan tim.",
]

for nomor, isi in enumerate(aturan, start=1):
    print(f"{nomor}. {isi}")
