# Sets

**Set** adalah kumpulan nilai yang **unik** dan **tidak berurutan**. Set ditulis dengan kurung kurawal `{}` tanpa pasangan kunci-nilai, dan dipakai untuk menghapus duplikat, mengecek keanggotaan dengan cepat, serta operasi himpunan seperti gabungan dan irisan.

Set tidak punya indeks, karena urutannya tidak dijamin. Isi set harus *hashable*: angka, string, dan tuple boleh; list dan dict tidak boleh.

Contoh lengkap yang bisa langsung dijalankan ada di [10sets.py](./10sets.py).

## Membuat Set

| Cara | Contoh | Hasil |
| --- | --- | --- |
| Kurung kurawal | `{1, 2, 3}` | set tiga angka |
| Dari list | `set([1, 2, 2])` | `{1, 2}` |
| Dari string | `set("halo")` | karakter unik |
| Kosong | `set()` | set kosong (**bukan** `{}`) |
| Comprehension | `{n for n in range(3)}` | `{0, 1, 2}` |

```python
buah = {"apel", "jeruk", "mangga"}
angka = set([1, 2, 3, 3, 2, 1])
kosong = set()

print(buah)             # {'apel', 'jeruk', 'mangga'}
print(angka)            # {1, 2, 3}
print(type(kosong))     # <class 'set'>
print(set("halo"))      # {'h', 'a', 'l', 'o'}
```

**Penting:** `{}` membuat **dict** kosong, bukan set. Untuk set kosong selalu tulis `set()`.

## Duplikat Otomatis Hilang

Set hanya menyimpan satu salinan setiap nilai. Ini cara paling cepat menghapus duplikat dari list.

```python
daftar = ["apel", "jeruk", "apel", "mangga", "jeruk"]

print(len(daftar))          # 5
print(set(daftar))          # {'apel', 'jeruk', 'mangga'}
print(len(set(daftar)))     # 3
```

Urutan hasil tidak sama dengan urutan asli. Jika urutan penting, pakai `sorted()` setelahnya atau `dict.fromkeys()`.

## Tidak Berurutan dan Tanpa Indeks

Set tidak mendukung pengambilan item dengan `[0]`.

```python
buah = {"apel", "jeruk"}

buah[0]
# TypeError: 'set' object is not subscriptable
```

Urutan cetak set bisa berbeda di setiap jalan program. Untuk output yang pasti, ubah ke list terurut.

```python
print(sorted(buah))     # ['apel', 'jeruk']
```

## Menambah Data

| Metode | Kegunaan |
| --- | --- |
| `add(x)` | Tambah satu item |
| `update(iterable)` | Tambah banyak item sekaligus |

```python
warna = {"merah", "biru"}

warna.add("hijau")
warna.update(["kuning", "merah"])   # "merah" tidak dobel

print(sorted(warna))                # ['biru', 'hijau', 'kuning', 'merah']
```

## Menghapus Data

| Metode | Kegunaan | Jika item tidak ada |
| --- | --- | --- |
| `remove(x)` | Hapus `x` | `KeyError` |
| `discard(x)` | Hapus `x` | tidak error |
| `pop()` | Ambil satu item sembarang | `KeyError` jika kosong |
| `clear()` | Kosongkan set | — |

```python
angka = {1, 2, 3, 4, 5}

angka.remove(2)
angka.discard(99)       # aman, tidak error
print(sorted(angka))    # [1, 3, 4, 5]

hilang = angka.pop()    # item sembarang
angka.clear()
print(angka)            # set()
```

## Keanggotaan

Pengecekan `in` pada set sangat cepat, karena set memakai *hash table*.

```python
huruf = set("python")

print("p" in huruf)         # True
print("z" in huruf)         # False
print("z" not in huruf)     # True
```

## Operasi Himpunan

| Operasi | Simbol | Metode | Hasil |
| --- | --- | --- | --- |
| Gabungan | `a \| b` | `a.union(b)` | item di `a` **atau** `b` |
| Irisan | `a & b` | `a.intersection(b)` | item di `a` **dan** `b` |
| Selisih | `a - b` | `a.difference(b)` | item di `a`, bukan di `b` |
| Selisih simetris | `a ^ b` | `a.symmetric_difference(b)` | item di salah satu, tidak di keduanya |

```python
a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)    # {1, 2, 3, 4, 5}
print(a & b)    # {3}
print(a - b)    # {1, 2}
print(b - a)    # {4, 5}
print(a ^ b)    # {1, 2, 4, 5}
```

