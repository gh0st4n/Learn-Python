# Loops (Perulangan)

**Loop** menjalankan blok kode berulang kali. Python punya dua jenis: `for` untuk mengulang sejumlah data, dan `while` untuk mengulang selama kondisi masih `True`.

Seperti `if`, blok loop ditentukan oleh **indentasi** (4 spasi) dan diakhiri tanda titik dua `:`.

Contoh lengkap yang bisa langsung dijalankan ada di [07loop.py](./07loop.py).

## Bentuk Umum

```python
for item in data:
    # jalan untuk setiap item

while kondisi:
    # jalan selama kondisi True
```

| Jenis | Pakai saat |
| --- | --- |
| `for` | Jumlah perulangan diketahui, atau mengulang isi data |
| `while` | Perulangan bergantung pada kondisi yang berubah |

## `for` Loop

`for` mengambil satu per satu isi data (*iterable*): `list`, `tuple`, `str`, `dict`, `set`, dan `range`.

```python
buah = ["Apel", "Anggur", "Semangka"]

for item in buah:
    print(item)
# Apel
# Anggur
# Semangka
```

String juga bisa diulang, dan setiap perulangan memberi satu karakter.

```python
for huruf in "ABC":
    print(huruf)
# A
# B
# C
```

## `range()`

`range()` membuat urutan angka tanpa menyimpan semuanya di memori.

| Bentuk | Hasil |
| --- | --- |
| `range(5)` | `0, 1, 2, 3, 4` |
| `range(1, 5)` | `1, 2, 3, 4` |
| `range(0, 10, 2)` | `0, 2, 4, 6, 8` |
| `range(5, 0, -1)` | `5, 4, 3, 2, 1` |

```python
for i in range(3):
    print(i)          # 0, 1, 2

for i in range(1, 4):
    print(i)          # 1, 2, 3

for i in range(10, 0, -2):
    print(i)          # 10, 8, 6, 4, 2
```

Batas akhir `range()` **tidak** ikut. `range(5)` berhenti di `4`.

## `while` Loop

`while` mengecek kondisi sebelum setiap putaran. Jika kondisi langsung `False`, blok tidak jalan sama sekali.

```python
hitung = 0

while hitung < 3:
    print("hitung:", hitung)
    hitung += 1
# hitung: 0
# hitung: 1
# hitung: 2
```

**Penting:** ubah variabel kondisi di dalam loop (`hitung += 1`). Jika tidak, loop berjalan tanpa henti.

## `break` dan `continue`

| Perintah | Kegunaan |
| --- | --- |
| `break` | Keluar dari loop sekarang juga |
| `continue` | Lewati putaran ini, lanjut ke putaran berikutnya |
| `pass` | Tidak melakukan apa pun (isi blok kosong) |

```python
for i in range(10):
    if i == 3:
        break
    print(i)        # 0, 1, 2

for i in range(5):
    if i % 2 == 0:
        continue
    print(i)        # 1, 3
```

`break` hanya keluar dari loop **terdekat**, bukan semua loop.

## `else` pada Loop

Python punya fitur yang jarang ada di bahasa lain: `else` setelah loop. Blok ini jalan jika loop **selesai normal**, dan **tidak** jalan jika dihentikan `break`.

```python
cari = "Mangga"
buah = ["Apel", "Anggur", "Semangka"]

for item in buah:
    if item == cari:
        print("Ketemu:", item)
        break
else:
    print(cari, "tidak ada di daftar")
# Mangga tidak ada di daftar
```

Cara ini lebih rapi daripada memakai variabel penanda (*flag*).

## Loop Bersarang (Nested)

Loop di dalam loop. Loop dalam selesai penuh untuk setiap satu putaran loop luar.

```python
for i in range(1, 4):
    for j in range(1, 4):
        print(i, "x", j, "=", i * j)
```

Total putaran = jumlah luar × jumlah dalam. Loop bersarang dalam membuat program lambat, jadi pakai hanya jika perlu.

## `enumerate()` dan `zip()`

`enumerate()` memberi indeks dan nilai sekaligus.

```python
buah = ["Apel", "Anggur"]

for i, item in enumerate(buah):
    print(i, item)      # 0 Apel / 1 Anggur

for i, item in enumerate(buah, start=1):
    print(i, item)      # 1 Apel / 2 Anggur
```

`zip()` menjalankan dua data secara paralel. Panjang hasil mengikuti data yang paling pendek.

```python
nama = ["Budi", "Andi", "Citra"]
umur = [20, 21]

for n, u in zip(nama, umur):
    print(n, u)         # Budi 20 / Andi 21
```

## Mengulang `dict`

| Cara | Hasil |
| --- | --- |
| `for k in data:` | kunci saja |
| `for k in data.keys():` | kunci saja |
| `for v in data.values():` | nilai saja |
| `for k, v in data.items():` | kunci dan nilai |

```python
siswa = {"Budi": 85, "Andi": 90}

for nama, nilai in siswa.items():
    print(nama, "->", nilai)
# Budi -> 85
# Andi -> 90
```

Jangan menambah atau menghapus isi `dict` saat sedang diulang. Itu memicu `RuntimeError`. Ulangi salinannya: `for k in list(data):`.

## Fungsi Bantu Lain

| Fungsi | Kegunaan |
| --- | --- |
| `reversed(data)` | Ulang dari belakang |
| `sorted(data)` | Ulang urut naik |
| `sum(data)` | Jumlah semua angka |
| `max()` / `min()` | Nilai terbesar / terkecil |

```python
for n in reversed([1, 2, 3]):
    print(n)        # 3, 2, 1

for n in sorted([3, 1, 2]):
    print(n)        # 1, 2, 3
```

## Loop dengan Input Pengguna

Pola umum: ulang sampai input benar.

```python
while True:
    teks = "stop"          # ganti dengan input("Perintah: ")
    if teks == "stop":
        break
    print("Perintah:", teks)
```

`while True` adalah *infinite loop* yang sengaja dipakai. Selalu sediakan jalan keluar dengan `break`.

## Kesalahan yang Sering Terjadi

* **Infinite loop** → variabel kondisi tidak pernah berubah. Tekan `Ctrl+C` untuk berhenti.
* **`IndentationError`** → isi loop kosong atau spasi tidak konsisten. Pakai 4 spasi, jangan campur tab.
* **`SyntaxError` karena lupa titik dua** → `for ...:` dan `while ...:` harus diakhiri `:`.
* **`TypeError: 'int' object is not iterable`** → menulis `for i in 5:`. Pakai `range(5)`.
* **Mengubah list saat diulang** → item bisa terlewat. Ulangi salinannya: `for x in data[:]:`.
* **`RuntimeError: dictionary changed size during iteration`** → sama, ulangi `list(data)`.
* **Mengira `else` loop jalan setelah `break`** → `else` hanya jalan jika loop selesai tanpa `break`.
* **Loop terlalu dalam** → ratakan dengan fungsi, `and`, atau `continue` lebih awal.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
