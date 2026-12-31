# Built-in Modules

**Built-in module** adalah modul yang sudah ikut terpasang bersama Python. Kumpulannya disebut **standard library**. Isinya lebih dari 200 modul, siap dipakai tanpa `pip install`.

Contoh lengkap yang bisa langsung dijalankan ada di [built-in.py](./built-in.py).

## Modul Bawaan yang Sering Dipakai

| Modul | Untuk apa | Contoh isi |
| --- | --- | --- |
| `math` | Hitungan matematika | `sqrt`, `pi`, `gcd` |
| `statistics` | Statistik sederhana | `mean`, `median`, `mode` |
| `random` | Angka acak | `randint`, `choice`, `shuffle` |
| `datetime` | Tanggal dan waktu | `date`, `timedelta` |
| `pathlib` | Path dan file | `Path`, `read_text` |
| `json` | Data JSON | `dumps`, `loads` |
| `os`, `sys` | Sistem dan environment | `os.path`, `sys.argv` |
| `collections` | Struktur data tambahan | `Counter`, `deque` |
| `itertools` | Kombinasi dan iterasi | `permutations`, `chain` |
| `functools` | Alat untuk fungsi | `reduce`, `lru_cache` |
| `re` | Regex (pola teks) | `findall`, `sub` |
| `hashlib` | Hash data | `sha256` |
| `time` | Waktu dan jeda | `perf_counter`, `sleep` |

Materi [01Modules.md](../01Modules.md) sudah membahas `math`, `random`, `datetime`, `json`, `os`, dan `sys`. Materi ini melengkapi modul yang belum dibahas.

## math dan statistics

```python
import math
import statistics

nilai = [60, 70, 75, 80, 90, 100]

print(math.sqrt(81))            # 9.0
print(math.gcd(12, 18))         # 6
print(math.ceil(2.1))           # 3
print(statistics.mean(nilai))   # 79.166...
print(statistics.median(nilai)) # 77.5
print(statistics.mode(nilai))   # 60 (nilai yang muncul paling awal jika semua unik)
print(statistics.stdev(nilai))  # simpangan baku
```

| Fungsi `statistics` | Arti |
| --- | --- |
| `mean` | Rata-rata |
| `median` | Nilai tengah setelah diurutkan |
| `mode` | Nilai paling sering muncul |
| `stdev` | Simpangan baku sampel |

## random

```python
import random

random.seed(7)                          # seed tetap -> hasil sama tiap run
print(random.randint(1, 50))            # angka bulat 1..50
print(random.sample(range(1, 11), 3))   # 3 angka unik dari 1..10
print(random.uniform(0, 1))             # float 0..1

aman = random.SystemRandom()            # acak dari OS, tidak bisa di-seed
print(aman.randint(0, 9))
```

`random` biasa cocok untuk permainan dan simulasi. Untuk keamanan (token, password), pakai `secrets` atau `SystemRandom`.

## datetime

```python
from datetime import date, timedelta

awal = date(2026, 8, 17)
akhir = date(2026, 12, 31)

print(awal)                          # 2026-08-17
print(awal.strftime("%d/%m/%Y"))     # 17/08/2026
print((akhir - awal).days)           # 136
print(awal + timedelta(weeks=1))     # 2026-08-24
```

`strftime` mengubah tanggal jadi teks sesuai format. `timedelta` mewakili selisih waktu.

## pathlib

`pathlib` menggantikan `os.path` dengan cara yang lebih enak dibaca. Path digabung dengan `/`.

```python
from pathlib import Path

p = Path("data") / "catatan" / "hari1.txt"
print(p)             # data/catatan/hari1.txt
print(p.name)        # hari1.txt
print(p.parent)      # data/catatan
print(p.suffix)      # .txt
print(p.stem)        # hari1

# baca dan tulis file
berkas = Path("tes.txt")
berkas.write_text("halo dunia", encoding="utf-8")
print(berkas.read_text(encoding="utf-8"))
print(berkas.exists())     # True
```

Selalu tulis `encoding="utf-8"` saat membaca atau menulis teks agar hasil sama di semua sistem.

## json

```python
import json

siswa = {"nama": "Andi", "nilai": [80, 90, 75]}

teks = json.dumps(siswa, indent=2)    # dict -> teks JSON
data = json.loads(teks)               # teks JSON -> dict

print(data == siswa)                  # True
```

Untuk file, gunakan `Path.write_text(json.dumps(...))` lalu `json.loads(Path.read_text())`.

## collections

`collections` berisi struktur data yang sering dibutuhkan tetapi tidak ada di bawaan.

| Tipe | Kegunaan |
| --- | --- |
| `Counter` | Menghitung frekuensi |
| `defaultdict` | Dict dengan nilai awal otomatis |
| `deque` | Antrean cepat di kiri dan kanan |
| `namedtuple` | Tuple dengan nama field |