Operator `|`, `&`, `-`, `^` membuat set baru. Nilai `a` dan `b` tidak berubah.

## Update In-Place

Bentuk dengan `=` mengubah set aslinya.

```python
x = {1, 2, 3}

x |= {4}            # gabungan
x &= {2, 3, 4}      # irisan
x -= {2}            # selisih
x ^= {3, 5}         # selisih simetris

print(sorted(x))    # [4, 5]
```

Padanan metodenya: `update`, `intersection_update`, `difference_update`, `symmetric_difference_update`.

## Subset dan Superset

| Metode | Simbol | Arti |
| --- | --- | --- |
| `a.issubset(b)` | `a <= b` | semua item `a` ada di `b` |
| `a.issuperset(b)` | `a >= b` | semua item `b` ada di `a` |
| `a.isdisjoint(b)` | — | tidak ada item yang sama |

```python
kecil = {1, 2}
besar = {1, 2, 3, 4}

print(kecil <= besar)               # True
print(besar >= kecil)               # True
print(kecil < besar)                # True, subset sejati
print(kecil <= kecil)               # True
print(kecil < kecil)                # False
print(kecil.isdisjoint({7, 8}))     # True
```

## Data yang Tidak Bisa Jadi Anggota

Anggota set harus *hashable* (nilainya tidak berubah). List dan dict tidak boleh.

```python
salah = {[1, 2], [3, 4]}
# TypeError: unhashable type: 'list'

benar = {(1, 2), (3, 4)}    # tuple boleh
```

## frozenset

`frozenset` adalah set yang **tidak bisa diubah**. Karena itu ia *hashable* dan boleh menjadi anggota set lain atau kunci `dict`.

```python
beku = frozenset([1, 2, 3])

beku.add(4)
# AttributeError: 'frozenset' object has no attribute 'add'

kumpulan = {frozenset({1, 2}), frozenset({3, 4})}
```

`frozenset` tetap mendukung operasi `|`, `&`, `-`, `^`, dan hasilnya juga `frozenset`.

## Set Comprehension

Sama seperti list comprehension, tetapi memakai kurung kurawal dan hasilnya set.

```python
kuadrat = {n ** 2 for n in range(1, 6)}
genap = {n for n in range(10) if n % 2 == 0}
vokal = {huruf for huruf in "belajar python" if huruf in "aiueo"}

print(sorted(kuadrat))  # [1, 4, 9, 16, 25]
print(sorted(genap))    # [0, 2, 4, 6, 8]
print(sorted(vokal))    # ['a', 'e', 'o']
```

## Studi Kasus: Bandingkan Dua Daftar

```python
peserta_a = ["andi", "budi", "citra", "andi"]
peserta_b = ["budi", "dodi", "citra", "eka"]

set_a = set(peserta_a)
set_b = set(peserta_b)

print(sorted(set_a & set_b))    # ['budi', 'citra']
print(sorted(set_a - set_b))    # ['andi']
print(sorted(set_a | set_b))    # ['andi', 'budi', 'citra', 'dodi', 'eka']
```

## Set vs List vs Tuple

| Aspek | List | Tuple | Set |
| --- | --- | --- | --- |
| Penulisan | `[1, 2]` | `(1, 2)` | `{1, 2}` |
| Urutan | Ya | Ya | Tidak |
| Duplikat | Boleh | Boleh | Tidak |
| Bisa diubah | Ya | Tidak | Ya (kecuali `frozenset`) |
| Akses indeks | Ya | Ya | Tidak |
| Cek `in` | Lambat | Lambat | Cepat |
| Bisa jadi kunci `dict` | Tidak | Ya | Tidak (kecuali `frozenset`) |

## Kesalahan yang Sering Terjadi

* **`{}` dianggap set kosong** → itu `dict`. Pakai `set()`.
* **`TypeError: 'set' object is not subscriptable`** → set tidak punya indeks. Pakai `sorted()` atau ubah ke list dulu.
* **`KeyError` pada `remove()`** → item tidak ada. Pakai `discard()` jika tidak mau error.
* **`TypeError: unhashable type: 'list'`** → list atau dict dipakai sebagai anggota set. Pakai tuple.
* **Mengira urutan set tetap** → urutan bisa berubah. Selalu `sorted()` untuk output.
* **Lupa bahwa `|=`, `&=`, `-=`, `^=` mengubah set asli** → pakai `|`, `&`, `-`, `^` jika ingin set baru.
* **Mengira `frozenset` bisa diubah** → tidak ada `add()` atau `remove()`.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
