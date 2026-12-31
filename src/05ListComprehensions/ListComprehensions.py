"""
ListComprehensions.py — contoh kode untuk catatan src/05ListComprehensions/ListComprehensions.md

Mencakup: dasar list comprehension, filter dengan if, if/else,
nested loop, beberapa for, dict/set comprehension, generator
expression, perbandingan kecepatan, dan kesalahan umum.

Jalankan dengan:
    python3 "src/05ListComprehensions/ListComprehensions.py"
"""

from time import perf_counter


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


# =========================================================
# 1. Dasar: [ekspresi for item in iterable]
# =========================================================
judul("1. Dasar List Comprehension")

print("kuadrat 0..5    :", [x * x for x in range(6)])
print("huruf besar     :", [k.upper() for k in ["apel", "jeruk", "mangga"]])
print("panjang kata    :", [len(k) for k in ["python", "go", "rust"]])

# Bandingkan dengan loop biasa
hasil_loop = []
for x in range(6):
    hasil_loop.append(x * x)

print("hasil loop      :", hasil_loop)
print("sama?           :", [x * x for x in range(6)] == hasil_loop)


# =========================================================
# 2. Filter dengan if
# =========================================================
judul("2. Filter dengan if")

angka = list(range(1, 11))

print("genap           :", [x for x in angka if x % 2 == 0])
print("ganjil > 5      :", [x for x in angka if x % 2 == 1 and x > 5])
print("kata > 4 huruf  :", [k for k in ["apel", "jeruk", "mangga", "kiwi"] if len(k) > 4])

# Lebih dari satu if = semua syarat harus benar (AND)
print("kelipatan 2 & 3 :", [x for x in angka if x % 2 == 0 if x % 3 == 0])


# =========================================================
# 3. if/else di dalam ekspresi
# =========================================================
judul("3. if/else di Depan (Ternary)")

print("genap/ganjil    :", ["genap" if x % 2 == 0 else "ganjil" for x in range(1, 7)])
print("nilai huruf     :", ["lulus" if n >= 75 else "gagal" for n in [60, 80, 75, 40]])

# Perhatikan bedanya:
# [x for x in data if x > 0]          -> filter (hanya yang lolos)
# [x if x > 0 else 0 for x in data]   -> ubah nilai (semua item tetap ada)
print("filter positif  :", [x for x in [-2, -1, 0, 3, 5] if x > 0])
print("ubah negatif 0  :", [x if x > 0 else 0 for x in [-2, -1, 0, 3, 5]])


# =========================================================
# 4. Nested loop dan flatten
# =========================================================
judul("4. Nested Loop dan Flatten")

pasangan = [(a, b) for a in [1, 2, 3] for b in ["x", "y"]]
print("pasangan        :", pasangan)

matriks = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("flatten         :", [n for baris in matriks for n in baris])
print("diagonal        :", [matriks[i][i] for i in range(len(matriks))])
print("kuadrat flatten :", [n * n for baris in matriks for n in baris if n % 2 == 0])


# =========================================================
# 5. String dan membersihkan data
# =========================================================
judul("5. String dan Data")

kalimat = "  Python   adalah   bahasa   yang   menyenangkan  "
print("rapikan         :", [k for k in kalimat.split() if k])
print("tanpa spasi awal:", [k.strip() for k in ["  apel ", " jeruk", "mangga  "]])
print("inisial         :", [n[0] for n in ["Andi", "Budi", "Citra"]])

# Ambil field dari list dict
siswa = [
    {"nama": "Andi", "nilai": 80},
    {"nama": "Budi", "nilai": 95},
    {"nama": "Citra", "nilai": 70},
]
print("nama semua      :", [s["nama"] for s in siswa])
print("nama lulus >=75 :", [s["nama"] for s in siswa if s["nilai"] >= 75])
print("nilai +5        :", [s["nilai"] + 5 for s in siswa])


# =========================================================
# 6. Dict, set, dan generator expression
# =========================================================
judul("6. Dict, Set, dan Generator Expression")

print("dict kuadrat    :", {x: x * x for x in range(1, 5)})
print("dict nama/nilai :", {s["nama"]: s["nilai"] for s in siswa})
print("set sisa        :", {x % 3 for x in range(10)})

# Generator expression: pakai ( ), tidak menyimpan semua di memori
gen = (x * x for x in range(5))
print("generator       :", list(gen))
print("jumlah kuadrat  :", sum(x * x for x in range(5)))


# =========================================================
# 7. Perbandingan kecepatan
# =========================================================
judul("7. Perbandingan Kecepatan (100.000 item)")

N = 100_000
data = list(range(N))


def dengan_loop():
    hasil = []
    for x in data:
        if x % 2 == 0:
            hasil.append(x * x)
    return hasil


def dengan_comp():
    return [x * x for x in data if x % 2 == 0]


def waktu(fungsi):
    mulai = perf_counter()
    fungsi()
    return (perf_counter() - mulai) * 1000


assert dengan_loop() == dengan_comp()
print(f"loop            : {waktu(dengan_loop):.2f} ms")
print(f"comprehension   : {waktu(dengan_comp):.2f} ms")


# =========================================================
# 8. Kesalahan umum
# =========================================================
judul("8. Kesalahan Umum")

# 8a. Variabel loop tidak bocor ke luar di Python 3
x = "variabel luar"
hasil = [x for x in range(3)]
print("hasil           :", hasil)
print("x tetap         :", x)          # 'variabel luar', bukan 2

# 8b. Comprehension untuk efek samping -> sebaiknya loop biasa
print("side effect     :", end=" ")
[print(x, end=" ") for x in range(3)]
print("<- sebaiknya pakai for biasa")

# 8c. Comprehension terlalu panjang -> pecah jadi loop atau beberapa langkah
data_berat = [
    (x, x * x)
    for x in range(10)
    if x % 2 == 0
    if x > 2
]
print("dua filter      :", data_berat)

# 8d. Comprehension bersarang terlalu dalam -> sulit dibaca, pakai loop
# [ ... for a in A for b in B for c in C if ... ]  -> pertimbangkan loop biasa

# 8e. Mengubah list yang sedang di-comprehension (hindari)
angka = [1, 2, 3]
print("salinan kuadrat :", [n * n for n in angka])
print("angka asli aman :", angka)
