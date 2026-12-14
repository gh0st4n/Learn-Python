# Tuples

**Tuple** adalah kumpulan nilai yang berurutan dan **immutable**: isinya tidak bisa diubah setelah dibuat. Tuple ditulis dengan tanda kurung biasa `()`, dan dipakai untuk data tetap seperti koordinat, konfigurasi, atau nilai yang dikembalikan fungsi.

Karena tidak bisa diubah, tuple lebih aman dari list untuk data yang harus tetap. Tuple juga lebih hemat memori dan lebih cepat dibuat.

Contoh lengkap yang bisa langsung dijalankan ada di [09tuples.py](./09tuples.py).

## Membuat Tuple

| Cara | Contoh | Hasil |
| --- | --- | --- |
| Kurung biasa | `(1, 2, 3)` | tuple tiga angka |
| Tanpa kurung | `1, 2, 3` | sama, tuple |
| Satu item | `(1,)` | tuple, **harus** pakai koma |
| Kosong | `()` atau `tuple()` | tuple kosong |
| `tuple(iterable)` | `tuple("abc")` | `('a', 'b', 'c')` |
| `tuple(range(3))` | — | `(0, 1, 2)` |

```python
angka = (10, 20, 30)
tanpa_kurung = 10, 20, 30
satu_item = (10,)          # BUKAN (10)
kosong = ()

print(angka, tanpa_kurung, satu_item, kosong)
print(type(angka))         # <class 'tuple'>
print(type((10)))          # <class 'int'> -> ini bukan tuple
```

**Penting:** `(10)` hanya angka dalam kurung, bukan tuple. Untuk satu item, tulis koma: `(10,)`.

## Panjang, Indeks, dan Slicing

Aturannya sama seperti list dan string. Indeks mulai dari `0`, indeks negatif dari belakang, slicing memakai `[mulai:selesai:langkah]`.

```python
buah = ("Apel", "Anggur", "Semangka", "Mangga")

print(len(buah))        # 4
print(buah[0])          # Apel
print(buah[-1])         # Mangga
print(buah[1:3])        # ('Anggur', 'Semangka')
print(buah[::-1])       # ('Mangga', 'Semangka', 'Anggur', 'Apel')
```

Slicing tuple menghasilkan tuple baru, bukan list.

## Tuple Tidak Bisa Diubah

Item tuple tidak bisa diganti, ditambah, atau dihapus. Tidak ada `append()`, `remove()`, atau `sort()`.

```python
buah = ("Apel", "Anggur")

buah[0] = "Nanas"
# TypeError: 'tuple' object does not support item assignment

buah.append("Mangga")
# AttributeError: 'tuple' object has no attribute 'append'
```

Jika perlu diubah, ubah dulu menjadi list, lalu kembali ke tuple.

```python
data = (1, 2, 3)

sementara = list(data)
sementara.append(4)

data = tuple(sementara)
print(data)             # (1, 2, 3, 4)
```

## Metode Tuple

Tuple hanya punya dua metode, karena isinya tidak berubah.

| Metode | Kegunaan |
| --- | --- |
| `count(x)` | Berapa kali `x` muncul |
| `index(x)` | Posisi pertama `x`, error jika tidak ada |

```python
angka = (1, 2, 2, 3, 2)

print(angka.count(2))   # 3
print(angka.index(3))   # 3
print(2 in angka)       # True
```

## Unpacking

Isi tuple bisa dibuka ke beberapa variabel sekaligus. Ini pola yang sangat sering dipakai.

```python
koordinat = (10, 20)
x, y = koordinat

print(x, y)             # 10 20
```

Jumlah variabel harus sama dengan jumlah item. Jika tidak, muncul `ValueError: too many values to unpack`.

Gunakan `*` untuk menampung sisa item.

```python
awal, *tengah, akhir = (1, 2, 3, 4, 5)

print(awal)             # 1
print(tengah)           # [2, 3, 4]
print(akhir)            # 5
```

## Tukar Nilai

