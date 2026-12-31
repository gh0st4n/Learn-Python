# Generator Expressions

**Generator expression** adalah cara singkat membuat generator dalam satu baris. Bentuknya mirip list comprehension, tetapi memakai kurung biasa `( )` dan menghasilkan **generator**, bukan list.

Generator memberi nilai satu per satu saat diminta. Karena itu ia hemat memori: seluruh nilai tidak perlu disimpan sekaligus.

Contoh lengkap yang bisa langsung dijalankan ada di [GeneratorExpression.py](./GeneratorExpression.py).

## Bentuk Dasar

```python
gen = (x * x for x in range(5))

print(type(gen).__name__)    # generator
print(list(gen))             # [0, 1, 4, 9, 16]
print(list(gen))             # [] — sudah habis
```

Bandingkan dengan list comprehension:

```python
list_comp = [x * x for x in range(5)]    # langsung jadi list
gen_exp = (x * x for x in range(5))      # generator, belum dihitung
```

| | List comprehension | Generator expression |
| --- | --- | --- |
| Kurung | `[ ]` | `( )` |
| Hasil | `list` | generator |
| Isi | Disimpan semua di memori | Dihitung saat diminta |
| Pakai ulang | Bisa berkali-kali | Sekali saja (habis) |
| Kecepatan awal | Cepat, semua dihitung | Sangat cepat, belum dihitung |

## Sifat Lazy

Generator bersifat **lazy** (malas). Ekspresinya baru dijalankan saat nilainya diminta, lewat `next()` atau `for`.

```python
gen = (x * 2 for x in range(4))

print(next(gen))        # 0
print(next(gen))        # 2
print([n for n in gen]) # [4, 6] — lanjut dari posisi terakhir
```

Setelah habis, generator tidak bisa dipakai lagi:

```python
gen = (x for x in [10, 20])
print(next(gen))            # 10
print(next(gen))            # 20
print(next(gen, "habis"))   # habis
```

## Filter dan if/else

Aturan `if` sama seperti list comprehension:

```python
print(list(x for x in range(1, 11) if x % 2 == 0))        # [2, 4, 6, 8, 10]
print(list("lulus" if n >= 75 else "gagal" for n in [60, 80, 75]))
# ['gagal', 'lulus', 'lulus']
```

- `if` di belakang → filter (item bisa berkurang).
- `if ... else ...` di depan → ubah nilai (semua item tetap ada).

## Hemat Memori

Contoh untuk 1.000.000 item:

```python
import sys

list_besar = [x * x for x in range(1_000_000)]
gen_besar = (x * x for x in range(1_000_000))

print(sys.getsizeof(list_besar))   # jutaan byte
print(sys.getsizeof(gen_besar))    # ratusan byte
```

Ukuran generator tetap kecil, berapa pun panjang datanya, karena yang disimpan hanya posisi dan variabel loop. Ini alasan generator dipakai untuk data besar atau file berukuran besar.

## Dipakai Langsung di Fungsi

Generator expression paling sering ditulis langsung di dalam fungsi yang memproses data satu per satu.

```python
print(sum(x * x for x in range(6)))          # 55
print(min(x % 10 for x in range(10, 20)))    # 0
print(max(x % 10 for x in range(10, 20)))    # 9
print(any(x > 5 for x in [1, 3, 7]))         # True
print(all(x > 0 for x in [1, 3, 7]))         # True
print(", ".join(str(x) for x in range(1, 5)))  # 1, 2, 3, 4
```

Fungsi seperti `sum`, `min`, `max`, `any`, `all`, `join` menerima iterator dan berhenti saat tidak butuh data lagi. `any` berhenti di item pertama yang `True`.

Saat generator menjadi satu-satunya argumen fungsi, tanda kurungnya tidak perlu dua:

```python
sum(x * x for x in range(6))     # boleh, tanpa kurung ganda
sum((x * x for x in range(6)))   # juga boleh
```

## Nested Loop dan Flatten

```python
matriks = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

print(list(n for baris in matriks for n in baris))
# [1, 2, 3, 4, 5, 6, 7, 8, 9]

print(sum(n for baris in matriks for n in baris if n % 2 == 0))   # 20
```

Urutan `for` sama dengan loop bersarang biasa.

## vs. Generator Function

Generator juga bisa dibuat dengan fungsi yang memakai `yield`.

```python
def gen_function(n):
    """Bisa banyak baris dan punya nama."""
    for i in range(n):
        if i % 2 == 0:
            yield i * i


gen_exp = (i * i for i in range(6) if i % 2 == 0)

print(list(gen_function(6)))   # [0, 4, 16]
print(list(gen_exp))           # [0, 4, 16]
```

| Aspek | Generator expression | Generator function |
| --- | --- | --- |
| Panjang | Satu baris | Banyak baris |
| Nama | Tidak punya | Punya |
| Logika rumit | Sulit | Mudah |
| Docstring | Tidak bisa | Bisa |
| Cocok untuk | Ekspresi sederhana di dalam pemanggilan fungsi | Proses bertahap, beberapa langkah |

## Kapan Pakai Generator Expression?

| Kebutuhan | Pilihan |
| --- | --- |
| Data besar, hanya diproses sekali | Generator expression |
| Memberi ke `sum`, `min`, `max`, `any`, `all`, `join` | Generator expression |
| Data kecil dan perlu diakses berulang | List comprehension |
| Butuh indeks atau `len()` | List |
| Logika banyak langkah | Generator function |

## Kesalahan yang Sering Terjadi

* **Memakai generator dua kali** → pemakaian kedua kosong. Generator habis setelah sekali dipakai. Simpan ke `list` jika perlu diulang.
* **`print(gen)` berharap melihat isi** → yang tercetak hanya `<generator object ...>`. Pakai `list(gen)`.
* **Mengira `(x for x in data)` itu tuple** → itu generator expression. Untuk tuple, pakai `tuple(x for x in data)` atau `(x for x in data)` tidak sama dengan `(1, 2)`.
* **Menulis `(x > 0 for x in data)` lalu mengharapkan `True`/`False`** → yang didapat generator. Pakai `any(...)` atau `all(...)`.
* **Memakai generator untuk data kecil yang perlu diakses berkali-kali** → lebih repot dan bisa habis. Pakai list.
* **Generator comprehension dengan efek samping** → sama seperti list comprehension, hindari. Pakai loop biasa.
* **Mengira generator selalu lebih cepat** → untuk sekali jalan biasanya mirip atau sedikit lebih cepat dan hemat memori, tetapi tidak selalu lebih cepat.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
