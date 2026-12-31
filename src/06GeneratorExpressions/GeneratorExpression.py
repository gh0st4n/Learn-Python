"""
GeneratorExpression.py — contoh kode untuk catatan src/06GeneratorExpressions/GeneratorExpression.md

Mencakup: bentuk dasar generator expression, sifat lazy,
next() dan sekali pakai, filter, pemakaian di sum/min/max/any/all,
hemat memori, flatten, dan kesalahan umum.

Jalankan dengan:
    python3 "src/06GeneratorExpressions/GeneratorExpression.py"
"""

import sys
from time import perf_counter


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


# =========================================================
# 1. Bentuk dasar: (ekspresi for item in iterable)
# =========================================================
judul("1. Bentuk Dasar")

gen = (x * x for x in range(5))
print("tipe            :", type(gen).__name__)      # generator
print("tampilan        :", gen)                     # <generator object ...>

# Isi baru keluar saat diminta
print("list(gen)       :", list(gen))
print("list(gen) lagi  :", list(gen), "(habis)")

# Bandingkan dengan list comprehension
list_comp = [x * x for x in range(5)]
print("list comp       :", list_comp)
print("tipe list comp  :", type(list_comp).__name__)


# =========================================================
# 2. Lazy dan next()
# =========================================================
judul("2. Lazy dan next()")

gen = (x * 2 for x in range(4))
print("next            :", next(gen))         # 0
print("next            :", next(gen))         # 2

# for langsung melanjutkan dari posisi terakhir
print("sisa via for    :", [n for n in gen])   # [4, 6]

gen = (x for x in [10, 20])
print("next            :", next(gen))          # 10
print("next            :", next(gen))          # 20
print("next default    :", next(gen, "habis"))  # habis


# =========================================================
# 3. Filter dan if/else
# =========================================================
judul("3. Filter dan if/else")

print("genap 1..10     :", list(x for x in range(1, 11) if x % 2 == 0))
print("kata huruf besar:", list(k.upper() for k in ["apel", "jeruk"]))
print("lulus/gagal     :", list("lulus" if n >= 75 else "gagal" for n in [60, 80, 75]))

data = [-2, -1, 0, 3, 5]
print("filter positif  :", list(x for x in data if x > 0))
print("negatif jadi 0  :", list(x if x > 0 else 0 for x in data))


# =========================================================
# 4. Hemat memori
# =========================================================
judul("4. Hemat Memori")

N = 1_000_000

list_besar = [x * x for x in range(N)]
gen_besar = (x * x for x in range(N))

print(f"list  {N} item  : {sys.getsizeof(list_besar):,} byte".replace(",", "."))
print(f"gen   {N} item  : {sys.getsizeof(gen_besar):,} byte".replace(",", "."))
print("generator          : ukurannya tetap kecil, berapa pun jumlah itemnya")

del list_besar      # bebaskan memori list besar


# =========================================================
# 5. Dipakai langsung di fungsi: sum, min, max, any, all
# =========================================================
judul("5. Dipakai Langsung di Fungsi")

print("sum kuadrat     :", sum(x * x for x in range(6)))          # 55
print("min / max       :", min(x % 10 for x in range(10, 20)),
      "/", max(x % 10 for x in range(10, 20)))
print("any > 5         :", any(x > 5 for x in [1, 3, 7]))          # True
print("all > 0         :", all(x > 0 for x in [1, 3, 7]))          # True

# Tanpa tanda kurung ganda saat generator menjadi satu-satunya argumen
print("join            :", ", ".join(str(x) for x in range(1, 5)))

# any/all berhenti di item pertama yang menentukan jawaban (lazy)
print("any ganjil      :", any(x % 2 == 1 for x in [2, 4, 5, 7]))  # True


# =========================================================
# 6. Nested loop dan flatten
# =========================================================
judul("6. Nested Loop dan Flatten")

matriks = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

print("flatten         :", list(n for baris in matriks for n in baris))
print("jumlah genap    :", sum(n for baris in matriks for n in baris if n % 2 == 0))
print("pasangan        :", list((a, b) for a in [1, 2] for b in "xy"))


# =========================================================
# 7. Generator expression vs generator function
# =========================================================
judul("7. vs Generator Function")

def gen_function(n):
    """Generator function memakai yield, bisa banyak baris."""
    for i in range(n):
        if i % 2 == 0:
            yield i * i


gen_exp = (i * i for i in range(6) if i % 2 == 0)
hasil_fn = list(gen_function(6))
hasil_exp = list(gen_exp)
print("generator function:", hasil_fn)
print("generator expression:", hasil_exp)
print("hasil sama?       :", hasil_fn == hasil_exp)


# =========================================================
# 8. Kesalahan umum
# =========================================================
judul("8. Kesalahan Umum")

# 8a. Generator sudah habis, tidak bisa dipakai lagi
gen = (x for x in [1, 2, 3])
hasil1 = list(gen)
hasil2 = list(gen)
print("pertama         :", hasil1)
print("kedua           :", hasil2, "(kosong)")

# 8b. Debugging: print(gen) hanya menunjukkan objek generator
gen = (x * 2 for x in range(3))
print("print(gen)      :", gen)
print("isi sebenarnya  :", list(gen))

# 8c. Kurung vs tuple: tanpa koma, ini generator expression
gen = (x for x in range(3))
print("type(gen)       :", type(gen).__name__)   # generator, bukan tuple
print("tuple(gen)      :", tuple(gen))           # (0, 1, 2)

# 8d. Perbandingan kecepatan: list vs generator untuk data besar
N = 1_000_000

def waktu(fungsi):
    mulai = perf_counter()
    hasil = fungsi()
    return (perf_counter() - mulai) * 1000, hasil


t_list, total1 = waktu(lambda: sum([x * x for x in range(N)]))
t_gen, total2 = waktu(lambda: sum(x * x for x in range(N)))

print(f"sum(list)       : {t_list:.2f} ms")
print(f"sum(gen)        : {t_gen:.2f} ms")
print("hasil sama?     :", total1 == total2)
