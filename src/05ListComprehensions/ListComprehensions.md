# List Comprehensions

**List comprehension** adalah cara singkat membuat list dari iterable (list, string, `range`, dan lain-lain) dalam satu baris. Hasilnya list baru, tanpa menulis loop `for` dan `append` secara terpisah.

Contoh lengkap yang bisa langsung dijalankan ada di [ListComprehensions.py](./ListComprehensions.py).

## Bentuk Dasar

```python
[ekspresi for item in iterable]
```

Bandingkan dengan loop biasa:

```python
# loop biasa
kuadrat = []
for x in range(6):
    kuadrat.append(x * x)

# list comprehension
kuadrat = [x * x for x in range(6)]
```

Keduanya menghasilkan `[0, 1, 4, 9, 16, 25]`.

Contoh lain:

```python
print([k.upper() for k in ["apel", "jeruk", "mangga"]])  # ['APEL', 'JERUK', 'MANGGA']
print([len(k) for k in ["python", "go", "rust"]])        # [6, 2, 4]
```

## Filter dengan if

Tambahkan `if` di belakang untuk memilih item yang lolos syarat.

```python
angka = list(range(1, 11))

print([x for x in angka if x % 2 == 0])        # [2, 4, 6, 8, 10]
print([x for x in angka if x > 5])             # [6, 7, 8, 9, 10]
print([x for x in angka if x % 2 == 0 if x % 3 == 0])   # [6]
```

Dua `if` berarti **AND**: kedua syarat harus benar. Bisa juga ditulis `if x % 2 == 0 and x % 3 == 0`.

## if/else di Depan Ekspresi

`if/else` di **depan** mengubah nilai, bukan membuang item.

```python
print(["genap" if x % 2 == 0 else "ganjil" for x in range(1, 7)])
# ['ganjil', 'genap', 'ganjil', 'genap', 'ganjil', 'genap']

print(["lulus" if n >= 75 else "gagal" for n in [60, 80, 75, 40]])
# ['gagal', 'lulus', 'lulus', 'gagal']
```

Bedakan posisinya:

| Bentuk | Efek | Jumlah item |
| --- | --- | --- |
| `[x for x in data if x > 0]` | Filter | Bisa berkurang |
| `[x if x > 0 else 0 for x in data]` | Ubah nilai | Selalu sama |

```python
data = [-2, -1, 0, 3, 5]
print([x for x in data if x > 0])          # [3, 5]
print([x if x > 0 else 0 for x in data])   # [0, 0, 0, 3, 5]
```

## Nested Loop dan Flatten

Urutan `for` di comprehension sama dengan urutan loop bersarang.

```python
pasangan = [(a, b) for a in [1, 2, 3] for b in ["x", "y"]]
print(pasangan)
# [(1, 'x'), (1, 'y'), (2, 'x'), (2, 'y'), (3, 'x'), (3, 'y')]
```

**Flatten** (meratakan) list bersarang:

```python
matriks = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

print([n for baris in matriks for n in baris])   # [1, 2, 3, 4, 5, 6, 7, 8, 9]
print([n * n for baris in matriks for n in baris if n % 2 == 0])  # [4, 16, 36, 64]
```

Ambil diagonal matriks:

```python
print([matriks[i][i] for i in range(len(matriks))])   # [1, 5, 9]
```

## String dan Data

```python
kalimat = "  Python   adalah   bahasa  "
print([k for k in kalimat.split() if k])       # ['Python', 'adalah', 'bahasa']
print([k.strip() for k in ["  apel ", " jeruk", "mangga  "]])
print([n[0] for n in ["Andi", "Budi", "Citra"]])   # ['A', 'B', 'C']
```

Ambil field dari list dict:

```python
siswa = [
    {"nama": "Andi", "nilai": 80},
    {"nama": "Budi", "nilai": 95},
    {"nama": "Citra", "nilai": 70},
]

print([s["nama"] for s in siswa])                       # ['Andi', 'Budi', 'Citra']
print([s["nama"] for s in siswa if s["nilai"] >= 75])   # ['Andi', 'Budi']
print([s["nilai"] + 5 for s in siswa])                  # [85, 100, 75]
```

## Dict, Set, dan Generator Expression

Dengan kurung berbeda, hasilnya beda:

| Bentuk | Hasil |
| --- | --- |
| `[x for x in data]` | `list` |
| `{x for x in data}` | `set` |
| `{k: v for x in data}` | `dict` |
| `(x for x in data)` | generator (lazy, lihat [GeneratorExpression.md](../06GeneratorExpressions/GeneratorExpression.md)) |

```python
print({x: x * x for x in range(1, 5)})
# {1: 1, 2: 4, 3: 9, 4: 16}

print({s["nama"]: s["nilai"] for s in siswa})
# {'Andi': 80, 'Budi': 95, 'Citra': 70}

print({x % 3 for x in range(10)})     # {0, 1, 2}

print(sum(x * x for x in range(5)))   # 30 — generator, tanpa list perantara
```

## Loop vs. Comprehension

| Aspek | Loop | Comprehension |
| --- | --- | --- |
| Panjang kode | Lebih panjang | Satu baris |
| Kecepatan | Mirip | Sering sedikit lebih cepat |
| Fleksibilitas | Bisa banyak langkah | Satu ekspresi |
| Keterbacaan | Jelas untuk logika rumit | Jelas untuk transformasi/filter sederhana |

```python
data = list(range(100_000))

# loop
hasil = []
for x in data:
    if x % 2 == 0:
        hasil.append(x * x)

# comprehension
hasil = [x * x for x in data if x % 2 == 0]
```

Bedanya tipis, kadang di bawah 1 milidetik untuk 100.000 item. Pilih yang lebih mudah dibaca.

## Kapan Pakai Comprehension?

| Kebutuhan | Pilihan |
| --- | --- |
| Mengubah semua item (`x * 2`) | Comprehension |
| Memilih item yang lolos syarat | Comprehension |
| Gabungan ubah dan filter | Comprehension |
| Ada beberapa langkah atau `if/elif` panjang | Loop biasa |
| Efek samping (`print`, tulis file, ubah list lain) | Loop biasa |
| Logika yang butuh komentar atau `try` | Loop biasa |
| Data sangat besar dan hanya dipakai sekali | Generator expression |

## Kesalahan yang Sering Terjadi

* **Memakai comprehension untuk efek samping** → `[print(x) for x in data]` membuat list berisi `None` dan boros. Pakai `for x in data: print(x)`.
* **Tertukar posisi `if`** → `if` di belakang untuk filter, `if ... else ...` di depan untuk mengubah nilai. Tidak bisa memakai `elif`.
* **Comprehension terlalu panjang** → lebih dari dua `for` atau beberapa `if` sebaiknya dipecah jadi loop biasa.
* **Mengira variabel loop bocor ke luar** → di Python 3, variabel comprehension bersifat lokal dan tidak menimpa variabel luar.
* **Lupa `list()` untuk generator** → `(x for x in data)` bukan list. Butuh `list(...)` untuk melihat isinya.
* **Mengubah list asli saat di-comprehension** → comprehension membaca list sambil membuat list baru. Jangan menghapus atau menambah item list asli dari dalamnya.
* **Memakai comprehension hanya untuk menghemat baris** → kode sulit dibaca adalah utang. Panjang sedikit tidak masalah jika jelas.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