```python
from collections import Counter, defaultdict, deque, namedtuple

kalimat = "apel jeruk apel mangga jeruk apel"
hitung = Counter(kalimat.split())
print(dict(hitung))              # {'apel': 3, 'jeruk': 2, 'mangga': 1}
print(hitung.most_common(2))     # [('apel', 3), ('jeruk', 2)]

kelompok = defaultdict(list)
for nama in ["Andi", "Budi", "Ani", "Bima", "Citra"]:
    kelompok[nama[0]].append(nama)
print(dict(kelompok))            # {'A': ['Andi', 'Ani'], ...}

antrean = deque([1, 2, 3])
antrean.append(4)
antrean.appendleft(0)
print(antrean)                   # deque([0, 1, 2, 3, 4])
print(antrean.popleft())         # 0

Titik = namedtuple("Titik", ["x", "y"])
t = Titik(3, 4)
print(t, t.x, t.y)               # Titik(x=3, y=4) 3 4
```

`deque` lebih cepat dari `list` untuk `appendleft` dan `popleft`: `O(1)` vs `O(n)`.

## itertools

```python
from itertools import combinations, chain, groupby, permutations

print(list(permutations("ABC", 2)))      # urutan penting: AB, AC, BA, ...
print(list(combinations([1, 2, 3, 4], 2)))  # urutan tidak penting
print(list(chain([1, 2], [3, 4])))       # [1, 2, 3, 4]

data = [("apel", 3), ("apel", 1), ("jeruk", 2), ("jeruk", 5)]
for kunci, isi in groupby(data, key=lambda x: x[0]):
    print(kunci, [nilai for _, nilai in isi])
```

`groupby` hanya mengelompokkan data yang **sudah berurutan** berdasarkan kunci.

## functools

```python
from functools import lru_cache, reduce

print(reduce(lambda a, b: a + b, [1, 2, 3, 4]))   # 10
print(reduce(lambda a, b: a * b, [1, 2, 3, 4]))   # 24


@lru_cache(maxsize=None)
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


print(fib(40))                # 102334155
print(fib.cache_info())       # CacheInfo(hits=..., misses=40, ...)
```

`reduce` menggabungkan semua isi list jadi satu nilai. `lru_cache` menyimpan hasil fungsi supaya tidak dihitung ulang (lihat [04Recursion.md](../../../04Recursion.md)).

## re: Regex

**Regex** adalah pola untuk mencari teks. Modul `re` menjalankan pola itu.

```python
import re

teks = "Hubungi 0812-3456-7890 atau 0821-1111-2222"

print(re.findall(r"\d{4}-\d{4}-\d{4}", teks))
print(re.sub(r"\d", "#", "kode 1234"))        # 'kode ####'
print(bool(re.match(r"Hubungi", teks)))       # True
print(re.search(r"0821-\d{4}-\d{4}", teks).group())
print(re.split(r"[,;]\s*", "apel, jeruk; mangga"))
```

| Pola | Arti |
| --- | --- |
| `\d` | Satu digit |
| `\d{4}` | Empat digit |
| `\w` | Huruf, angka, atau `_` |
| `\s` | Spasi |
| `+` | Satu atau lebih |
| `*` | Nol atau lebih |
| `.` | Satu karakter apa saja |

Pakai **raw string** (`r"..."`) untuk pola agar `\d` tidak dibaca Python sebagai escape.

## hashlib

```python
from hashlib import sha256

print(sha256(b"rahasia123").hexdigest())
print(sha256(b"rahasia123") != sha256(b"rahasia124"))   # True
```

Hash satu arah: teks sama selalu menghasilkan hash sama, tetapi hash tidak bisa dibalik jadi teks asli. Dipakai untuk cek integritas file dan simpan password (dengan tambahan *salt*).

## Cara Cepat Cek Modul

```python
import math

print(dir(math))          # semua nama di modul
help(math.sqrt)           # dokumentasi lengkap
print(math.sqrt.__doc__)  # docstring singkat
```

Daftar lengkap standard library ada di dokumentasi Python: <https://docs.python.org/3/library/>.

## Kesalahan yang Sering Terjadi

* **Menamai file sendiri sama dengan modul bawaan** → file `json.py` atau `random.py` menimpa modul bawaan. Ganti namanya.
* **Lupa `random.seed()` saat butuh hasil sama** → urutan angka acak berubah tiap run.
* **Memakai `random` untuk keamanan** → pakai `secrets` atau `SystemRandom`.
* **Lupa `encoding="utf-8"`** → file berisi huruf non-ASCII bisa error atau berubah saat dibaca.
* **Menulis `\d` tanpa `r"..."`** → Python bisa membaca `\d` sebagai escape. Pakai raw string.
* **`re.match` mengira mencari di seluruh teks** → `match` hanya cek di awal. Pakai `re.search` untuk cari di mana saja.
* **`groupby` pada data yang belum terurut** → data dengan kunci sama bisa muncul di beberapa grup.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
