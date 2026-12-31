"""
Classes.py — contoh kode untuk catatan src/02OOP/Classes/Classes.md

Mencakup: class pertama, __init__ dan self, atribut instance vs
class, method, validasi, __str__/__repr__, __eq__, jebakan atribut
class yang mutable, dan dataclass.

Jalankan dengan:
    python3 "src/02OOP/Classes/Classes.py"
"""

from dataclasses import dataclass, field


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Class pertama: cetakan, object: hasilnya
# =========================================================
judul("1. Class Pertama")

class Siswa:
    """Cetakan data siswa."""

    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def info(self):
        return f"{self.nama}: {self.nilai}"


andi = Siswa("Andi", 80)
budi = Siswa("Budi", 95)

print("tipe andi       :", type(andi).__name__)
print("andi.info()     :", andi.info())
print("budi.info()     :", budi.info())
print("object berbeda? :", andi is not budi)
print("nama andi       :", andi.nama)
print("nilai budi      :", budi.nilai)


# =========================================================
# 2. __init__ dan self
# =========================================================
judul("2. __init__ dan self")

class Buku:
    def __init__(self, judul, halaman=0):
        self.judul = judul
        self.halaman = halaman


b1 = Buku("Belajar Python", 200)
b2 = Buku("Data Structures")          # halaman pakai default 0

print("b1              :", b1.judul, b1.halaman)
print("b2              :", b2.judul, b2.halaman)

b1.halaman = 250                      # ubah atribut objek
print("b1 halaman baru :", b1.halaman)
print("b2 tetap        :", b2.halaman)


# =========================================================
# 3. Atribut instance vs atribut class
# =========================================================
judul("3. Atribut Instance vs Class")

class SiswaSekolah:
    sekolah = "SMA Nusantara"        # atribut class, sama untuk semua

    def __init__(self, nama):
        self.nama = nama             # atribut instance, berbeda tiap objek


a = SiswaSekolah("Andi")
b = SiswaSekolah("Budi")

print("a.sekolah       :", a.sekolah)
print("b.sekolah       :", b.sekolah)

# Mengubah lewat objek -> membuat atribut instance baru, class tidak berubah
a.sekolah = "SMA Harapan"
print("a.sekolah baru  :", a.sekolah)
print("b.sekolah tetap :", b.sekolah)
print("class sekolah   :", SiswaSekolah.sekolah)

# Mengubah lewat class -> semua objek yang belum punya atribut sendiri ikut berubah
SiswaSekolah.sekolah = "SMA Baru"
print("b.sekolah baru  :", b.sekolah)
print("a.sekolah tetap :", a.sekolah)


# =========================================================
# 4. Method: fungsi di dalam class
# =========================================================
judul("4. Method")

class Dompet:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def isi(self, jumlah):
        """Tambah saldo."""
        self.saldo += jumlah

    def ambil(self, jumlah):
        """Ambil uang. Gagal jika saldo kurang."""
        if jumlah > self.saldo:
            raise ValueError("saldo tidak cukup")
        self.saldo -= jumlah

    def info(self):
        return f"saldo = {self.saldo}"


dompet = Dompet()
dompet.isi(50_000)
print("setelah isi     :", dompet.info())

dompet.ambil(20_000)
print("setelah ambil   :", dompet.info())

try:
    dompet.ambil(100_000)
except ValueError as e:
    print("error           :", e)


# =========================================================
# 5. Validasi di __init__
# =========================================================
judul("5. Validasi di __init__")

class Nilai:
    def __init__(self, nama, skor):
        if not 0 <= skor <= 100:
            raise ValueError(f"skor {skor} di luar 0..100")
        self.nama = nama
        self.skor = skor

    def predikat(self):
        if self.skor >= 90:
            return "A"
        if self.skor >= 75:
            return "B"
        if self.skor >= 60:
            return "C"
        return "D"


n = Nilai("Citra", 88)
print("objek dibuat    :", n.nama, n.skor, "->", n.predikat())

try:
    Nilai("Dedi", 150)
except ValueError as e:
    print("ditolak         :", e)


# =========================================================
# 6. __str__, __repr__, dan __eq__
# =========================================================
judul("6. __str__, __repr__, dan __eq__")

class Titik:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        """Teks ramah pengguna, untuk print()."""
        return f"Titik ({self.x}, {self.y})"

    def __repr__(self):
        """Teks untuk debugging, untuk repr()."""
        return f"Titik(x={self.x}, y={self.y})"

    def __eq__(self, lain):
        """Bandingkan isi, bukan alamat memori."""
        if not isinstance(lain, Titik):
            return NotImplemented
        return (self.x, self.y) == (lain.x, lain.y)


t1 = Titik(1, 2)
t2 = Titik(1, 2)
t3 = Titik(3, 4)

print("str(t1)         :", str(t1))        # Titik (1, 2)
print("repr(t2)        :", repr(t2))       # Titik(x=1, y=2)
print("t1 == t2        :", t1 == t2)       # True, isi sama
print("t1 == t3        :", t1 == t3)       # False
print("tanpa __eq__ is :", t1 is t2)       # False, object berbeda

# __dict__: isi atribut objek
print("__dict__        :", t1.__dict__)


# =========================================================
# 7. Jebakan: atribut class yang bisa berubah (mutable)
# =========================================================
judul("7. Jebakan Atribut Class Mutable")

class KeranjangSalah:
    isi = []                         # SALAH: satu list dipakai semua objek

    def tambah(self, item):
        self.isi.append(item)


c1 = KeranjangSalah()
c2 = KeranjangSalah()
c1.tambah("apel")
c2.tambah("jeruk")
print("salah c1.isi    :", c1.isi)   # ['apel', 'jeruk'] ikut terisi
print("salah c2.isi    :", c2.isi)


class KeranjangBenar:
    def __init__(self, isi=None):
        self.isi = list(isi) if isi else []    # BENAR: list baru tiap objek

    def tambah(self, item):
        self.isi.append(item)


d1 = KeranjangBenar()
d2 = KeranjangBenar()
d1.tambah("apel")
d2.tambah("jeruk")
print("benar d1.isi    :", d1.isi)   # ['apel']
print("benar d2.isi    :", d2.isi)   # ['jeruk']


# =========================================================
# 8. dataclass: class data tanpa boilerplate
# =========================================================
judul("8. dataclass")


@dataclass
class Mahasiswa:
    nama: str
    nim: str
    nilai: list[int] = field(default_factory=list)

    def rata_rata(self):
        if not self.nilai:
            return 0
        return sum(self.nilai) / len(self.nilai)


m1 = Mahasiswa("Andi", "A01", [80, 90])
m2 = Mahasiswa("Budi", "A02")

print("m1              :", m1)
print("m2              :", m2)
print("rata-rata m1    :", m1.rata_rata())
print("m1 == m2        :", m1 == m2)              # __eq__ otomatis
print("m1 nilai unik   :", m1.nilai is not m2.nilai)  # default_factory aman
