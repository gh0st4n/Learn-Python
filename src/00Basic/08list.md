# Lists (Daftar)

**List** adalah tipe data untuk menyimpan banyak nilai dalam satu variabel, berurutan, dan boleh berisi tipe apa pun. List ditulis dengan tanda kurung siku `[]`, dan setiap nilai dipisahkan koma.

Berbeda dengan string, list bersifat **mutable**: isinya bisa diubah, ditambah, atau dihapus setelah dibuat.

Contoh lengkap yang bisa langsung dijalankan ada di [08list.py](./08list.py).

## Membuat List

| Cara | Contoh | Hasil |
| --- | --- | --- |
| Kurung siku | `[1, 2, 3]` | list tiga angka |
| `list()` | `list("abc")` | `['a', 'b', 'c']` |
| `list(range(3))` | — | `[0, 1, 2]` |
| Kosong | `[]` atau `list()` | list kosong |
| Campuran | `[1, "dua", 3.0, True]` | boleh tipe berbeda |

```python
angka = [10, 20, 30]
buah = ["Apel", "Anggur", "Semangka"]
kosong = []
campur = [1, "dua", 3.5, True]

print(angka, buah, kosong, campur)
print(type(angka))      # <class 'list'>
```

List juga boleh berisi list lain (*nested*).

```python
matriks = [[1, 2], [3, 4]]
print(matriks[1][0])    # 3
```

## Panjang, Indeks, dan Slicing

Aturannya sama seperti string: indeks mulai dari `0`, indeks negatif dari belakang, dan slicing `[mulai:selesai:langkah]` tidak mengambil indeks `selesai`.

```python
buah = ["Apel", "Anggur", "Semangka", "Mangga"]

print(len(buah))        # 4
print(buah[0])          # Apel
print(buah[-1])         # Mangga
print(buah[1:3])        # ['Anggur', 'Semangka']
print(buah[::-1])       # ['Mangga', 'Semangka', 'Anggur', 'Apel']
```

```
 Apel  Anggur  Semangka  Mangga
   0      1        2        3
  -4     -3       -2       -1
```

## Mengubah Isi List

Karena *mutable*, satu item bisa diganti langsung lewat indeks. Ini yang **tidak** bisa dilakukan pada string.

```python
buah = ["Apel", "Anggur", "Semangka"]

buah[1] = "Jeruk"
print(buah)             # ['Apel', 'Jeruk', 'Semangka']

buah[0:2] = ["Nanas", "Pisang"]
print(buah)             # ['Nanas', 'Pisang', 'Semangka']
```

## Menambah Item

| Metode | Kegunaan |
| --- | --- |
| `append(x)` | Tambah satu item di akhir |
| `insert(i, x)` | Sisipkan di posisi `i` |
| `extend(iterable)` | Tambah banyak item dari data lain |
| `+` | Gabung dua list jadi list baru |

```python
buah = ["Apel"]

buah.append("Anggur")
print(buah)             # ['Apel', 'Anggur']

buah.insert(1, "Nanas")
print(buah)             # ['Apel', 'Nanas', 'Anggur']

buah.extend(["Semangka", "Mangga"])
print(buah)             # ['Apel', 'Nanas', 'Anggur', 'Semangka', 'Mangga']

gabung = buah + ["Jeruk"]
print(gabung)
```

Perhatikan beda `append()` dan `extend()`: `append([1, 2])` menambah **satu** item berupa list, sedangkan `extend([1, 2])` menambah **dua** item.

## Menghapus Item

| Metode | Kegunaan |
| --- | --- |
| `remove(x)` | Hapus nilai `x` pertama, error jika tidak ada |
| `pop()` | Ambil dan hapus item terakhir |
| `pop(i)` | Ambil dan hapus item indeks `i` |
| `clear()` | Kosongkan list |
| `del list[i]` | Hapus item indeks `i` |

```python
buah = ["Apel", "Anggur", "Semangka"]

buah.remove("Anggur")
print(buah)             # ['Apel', 'Semangka']

terakhir = buah.pop()
print(terakhir, buah)   # Semangka ['Apel']

buah.clear()
print(buah)             # []
```

`pop()` mengembalikan nilai yang dihapus, jadi hasilnya bisa disimpan. `remove()` tidak mengembalikan apa pun.

## Mencari dan Menghitung

| Metode | Kegunaan |
| --- | --- |
| `index(x)` | Posisi pertama `x`, error jika tidak ada |
| `count(x)` | Berapa kali `x` muncul |
| `x in list` | Cek keberadaan, hasil `True`/`False` |

