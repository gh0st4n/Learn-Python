"""
OOP.py — contoh kode gabungan untuk catatan src/02OOP/OOP.md

Menerapkan empat materi OOP dalam satu studi kasus perpustakaan:
1. Classes       — class, object, __init__, atribut, __str__
2. Encapsulation — atribut _ dan __, property, setter bervalidasi
3. Methods       — instance method, classmethod, staticmethod, chaining
4. Inheritance   — ABC, pewarisan, override, super(), polymorphism

Jalankan dengan:
    python3 "src/02OOP/OOP.py"
"""

from abc import ABC, abstractmethod


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


# =========================================================
# 1. CLASSES — cetakan, object, __init__, atribut
# =========================================================
judul("1. CLASSES: Buku sebagai Cetakan")

class Buku:
    """Buku tunggal di perpustakaan.

    Bagian ini menunjukkan Classes: class, __init__, self,
    atribut instance, dan __str__/__repr__.
    """

    genre = "umum"                 # atribut class

    def __init__(self, judul, penulis, stok=0):
        self.judul = judul          # atribut instance
        self.penulis = penulis
        self._stok = stok           # protected, dibahas di Encapsulation

    def __str__(self):
        return f"{self.judul} ({self.penulis})"

    def __repr__(self):
        return f"Buku({self.judul!r}, {self.penulis!r})"


buku1 = Buku("Belajar Python", "Andi", 2)
buku2 = Buku("Struktur Data", "Budi", 1)

print("buku1           :", str(buku1))
print("repr buku2      :", repr(buku2))
print("genre           :", buku1.genre, "|", Buku.genre)
print("buku1 bukan buku2:", buku1 is not buku2)


# =========================================================
# 2. ENCAPSULATION — _protected, __private, property
# =========================================================
judul("2. ENCAPSULATION: Stok dan Kode Terjaga")

class BukuAman:
    """Buku dengan data internal yang dijaga.

    - _stok     : protected, diubah lewat method
    - __kode    : private, di-mangle jadi _BukuAman__kode
    - @property : stok read-only, info terhitung
    """

    def __init__(self, judul, penulis, stok=0, kode="B-000"):
        self.judul = judul
        self.penulis = penulis
        self._stok = stok
        self.__kode = kode

    # ---------- property read-only ----------
    @property
    def stok(self):
        """Baca stok tanpa bisa diubah langsung dari luar."""
        return self._stok

    @property
    def kode(self):
        """Kode buku dari atribut private."""
        return self.__kode

    @property
    def tersedia(self):
        """Property terhitung: ikut berubah saat stok berubah."""
        return self._stok > 0

    # ---------- method dengan validasi ----------
    def pinjam(self, jumlah=1):
        if jumlah <= 0:
            raise ValueError("jumlah pinjam harus positif")
        if jumlah > self._stok:
            raise ValueError(f"stok tidak cukup, tersisa {self._stok}")
        self._stok -= jumlah
        return self

    def kembalikan(self, jumlah=1):
        if jumlah <= 0:
            raise ValueError("jumlah kembalikan harus positif")
        self._stok += jumlah
        return self

    def __str__(self):
        return f"{self.judul} [{self.__kode}] stok={self._stok}"


buku = BukuAman("Belajar Python", "Andi", stok=2, kode="B-001")
print("awal            :", buku)
print("kode lewat prop :", buku.kode)
print("tersedia?       :", buku.tersedia)

buku.pinjam(2)
print("setelah pinjam 2:", buku, "| tersedia:", buku.tersedia)

try:
    buku.pinjam(1)                  # stok habis
except ValueError as e:
    print("pinjam ditolak  :", e)

buku.kembalikan(1)
print("setelah kembali :", buku)

# Read-only: tidak ada setter
try:
    buku.stok = 99
except AttributeError as e:
    print("stok read-only  : AttributeError ->", e)

# Atribut private di-mangle, nama aslinya tidak ada
print("__kode langsung? :", hasattr(buku, "__kode"))          # False
print("nama mangle      :", [n for n in buku.__dict__ if "kode" in n.lower()])


# =========================================================
# 3. METHODS — instance, classmethod, staticmethod, chaining
# =========================================================
judul("3. METHODS: Tiga Jenis Method")

class BukuLengkap:
    """Buku dengan tiga jenis method sekaligus."""

    __daftar_kode = set()           # class attribute private

    def __init__(self, judul, penulis, stok, kode):
        self.judul = judul
        self.penulis = penulis
        self._stok = stok
        self.kode = kode

    # ---------- instance method ----------
    def info(self):
        return f"{self.judul} oleh {self.penulis}, stok {self._stok}"

    def pinjam(self, jumlah=1):
        """Return self -> bisa di-chaining."""
        if jumlah > self._stok:
            raise ValueError("stok tidak cukup")
        self._stok -= jumlah
        return self

    # ---------- classmethod: factory ----------
    @classmethod
    def dari_dict(cls, data):
        """Buat buku dari dict, sekaligus daftarkan kodenya."""
        kode = data["kode"]
        if kode in cls.__daftar_kode:
            raise ValueError(f"kode {kode} sudah dipakai")
        cls.__daftar_kode.add(kode)
        return cls(data["judul"], data.get("penulis", "-"),
                   data.get("stok", 0), kode)

    @classmethod
    def jumlah_kode_terdaftar(cls):
        return len(cls.__daftar_kode)

    # ---------- staticmethod: aturan umum ----------
    @staticmethod
    def validasi_kode(kode):
        """Kode harus diawali B- dan diikuti 3 angka."""
        return len(kode) == 5 and kode.startswith("B-") and kode[2:].isdigit()

    def __str__(self):
        return f"{self.judul} [{self.kode}] stok={self._stok}"


