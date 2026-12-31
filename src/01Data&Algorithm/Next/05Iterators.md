# Iterators

**Iterator** adalah objek yang memberi data satu per satu. Setiap kali diminta, ia mengembalikan nilai berikutnya. Saat data habis, ia memberi tanda berhenti.

Iterator dipakai di balik `for`, list comprehension, `map`, `filter`, `zip`, dan banyak fungsi lain. Karena memberi data satu per satu, iterator hemat memori: data besar tidak perlu dimuat sekaligus.

Contoh lengkap yang bisa langsung dijalankan ada di [05Iterators.py](./05Iterators.py).

## iter() dan next()

| Fungsi | Tugas |
| --- | --- |
| `iter(obj)` | Mengubah objek jadi iterator |
| `next(iterator)` | Mengambil nilai berikutnya |

```python
angka = [10, 20, 30]

it = iter(angka)
print(next(it))    # 10
print(next(it))    # 20
print(next(it))    # 30
next(it)           # StopIteration: data habis
```

Pointer di dalam `it` maju ke depan setiap kali `next` dipanggil. Setelah habis, `next` melempar **StopIteration**.

Beri nilai default supaya tidak error:

```python
it = iter([1])
print(next(it, "habis"))    # 1
print(next(it, "habis"))    # habis
```

## for Loop = iter + next

`for` sebenarnya bekerja seperti ini:

```python
for x in data:
    print(x)
```

Sama dengan:

```python
it = iter(data)
while True:
    try:
        x = next(it)
    except StopIteration:
        break
    print(x)
```

Karena itu setiap objek yang bisa di-`for` harus bisa di-`iter()`.

## Iterable vs. Iterator

Dua istilah yang sering tertukar:

| Istilah | Arti | Contoh |
| --- | --- | --- |
| **Iterable** | Bisa diulang | `list`, `str`, `dict`, `tuple` |
| **Iterator** | Memberi nilai satu per satu, sekali pakai | `iter([1, 2])`, `map(...)` |

- Iterable punya method `__iter__`.
- Iterator punya method `__iter__` **dan** `__next__`.

```python
daftar = [1, 2, 3]        # iterable
it_list = iter(daftar)    # iterator

print(list(daftar))       # [1, 2, 3]
print(list(daftar))       # [1, 2, 3] — list bisa diulang

print(list(it_list))      # [1, 2, 3]
print(list(it_list))      # [] — iterator habis, tidak bisa diulang
```

## Iterator Buatan Sendiri

Syarat iterator dari Python:

1. `__iter__()` mengembalikan `self`.
2. `__next__()` mengembalikan nilai berikutnya, atau melempar `StopIteration` saat habis.

```python
class HitungMundur:
    """Iterator dari angka awal turun sampai 1."""

    def __init__(self, mulai):
        self.sekarang = mulai

    def __iter__(self):
        return self

    def __next__(self):
        if self.sekarang <= 0:
            raise StopIteration
        nilai = self.sekarang
        self.sekarang -= 1
        return nilai


it = HitungMundur(3)
print(next(it), next(it), next(it))    # 3 2 1

print(list(HitungMundur(5)))           # [5, 4, 3, 2, 1]
```

## Iterable Buatan Sendiri

Iterator habis sekali pakai. Jika objekmu harus bisa di-`for` berkali-kali (seperti `list`), buat **iterable** yang mengembalikan iterator baru di `__iter__`.

```python
class RentangGenap:
    def __init__(self, awal, akhir):
        self.awal = awal
        self.akhir = akhir

    def __iter__(self):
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

print(list(genap))     # [2, 4, 6, 8, 10]
print(list(genap))     # [2, 4, 6, 8, 10] — bisa diulang
print(sum(genap))      # 30
```

| Objek | `__iter__` | Bisa diulang? |
| --- | --- | --- |
| Iterator | `return self` | Tidak |
| Iterable | `return IteratorBaru(...)` | Ya |

## Generator: Cara Singkat

**Generator** adalah fungsi yang memakai `yield`. Generator otomatis menjadi iterator, tanpa perlu class `__iter__`/`__next__`.

```python
def hitung_mundur_gen(n):
    while n > 0:
        yield n
        n -= 1


gen = hitung_mundur_gen(3)
print(next(gen))     # 3
print(next(gen))     # 2
print(list(gen))     # [1]
```

Saat `yield` ditemukan, fungsi berhenti sementara dan menyimpan posisinya. Saat `next` dipanggil lagi, fungsi lanjut dari baris berikutnya.

Generator juga iterator, jadi habis setelah dipakai:

```python
gen_kosong = hitung_mundur_gen(2)
print(list(gen_kosong))    # [2, 1]
print(list(gen_kosong))    # []
```

## Iterator Tak Terbatas dan Lazy

Beberapa iterator tidak pernah habis, misalnya `itertools.count()`:

```python
from itertools import count, islice, takewhile

print(list(islice(count(1), 5)))            # [1, 2, 3, 4, 5]
print(list(islice(count(3, 3), 5)))         # [3, 6, 9, 12, 15]
print(list(takewhile(lambda x: x < 20, count(5, 5))))  # [5, 10, 15]
```

`islice` memotong sejumlah item. `takewhile` mengambil selama syarat benar.

Sifat lain iterator: **lazy** (malas). `map` dan `filter` di Python 3 mengembalikan iterator. Kerjanya belum dijalankan sampai nilainya diminta.

```python
lazy = map(lambda x: x * 2, [1, 2, 3])
print(type(lazy).__name__)    # map
print(list(lazy))             # [2, 4, 6]
```

`enumerate` dan `zip` juga iterator:

```python
print(list(enumerate(["a", "b"])))    # [(0, 'a'), (1, 'b')]
print(list(zip([1, 2], ["x", "y"])))  # [(1, 'x'), (2, 'y')]
```

`zip` berhenti saat iterator terpendek habis. `zip(it, it)` pada iterator yang sama memberi pasangan berurutan: `(1, 2)` lalu sisa `3` tidak berpasangan.

## Kapan Pakai Iterator?

| Kebutuhan | Pilihan |
| --- | --- |
| Data besar, diproses satu-satu | Iterator / generator |
| Data tak terbatas | Generator + `islice` |
| Objek yang di-`for` berkali-kali | Iterable (`__iter__` return iterator baru) |
| Sekali jalan, kode singkat | Generator |
| Butuh indeks atau akses acak | `list` |

## Kesalahan yang Sering Terjadi

* **Memakai iterator setelah habis** → hasilnya kosong. Buat iterator baru atau simpan hasilnya di `list`.
* **Mengira `map`/`filter`/`zip` mengembalikan list** → di Python 3 hasilnya iterator. Bungkus `list()` jika perlu.
* **Lupa `raise StopIteration` di `__next__`** → `for` tidak pernah berhenti (loop tak berujung).
* **Mengembalikan `self` di `__iter__` pada objek yang harus bisa diulang** → objek jadi sekali pakai. Kembalikan iterator baru.
* **Mengubah list saat sedang di-`for`** → indeks bergeser dan ada elemen terlewat. Iterasi salinan atau buat list baru:
  ```python
  data = [1, 2, 4, 6, 8]
  for x in data:
      if x % 2 == 0:
          data.remove(x)
  print(data)    # [1, 4, 8] — 4 terlewat

  data = [x for x in data if x % 2 != 0]   # aman
  ```
* **`next()` tanpa default pada data mungkin kosong** → `StopIteration`. Pakai `next(it, default)`.
* **Mengira generator menyimpan semua hasil** → generator menghitung saat diminta. Data yang sudah lewat tidak bisa kembali.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