Tanpa variabel bantu, cukup pakai tuple.

```python
a = 1
b = 2

a, b = b, a
print(a, b)             # 2 1
```

## Tuple dengan Operator

| Operator | Contoh | Hasil |
| --- | --- | --- |
| `+` | `(1, 2) + (3,)` | `(1, 2, 3)` |
| `*` | `(0,) * 3` | `(0, 0, 0)` |
| `in` | `2 in (1, 2)` | `True` |

```python
print((1, 2) + (3, 4))      # (1, 2, 3, 4)
print(("x",) * 3)           # ('x', 'x', 'x')
```

## Tuple di dalam Fungsi

Fungsi yang mengembalikan beberapa nilai sebenarnya mengembalikan satu tuple.

```python
def bagi(a, b):
    """Kembalikan hasil bagi dan sisa."""
    return a // b, a % b


hasil = bagi(7, 2)
print(hasil)                # (3, 1)

bagi_bulat, sisa = bagi(7, 2)
print(bagi_bulat, sisa)     # 3 1
```

`*args` juga berupa tuple di dalam fungsi.

```python
def jumlahkan(*angka):
    print(type(angka))      # <class 'tuple'>
    return sum(angka)


print(jumlahkan(1, 2, 3))   # 6
```

## Tuple sebagai Kunci Dictionary

Kunci `dict` harus *hashable* (nilainya tidak berubah). Tuple boleh menjadi kunci **hanya jika** semua isinya juga *hashable*.

```python
jarak = {}
jarak[(0, 0)] = "titik asal"
jarak[(1, 2)] = "titik A"

print(jarak[(1, 2)])        # titik A
```

Tuple yang berisi list tidak bisa menjadi kunci dan memicu `TypeError: unhashable type: 'list'`.

```python
jarak[([1, 2], 3)] = "x"
# TypeError: unhashable type: 'list'
```

## Tuple Bersarang

Tuple boleh berisi tuple lain. Isi yang *immutable* tetap tidak bisa diubah. Tetapi jika isinya list, list itu masih bisa diubah.

```python
data = (1, [2, 3])

data[0] = 9
# TypeError: 'tuple' object does not support item assignment

data[1].append(4)           # ini boleh, karena list di dalam tetap mutable
print(data)                 # (1, [2, 3, 4])
```

## Kapan Pakai Tuple, Kapan Pakai List?

| Kebutuhan | Pilih |
| --- | --- |
| Data tetap, tidak berubah | Tuple |
| Data akan sering ditambah/dihapus | List |
| Kunci dictionary | Tuple |
| Nilai balik beberapa variabel | Tuple |
| Koleksi yang perlu diurutkan berulang | List |

## Perbandingan Singkat

| Aspek | List | Tuple |
| --- | --- | --- |
| Penulisan | `[1, 2]` | `(1, 2)` |
| Bisa diubah | Ya | Tidak |
| Metode | Banyak | `count`, `index` |
| Bisa jadi kunci `dict` | Tidak | Ya, jika isinya *hashable* |
| Ukuran memori | Lebih besar | Lebih kecil |

## Kesalahan yang Sering Terjadi

* **`(10)` bukan tuple** → tulis `(10,)` untuk tuple satu item.
* **`TypeError: 'tuple' object does not support item assignment`** → mencoba mengubah isi tuple. Ubah lewat `list()` lalu `tuple()`.
* **`AttributeError` pada `append`/`remove`** → tuple tidak punya metode itu. Pakai list.
* **`ValueError: too many values to unpack`** → jumlah variabel tidak sama dengan jumlah item. Pakai `*sisa`.
* **`TypeError: unhashable type`** → tuple berisi list dipakai sebagai kunci `dict`.
* **Mengira tuple bersarang sepenuhnya tetap** → list di dalam tuple masih bisa diubah.
* **Mengira koma itu opsional** → `a = 1, 2` membuat tuple tanpa kurung. Ini sering tanpa sengaja terjadi.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