```python
angka = [1, 2, 2, 3, 2]

print(angka.index(2))   # 1
print(angka.count(2))   # 3
print(3 in angka)       # True
print(9 in angka)       # False
```

Untuk mencari nilai yang belum tentu ada, pakai `in` dulu supaya tidak kena `ValueError`.

## Mengurutkan dan Membalik

| Metode | Kegunaan |
| --- | --- |
| `sort()` | Urut naik, ubah list asli |
| `sort(reverse=True)` | Urut turun |
| `reverse()` | Balik urutan, ubah list asli |
| `sorted()` | Urut, hasil list baru |
| `reversed()` | Balik, hasil iterator |

```python
angka = [3, 1, 4, 2]

angka.sort()
print(angka)                # [1, 2, 3, 4]

angka.sort(reverse=True)
print(angka)                # [4, 3, 2, 1]

angka.reverse()
print(angka)                # [1, 2, 3, 4]

print(sorted([3, 1, 2]))    # [1, 2, 3], list asli tidak berubah
```

`sort()` tidak bisa membandingkan tipe berbeda. `[1, "dua"].sort()` memicu `TypeError`.

## Menyalin List

`list_b = list_a` **tidak** menyalin. Kedua variabel menunjuk ke objek yang sama. Pakai `copy()` atau slicing `[:]` untuk salinan baru.

```python
a = [1, 2, 3]
b = a           # objek sama
c = a.copy()    # salinan baru

b.append(4)
print(a)        # [1, 2, 3, 4]

c.append(9)
print(a)        # [1, 2, 3, 4] (tidak ikut berubah)
print(c)        # [1, 2, 3, 9]
```

Salinan ini dangkal (*shallow copy*): list di dalam list masih dipakai bersama.

## Operator pada List

| Operator | Contoh | Hasil |
| --- | --- | --- |
| `+` | `[1, 2] + [3]` | `[1, 2, 3]` |
| `*` | `[0] * 3` | `[0, 0, 0]` |

```python
print([1, 2] + [3, 4])      # [1, 2, 3, 4]
print(["x"] * 3)            # ['x', 'x', 'x']
```

Hati-hati dengan `*` pada list bersarang. `[[0] * 2] * 2` membuat dua baris yang **saling terkait**, karena objek dalamnya sama.

```python
salah = [[0] * 2] * 2
salah[0][0] = 9
print(salah)                # [[9, 0], [9, 0]]

benar = [[0] * 2 for _ in range(2)]
benar[0][0] = 9
print(benar)                # [[9, 0], [0, 0]]
```

## Mengulang List

```python
buah = ["Apel", "Anggur"]

for item in buah:
    print(item)

for i, item in enumerate(buah, start=1):
    print(i, item)
```

## List Comprehension (Ringkas)

Cara singkat membuat list baru dari data lain.

```python
angka = [1, 2, 3, 4, 5]

print([n * 2 for n in angka])           # [2, 4, 6, 8, 10]
print([n for n in angka if n % 2 == 0]) # [2, 4]
```

## Ringkasan Metode

| Metode | Mengubah list? | Hasil |
| --- | --- | --- |
| `append` | Ya | `None` |
| `extend` | Ya | `None` |
| `insert` | Ya | `None` |
| `remove` | Ya | `None` |
| `pop` | Ya | item yang dihapus |
| `sort` | Ya | `None` |
| `reverse` | Ya | `None` |
| `index` | Tidak | indeks |
| `count` | Tidak | jumlah |
| `copy` | Tidak | list baru |

## Kesalahan yang Sering Terjadi

* **`IndexError: list index out of range`** → indeks melewati panjang list. Slicing aman, pengindeksan tidak.
* **`ValueError: x is not in list`** → `remove()` atau `index()` mencari nilai yang tidak ada. Cek dengan `in`.
* **`TypeError: 'list' object is not callable`** → variabel bernama `list`. Ganti namanya.
* **Mengira `a = b` menyalin list** → itu hanya memberi nama kedua pada objek yang sama. Pakai `.copy()`.
* **`[[0] * 2] * 2`** → baris saling terkait. Buat dengan loop atau comprehension.
* **Mengubah list saat diulang** → item bisa terlewat. Ulangi salinannya: `for x in data[:]:`.
* **Lupa `sort()` mengubah list asli** → pakai `sorted()` jika list asli harus tetap.
* **`append` list ke dalam list** → untuk menggabung isi, pakai `extend()`, bukan `append()`.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
