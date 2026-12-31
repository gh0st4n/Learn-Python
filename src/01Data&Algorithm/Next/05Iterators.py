"""
05Iterators.py — contoh kode untuk catatan src/01Data&Algorithm/Next/05Iterators.md

Mencakup: iter()/next(), StopIteration, iterable vs iterator,
iterator buatan sendiri (__iter__/__next__), generator, iterator
tak terbatas, malas (lazy), dan kesalahan umum.

Jalankan dengan:
    python3 "src/01Data&Algorithm/Next/05Iterators.py"
"""

from itertools import count, islice, takewhile


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. iter() dan next()
# =========================================================
judul("1. iter() dan next()")

angka = [10, 20, 30]

it = iter(angka)                  # list -> iterator
print("next(it)         :", next(it))      # 10
print("next(it)         :", next(it))      # 20
print("next(it)         :", next(it))      # 30

try:
    next(it)                      # sudah habis
except StopIteration:
    print("next(it)         : StopIteration (habis)")

# next dengan nilai default: tidak error
it2 = iter([1])
print("next(it2, 'habis'):", next(it2, "habis"))   # 1
print("next(it2, 'habis'):", next(it2, "habis"))   # habis


# =========================================================
# 2. for loop = iter + next
# =========================================================
judul("2. for Loop Bekerja dengan iter + next")

data = ["a", "b", "c"]

# Bandingkan: loop biasa
print("for             :", end=" ")
for x in data:
    print(x, end=" ")
print()

# Dengan iter/next manual
it = iter(data)
print("manual          :", end=" ")
while True:
    try:
        x = next(it)
    except StopIteration:
        break
    print(x, end=" ")
print()


# =========================================================
# 3. Iterable vs iterator
# =========================================================
judul("3. Iterable vs Iterator")

daftar = [1, 2, 3]        # iterable: bisa diulang berkali-kali
it_list = iter(daftar)    # iterator: hanya jalan sekali

print("list diulang    :", list(daftar), list(daftar))
print("iterator sekali :", list(it_list))
print("iterator lagi   :", list(it_list), "(habis)")

print("punya __iter__   :", hasattr(daftar, "__iter__"))
print("punya __next__   :", hasattr(daftar, "__next__"))
print("iterator punya keduanya:", hasattr(it_list, "__iter__"), hasattr(it_list, "__next__"))


# =========================================================
# 4. Iterator buatan sendiri: __iter__ dan __next__
# =========================================================
judul("4. Iterator Buatan Sendiri")


class HitungMundur:
    """Iterator dari angka awal turun sampai 1."""

    def __init__(self, mulai):
        self.sekarang = mulai

    def __iter__(self):
        """Iterator mengembalikan dirinya sendiri."""
        return self

    def __next__(self):
        """Ambil nilai berikutnya. Lempar StopIteration jika habis."""
        if self.sekarang <= 0:
            raise StopIteration
        nilai = self.sekarang
        self.sekarang -= 1
        return nilai


print("manual          :", end=" ")
it = HitungMundur(3)
print(next(it), next(it), next(it))

# Bisa langsung dipakai di for
print("dengan for      :", list(HitungMundur(5)))
print("dengan for      :", [x for x in HitungMundur(4)])


# =========================================================
# 5. Iterable buatan sendiri: bisa diulang
# =========================================================
judul("5. Iterable Buatan Sendiri")


class RentangGenap:
    """Iterable angka genap dari awal sampai akhir (bisa diulang)."""

    def __init__(self, awal, akhir):
        self.awal = awal
        self.akhir = akhir

    def __iter__(self):
        """Kembalikan iterator BARU setiap kali diminta."""
        return RentangGenapIterator(self.awal, self.akhir)


class RentangGenapIterator:
    def __init__(self, awal, akhir):
        self.sekarang = awal if awal % 2 == 0 else awal + 1
        self.akhir = akhir

    def __iter__(self):
        return self

    def __next__(self):
        if self.sekarang > self.akhir:
            raise StopIteration
        nilai = self.sekarang
        self.sekarang += 2
        return nilai


genap = RentangGenap(1, 10)

print("pertama         :", list(genap))
print("kedua           :", list(genap))     # bisa diulang, hasil tetap
print("manual          :", [x for x in genap])
print("sum             :", sum(genap))      # 2+4+6+8+10


# =========================================================
# 6. Generator: cara singkat membuat iterator
# =========================================================
judul("6. Generator")


def hitung_mundur_gen(n):
    """Versi generator dari HitungMundur. Pakai yield, bukan class."""
    while n > 0:
        yield n
        n -= 1


gen = hitung_mundur_gen(3)
print("next            :", next(gen))         # 3
print("next            :", next(gen))         # 2
print("sisanya         :", list(gen))         # [1]

# Generator juga habis setelah dipakai
gen_kosong = hitung_mundur_gen(2)
print("pertama         :", list(gen_kosong))
print("kedua           :", list(gen_kosong))  # []


# =========================================================
# 7. Iterator tak terbatas dan lazy
# =========================================================
judul("7. Iterator Tak Terbatas dan Lazy")

# count() tak pernah berhenti. Potong dengan islice.
print("count 5 pertama :", list(islice(count(1), 5)))
print("count kelipatan 3:", list(islice(count(3, 3), 5)))

# takewhile: ambil selama syarat benar
print("takewhile < 20  :", list(takewhile(lambda x: x < 20, count(5, 5))))

# map/filter mengembalikan iterator (lazy): belum dihitung sampai diminta
lazy = map(lambda x: x * 2, [1, 2, 3])
print("type(map)       :", type(lazy).__name__)
print("setelah list()  :", list(lazy))

# enumerate dan zip juga iterator
print("enumerate       :", list(enumerate(["a", "b"])))
print("zip             :", list(zip([1, 2], ["x", "y"])))


# =========================================================
# 8. Kesalahan umum
# =========================================================
judul("8. Kesalahan Umum")

# 8a. Iterator yang sudah habis tidak bisa dipakai lagi
it = iter([1, 2, 3])
print("habiskan        :", list(it))
print("pakai lagi      :", list(it), "(kosong)")

# 8b. Modifikasi list saat sedang diiterasi -> ada elemen terlewat
data = [1, 2, 4, 6, 8]
for x in data:
    if x % 2 == 0:
        data.remove(x)          # salah: indeks bergeser, 4 terlewat
print("remove saat loop:", data)   # [1, 4, 8], bukan [1]

# Benar: buat list baru atau iterasi salinannya
data = [1, 2, 4, 6, 8]
data = [x for x in data if x % 2 != 0]
print("comprehension   :", data)   # [1]

# 8c. next() tanpa default -> StopIteration
it = iter([])
try:
    next(it)
except StopIteration:
    print("next() kosong   : StopIteration, pakai next(it, default)")

# 8d. Iterator yang sama dipakai dua kali dalam satu baris
it = iter([1, 2, 3])
print("zip(it, it)     :", list(zip(it, it)))   # [(1, 2)], sisa 3 tak berpasangan