print("valid B-101     :", BukuLengkap.validasi_kode("B-101"))
print("valid X-1       :", BukuLengkap.validasi_kode("X-1"))

b1 = BukuLengkap.dari_dict({"judul": "Belajar Python", "penulis": "Andi",
                            "stok": 3, "kode": "B-101"})
b2 = BukuLengkap.dari_dict({"judul": "Panduan Git", "penulis": "Budi",
                            "stok": 2, "kode": "B-102"})

print("factory b1      :", b1)
print("kode terdaftar  :", BukuLengkap.jumlah_kode_terdaftar())

try:
    BukuLengkap.dari_dict({"judul": "Dobel", "kode": "B-101"})
except ValueError as e:
    print("kode dobel      :", e)

# chaining: pinjam() mengembalikan self
b1.pinjam(1).pinjam(1)
print("setelah chaining:", b1)


# =========================================================
# 4. INHERITANCE — ABC, pewarisan, override, polymorphism
# =========================================================
judul("4. INHERITANCE: Item, Buku, Majalah")

class Item(ABC):
    """Class abstrak: semua item punya judul dan kode."""

    def __init__(self, judul, kode, stok=0):
        self.judul = judul
        self._stok = stok
        self.kode = kode

    @property
    def stok(self):
        return self._stok

    @abstractmethod
    def jenis(self):
        """Wajib diisi class anak."""

    def label(self):
        """Dipakai bersama semua anak; memanggil jenis() milik anak."""
        return f"[{self.kode}] {self.judul} ({self.jenis()}) stok={self._stok}"


class BukuItem(Item):
    """Buku mewarisi Item dan menambah penulis."""

    def __init__(self, judul, penulis, kode, stok=0):
        super().__init__(judul, kode, stok)      # panggil __init__ induk
        self.penulis = penulis

    def jenis(self):
        return "buku"


class MajalahItem(Item):
    """Majalah mewarisi Item dan menambah edisi."""

    def __init__(self, judul, edisi, kode, stok=0):
        super().__init__(judul, kode, stok)
        self.edisi = edisi

    def jenis(self):
        return "majalah"

    def label(self):
        """Override: tambah info edisi, tetap pakai label() induk."""
        return f"{super().label()} edisi {self.edisi}"


items = [
    BukuItem("Belajar Python", "Andi", "B-201", 2),
    MajalahItem("Info Teknologi", 45, "M-201", 1),
]

for item in items:
    print("label           :", item.label())

print("BukuItem Item?  :", isinstance(items[0], Item))
print("MajalahItem Item?:", isinstance(items[1], Item))


# =========================================================
# 5. GABUNGAN — Perpustakaan (composition + semua modul)
# =========================================================
judul("5. GABUNGAN: Perpustakaan")

class Perpustakaan:
    """Composition: perpustakaan PUNYA daftar item dan anggota."""

    def __init__(self):
        self._items = {}
        self._anggota = []

    # ---------- method chaining ----------
    def tambah(self, item):
        if item.kode in self._items:
            raise ValueError(f"kode {item.kode} sudah ada")
        self._items[item.kode] = item
        return self

    def daftar_anggota(self, nama):
        self._anggota.append(nama)
        return self

    # ---------- encapsulation: kembalikan salinan ----------
    @property
    def items(self):
        return list(self._items.values())

    @staticmethod
    def buat_kode(jenis, nomor):
        """Aturan kode: huruf jenis + nomor tiga digit."""
        return f"{jenis.upper()}-{nomor:03d}"

    # ---------- pinjam lewat method ----------
    def pinjam(self, kode, anggota, jumlah=1):
        if anggota not in self._anggota:
            raise ValueError(f"{anggota} belum terdaftar")
        item = self._items.get(kode)
        if item is None:
            raise ValueError(f"item {kode} tidak ditemukan")
        if jumlah > item.stok:
            raise ValueError(f"stok {item.judul} tinggal {item.stok}")
        item._stok -= jumlah          # akses _stok dari dalam
        return f"{anggota} meminjam {jumlah}x {item.judul}"

    def laporan(self):
        baris = [item.label() for item in self._items.values()]
        baris.append(f"anggota: {self._anggota}")
        return "\n  ".join(baris)


perpus = Perpustakaan()
perpus.tambah(BukuItem("Belajar Python", "Andi", Perpustakaan.buat_kode("b", 1), 2)) \
      .tambah(MajalahItem("Info Teknologi", 45, Perpustakaan.buat_kode("m", 1), 1)) \
      .daftar_anggota("Citra") \
      .daftar_anggota("Dedi")

print("laporan awal:")
print("  " + perpus.laporan())

print("\npinjam          :", perpus.pinjam("B-001", "Citra"))
print("pinjam          :", perpus.pinjam("M-001", "Dedi", 1))

try:
    perpus.pinjam("M-001", "Citra")            # stok habis
except ValueError as e:
    print("ditolak         :", e)

try:
    perpus.pinjam("B-001", "Tamu")             # belum terdaftar
except ValueError as e:
    print("ditolak         :", e)

print("\nlaporan akhir:")
print("  " + perpus.laporan())
print("\njumlah item     :", len(perpus.items))
print("item[0] adalah Item?", isinstance(perpus.items[0], Item))
