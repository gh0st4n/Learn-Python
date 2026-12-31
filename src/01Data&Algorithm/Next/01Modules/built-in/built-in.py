"""
built-in.py — contoh kode untuk catatan src/01Data&Algorithm/Next/01Modules/built-in/built-in.md

Mencakup: math, statistics, random, datetime, pathlib, json,
collections, itertools, functools, re, dan hashlib.

Jalankan dengan:
    python3 "src/01Data&Algorithm/Next/01Modules/built-in/built-in.py"
"""

import json
import random
import statistics
from collections import Counter, defaultdict, deque, namedtuple
from datetime import date, timedelta
from functools import lru_cache, reduce
from hashlib import sha256
from itertools import combinations, chain, groupby, permutations
from pathlib import Path
from tempfile import TemporaryDirectory
import math
import re


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. math dan statistics: hitungan
# =========================================================
judul("1. math dan statistics")

nilai = [60, 70, 75, 80, 90, 100]

print("math.sqrt(81)   :", math.sqrt(81))            # 9.0
print("math.gcd(12, 18):", math.gcd(12, 18))         # 6
print("math.ceil(2.1)  :", math.ceil(2.1))           # 3
print("rata-rata       :", statistics.mean(nilai))   # 79.166...
print("median          :", statistics.median(nilai)) # 77.5
print("modus           :", statistics.mode(nilai))   # 60? (semua unik -> yang pertama)
print("simpangan baku  :", round(statistics.stdev(nilai), 2))


# =========================================================
# 2. random: seed + sampling
# =========================================================
judul("2. random")

random.seed(7)
print("randint(1, 50)  :", random.randint(1, 50))
print("sample 3 dari 10:", random.sample(range(1, 11), 3))
print("uniform(0, 1)   :", round(random.uniform(0, 1), 4))

# random.SystemRandom: sumber acak dari OS, tidak bisa di-seed
aman = random.SystemRandom()
print("acak OS (0-9)   :", aman.randint(0, 9))


# =========================================================
# 3. datetime: tanggal, selisih, format
# =========================================================
judul("3. datetime")

awal = date(2026, 8, 17)
akhir = date(2026, 12, 31)

print("awal            :", awal)
print("format dd/mm/yy :", awal.strftime("%d/%m/%Y"))
print("selisih hari    :", (akhir - awal).days)
print("tambah 1 minggu :", awal + timedelta(weeks=1))


# =========================================================
# 4. pathlib: path tanpa repot
# =========================================================
judul("4. pathlib")

p = Path("data") / "catatan" / "hari1.txt"
print("path            :", p)
print("nama file       :", p.name)          # hari1.txt
print("induk           :", p.parent)        # data/catatan
print("akhiran         :", p.suffix)        # .txt
print("tanpa akhiran   :", p.stem)          # hari1

with TemporaryDirectory() as folder:
    berkas = Path(folder) / "tes.txt"
    berkas.write_text("halo dunia", encoding="utf-8")
    print("isi file        :", berkas.read_text(encoding="utf-8"))
    print("ada?            :", berkas.exists())


# =========================================================
# 5. json: simpan dan baca data
# =========================================================
judul("5. json")

siswa = {"nama": "Andi", "nilai": [80, 90, 75]}

with TemporaryDirectory() as folder:
    berkas = Path(folder) / "siswa.json"
    berkas.write_text(json.dumps(siswa, indent=2), encoding="utf-8")
    data = json.loads(berkas.read_text(encoding="utf-8"))

print("dari file       :", data)
print("sama?           :", data == siswa)


# =========================================================
# 6. collections: Counter, defaultdict, deque, namedtuple
# =========================================================
judul("6. collections")

# Counter: hitung frekuensi
kalimat = "apel jeruk apel mangga jeruk apel"
hitung = Counter(kalimat.split())
print("Counter         :", dict(hitung))
print("paling sering   :", hitung.most_common(2))

# defaultdict: nilai awal otomatis
kelompok = defaultdict(list)
for nama in ["Andi", "Budi", "Ani", "Bima", "Citra"]:
    kelompok[nama[0]].append(nama)
print("defaultdict     :", dict(kelompok))

# deque: antrean cepat di kiri dan kanan
antrean = deque([1, 2, 3])
antrean.append(4)          # masuk kanan
antrean.appendleft(0)      # masuk kiri
print("deque           :", antrean)
print("popleft         :", antrean.popleft(), "| sisa:", antrean)

# namedtuple: tuple dengan nama field
Titik = namedtuple("Titik", ["x", "y"])
t = Titik(3, 4)
print("namedtuple      :", t, "| t.x =", t.x, "| t.y =", t.y)


# =========================================================
# 7. itertools: kombinasi dan permutasi
# =========================================================
judul("7. itertools")

print("permutations 2  :", list(permutations("ABC", 2)))
print("combinations 2  :", list(combinations([1, 2, 3, 4], 2)))
print("chain           :", list(chain([1, 2], [3, 4])))

data = [("apel", 3), ("apel", 1), ("jeruk", 2), ("jeruk", 5)]
for kunci, isi in groupby(data, key=lambda x: x[0]):
    print("groupby", kunci, "->", [nilai for _, nilai in isi])


# =========================================================
# 8. functools: reduce dan lru_cache
# =========================================================
judul("8. functools")

print("reduce tambah   :", reduce(lambda a, b: a + b, [1, 2, 3, 4]))     # 10
print("reduce kali     :", reduce(lambda a, b: a * b, [1, 2, 3, 4]))     # 24


@lru_cache(maxsize=None)
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


print("fib(40)         :", fib(40))
print("cache info      :", fib.cache_info())


# =========================================================
# 9. re: regex dasar
# =========================================================
judul("9. re (regex)")

teks = "Hubungi 0812-3456-7890 atau 0821-1111-2222"

print("semua angka     :", re.findall(r"\d{4}-\d{4}-\d{4}", teks))
print("ganti angka     :", re.sub(r"\d", "#", "kode 1234"))
print("cocok di awal   :", bool(re.match(r"Hubungi", teks)))
print("cari angka 0821 :", re.search(r"0821-\d{4}-\d{4}", teks).group())

pisah = re.split(r"[,;]\s*", "apel, jeruk; mangga")
print("split           :", pisah)


# =========================================================
# 10. hashlib: hash teks (tidak bisa dibalik)
# =========================================================
judul("10. hashlib")

data = "rahasia123"
print("sha256          :", sha256(data.encode()).hexdigest())
print("panjang hex     :", len(sha256(data.encode()).hexdigest()), "karakter")
print("data beda -> hash beda:", sha256(b"rahasia123") != sha256(b"rahasia124"))
