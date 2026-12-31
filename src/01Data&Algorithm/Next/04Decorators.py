"""
04Decorators.py — contoh kode untuk catatan src/01Data&Algorithm/Next/04Decorators.md

Mencakup: fungsi sebagai objek, decorator sederhana, sintaks @,
functools.wraps, decorator dengan argumen, stacking, decorator
berbasis class, dan decorator bawaan (lru_cache, staticmethod).

Jalankan dengan:
    python3 "src/01Data&Algorithm/Next/04Decorators.py"
"""

from functools import lru_cache, wraps
from time import perf_counter


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Fungsi adalah objek
# =========================================================
judul("1. Fungsi sebagai Objek")


def sapa(nama):
    return f"Halo, {nama}"


# Fungsi bisa disimpan di variabel
ucap = sapa
print("ucap('Andi')     :", ucap("Andi"))
print("fungsi sama?     :", ucap is sapa)

# Fungsi bisa jadi argumen
def panggil(fungsi, argumen):
    return fungsi(argumen)


print("panggil(sapa)    :", panggil(sapa, "Budi"))

# Fungsi bisa dikembalikan dari fungsi
def buat_penyapa(awalan):
    def penyapa(nama):
        return f"{awalan}, {nama}"
    return penyapa


sapa_hai = buat_penyapa("Hai")
print("sapa_hai('Citra'):", sapa_hai("Citra"))


# =========================================================
# 2. Decorator sederhana
# =========================================================
judul("2. Decorator Sederhana")


def catat(fungsi):
    """Decorator: cetak nama fungsi sebelum dan sesudah dipanggil."""

    def pembungkus(*args, **kwargs):
        print(f"  -> memanggil {fungsi.__name__}({args})")
        hasil = fungsi(*args, **kwargs)
        print(f"  <- selesai: {hasil!r}")
        return hasil

    return pembungkus


def tambah(a, b):
    return a + b


# Cara manual: fungsi dibungkus, lalu hasilnya disimpan kembali
tambah_tercatat = catat(tambah)
print("hasil:", tambah_tercatat(2, 3))

# Cara singkat dengan sintaks @
print("\ndengan @:")


@catat
def kali(a, b):
    return a * b


print("hasil:", kali(4, 5))


# =========================================================
# 3. functools.wraps: jaga nama dan docstring
# =========================================================
judul("3. functools.wraps")


def tanpa_wraps(fungsi):
    def pembungkus(*args, **kwargs):
        return fungsi(*args, **kwargs)
    return pembungkus


def dengan_wraps(fungsi):
    @wraps(fungsi)
    def pembungkus(*args, **kwargs):
        return fungsi(*args, **kwargs)
    return pembungkus


def luas(p, l):
    """Hitung luas persegi panjang."""
    return p * l


luas_a = tanpa_wraps(luas)
luas_b = dengan_wraps(luas)

print("tanpa wraps :", luas_a.__name__, "| doc:", repr(luas_a.__doc__))
print("dengan wraps:", luas_b.__name__, "| doc:", repr(luas_b.__doc__))


# =========================================================
# 4. Decorator dengan argumen
# =========================================================
judul("4. Decorator dengan Argumen")


def ulangi(jumlah):
    """Decorator factory: jalankan fungsi sebanyak `jumlah` kali."""

    def dekorator(fungsi):
        @wraps(fungsi)
        def pembungkus(*args, **kwargs):
            hasil = None
            for _ in range(jumlah):
                hasil = fungsi(*args, **kwargs)
            return hasil
        return pembungkus

    return dekorator


@ulangi(3)
def cet_progres():
    print("  proses berjalan...")


cet_progres()


# =========================================================
# 5. Decorator untuk validasi
# =========================================================
judul("5. Decorator untuk Validasi")


def butuh_positif(fungsi):
    @wraps(fungsi)
    def pembungkus(n):
        if n < 0:
            raise ValueError(f"{fungsi.__name__} butuh angka positif, dapat {n}")
        return fungsi(n)
    return pembungkus


@butuh_positif
def akar(n):
    return n ** 0.5


print("akar(16)         :", akar(16))
try:
    akar(-4)
except ValueError as e:
    print("error            :", e)


# =========================================================
# 6. Menumpuk (stack) beberapa decorator
# =========================================================
judul("6. Stacking Decorator")


def tambah_cek(fungsi):
    @wraps(fungsi)
    def bungkus(*args, **kwargs):
        print("  [cek] sebelum")
        hasil = fungsi(*args, **kwargs)
        print("  [cek] sesudah")
        return hasil
    return bungkus


def tambah_log(fungsi):
    @wraps(fungsi)
    def bungkus(*args, **kwargs):
        print("  [log] sebelum")
        hasil = fungsi(*args, **kwargs)
        print("  [log] sesudah")
        return hasil
    return bungkus


# Urutan baca: dekorator terdekat ke fungsi dijalankan lebih dulu.
@tambah_log
@tambah_cek
def hantar(x):
    print("  [fungsi] jalan")
    return x * 2


print("hasil:", hantar(5))
# Setara dengan: hantar = tambah_log(tambah_cek(hantar))


# =========================================================
# 7. Decorator berbasis class
# =========================================================
judul("7. Decorator Berbasis Class")


class HitungPanggilan:
    """Decorator yang menghitung berapa kali fungsi dipanggil."""

    def __init__(self, fungsi):
        self.fungsi = fungsi
        self.jumlah = 0
        wraps(fungsi)(self)       # salin metadata

    def __call__(self, *args, **kwargs):
        self.jumlah += 1
        print(f"  dipanggil ke-{self.jumlah}")
        return self.fungsi(*args, **kwargs)


@HitungPanggilan
def dobel(x):
    return x * 2


print("dobel(3)         :", dobel(3))
print("dobel(4)         :", dobel(4))
print("total panggilan  :", dobel.jumlah)


# =========================================================
# 8. Decorator bawaan: lru_cache dan staticmethod
# =========================================================
judul("8. Decorator Bawaan")


@lru_cache(maxsize=None)
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


print("fib(40)          :", fib(40))
print("cache            :", fib.cache_info())


class Alat:
    @staticmethod
    def tambah(a, b):
        return a + b

    @classmethod
    def nama_kelas(cls):
        return cls.__name__


print("staticmethod     :", Alat.tambah(2, 3))
print("classmethod      :", Alat.nama_kelas())


# Decorator untuk mengukur waktu
def ukur_waktu(fungsi):
    @wraps(fungsi)
    def pembungkus(*args, **kwargs):
        mulai = perf_counter()
        hasil = fungsi(*args, **kwargs)
        lama = (perf_counter() - mulai) * 1000
        print(f"  {fungsi.__name__} butuh {lama:.3f} ms")
        return hasil
    return pembungkus


@ukur_waktu
def jumlahkan(n):
    return sum(range(n))


print("jumlahkan(1000)  :", jumlahkan(1000))
