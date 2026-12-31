# Hash Maps

**HashMap** menyimpan data dalam pasangan *key-value* (kunci dan nilai). Kunci dipakai untuk mencari nilainya secara langsung, tanpa memeriksa data satu per satu.

Nama lain struktur data ini: **Hash Table**, **Map**, **Dictionary**, atau **Associative Array**. Di Python, bentuk siap pakainya adalah `dict`.

Contoh lengkap yang bisa langsung dijalankan ada di [02HashMaps.py](./02HashMaps.py).

## Kenapa HashMap Cepat?

HashMap memakai **fungsi hash**. Fungsi hash mengubah kunci menjadi angka, lalu angka itu dipakai sebagai indeks ke dalam tabel (*bucket*).

```text
kunci "Andi" ──hash()──▶ 1234567 ──% 8──▶ indeks 7

bucket:  0      1      2      3      4      5      6      7
        [ ]    [ ]    [ ]    [ ]    [ ]    [ ]    [ ]   ["Andi" | 80]
```

Karena indeks dihitung langsung, pencarian tidak perlu melewati elemen lain. Hasilnya `O(1)` rata-rata.

## dict di Python

`dict` adalah HashMap bawaan Python:

```python
nilai = {"Andi": 80, "Budi": 75, "Citra": 90}

print(nilai["Budi"])          # 75, O(1)
print(nilai.get("Dedi"))      # None, tidak error
print("Citra" in nilai)       # True

nilai["Dedi"] = 85            # tambah kunci baru
nilai["Budi"] = 78            # perbarui nilai
del nilai["Andi"]             # hapus pasangan

print(len(nilai))             # 3
```

| Operasi | Cara | Kompleksitas |
| --- | --- | --- |
| Simpan/ubah | `d[k] = v` | `O(1)` rata-rata |
| Ambil nilai | `d[k]` / `d.get(k)` | `O(1)` rata-rata |
| Cek kunci | `k in d` | `O(1)` rata-rata |
| Hapus | `del d[k]` / `d.pop(k)` | `O(1)` rata-rata |
| Jumlah kunci | `len(d)` | `O(1)` |
| Iterasi semua pasangan | `d.items()` | `O(n)` |

## Syarat Kunci

Kunci harus **hashable**, yaitu tidak berubah (*immutable*) dan punya `__hash__`.

| Boleh jadi kunci | Tidak boleh |
| --- | --- |
| `int`, `float`, `str`, `bool` | `list` |
| `tuple` yang isinya hashable | `dict` |
| `frozenset` | `set` |

Kunci `dict` harus unik. Menyimpan kunci yang sama akan menimpa nilai lama.

## Fungsi Hash

Untuk bilangan bulat, `hash(x) == x`. Untuk string, hasilnya angka acak yang konsisten selama satu proses Python berjalan.

```python
print(hash(10))        # 10
print(hash(14))        # 14
print(hash("Andi"))    # angka berubah tiap run
```

Indeks bucket dihitung dengan `hash(kunci) % ukuran_tabel`.

## Membuat HashMap Sendiri

HashMap sederhana butuh tiga hal: daftar bucket, fungsi hash, dan cara menangani tabrakan.

```python
class HashMap:
    def __init__(self, ukuran=8):
        self.ukuran = ukuran
        self.bucket = [[] for _ in range(ukuran)]
        self._jumlah = 0

    def _indeks(self, kunci):
        return hash(kunci) % self.ukuran
```

Setiap simpan (`__setitem__`) menghitung indeks, lalu mengisi bucket:

```python
def __setitem__(self, kunci, nilai):
    idx = self._indeks(kunci)
    for pasangan in self.bucket[idx]:
        if pasangan[0] == kunci:
            pasangan[1] = nilai   # kunci sudah ada, timpa nilainya
            return
    self.bucket[idx].append([kunci, nilai])
    self._jumlah += 1
```

Setiap ambil (`__getitem__`) mencari kunci hanya di bucket yang dituju:

```python
def __getitem__(self, kunci):
    idx = self._indeks(kunci)
    for k, v in self.bucket[idx]:
        if k == kunci:
            return v
    raise KeyError(kunci)
```

Method lain yang mengikuti pola sama: `get`, `__delitem__`, `__contains__`, `__len__`.

## Collision (Tabrakan)

**Collision** terjadi saat dua kunci berbeda masuk ke indeks bucket yang sama. Contoh: `hash(10) % 4 == 2` dan `hash(14) % 4 == 2`.

Ada dua cara umum menanganinya:

| Cara | Prinsip | Catatan |
| --- | --- | --- |
| Separate chaining | Bucket berisi list pasangan | Dipakai di contoh catatan ini |
| Open addressing | Cari bucket kosong berikutnya | Lebih hemat memori, lebih rumit |

Dengan separate chaining, bucket bisa berisi beberapa pasangan:

```text
bucket 2: [[10, "sepuluh"], [14, "empat belas"], [18, "delapan belas"]]
```

Saat mengambil `10`, program memeriksa kunci di list itu satu per satu. Jika satu bucket penuh, pencarian jadi `O(n)`.

## Resize dan Rehash

Jika tabel makin penuh, tabrakan makin sering dan pencarian melambat. Karena itu tabel diperbesar saat **load factor** melewati batas, umumnya `0.75` (jumlah item dibagi ukuran tabel).

Saat resize, semua pasangan dipindah ke tabel baru dengan indeks baru. Proses ini disebut **rehash**.

```python
def _resize(self):
    lama = self.bucket
    self.ukuran *= 2
    self.bucket = [[] for _ in range(self.ukuran)]
    self._jumlah = 0
    for isi in lama:
        for k, v in isi:
            self[k] = v
```

Resize memakan waktu `O(n)`, tetapi jarang terjadi. Rata-rata per operasi tetap `O(1)`.

## Contoh Nyata: Hitung Frekuensi

HashMap cocok untuk menghitung berapa kali sesuatu muncul:

```python
kalimat = "apel jeruk apel mangga jeruk apel"
hitungan = {}

for kata in kalimat.split():
    hitungan[kata] = hitungan.get(kata, 0) + 1

print(hitungan)                                    # {'apel': 3, 'jeruk': 2, 'mangga': 1}
print(max(hitungan, key=hitungan.get))             # apel
```

Pola ini juga dipakai di bagian Basic Dictionaries.

## HashMap vs. List

| Aspek | `list` | HashMap (`dict`) |
| --- | --- | --- |
| Cari berdasarkan kunci | `O(n)` — periksa satu-satu | `O(1)` rata-rata |
| Urutan data | Teratur sesuai indeks | Teratur sesuai urutan tambah (Python 3.7+) |
| Indeks angka | Didukung | Tidak |
| Kunci boleh dobel | Ya | Tidak |
| Contoh pakai | Daftar nilai ujian | Nilai ujian per nama |

## Kapan Pakai HashMap?

| Kebutuhan | Pilih |
| --- | --- |
| Cari data berdasarkan nama/kunci | `dict` |
| Hitung frekuensi | `dict` |
| Data unik tanpa nilai | `set` |
| Urutan indeks penting | `list` |

Jika kunci tidak berubah dan sering dicari, HashMap hampir selalu jadi pilihan terbaik.

## Kesalahan yang Sering Terjadi

* **Memakai `list` sebagai kunci `dict`** → `TypeError: unhashable type: 'list'`. Pakai `tuple` jika perlu kunci berisi banyak nilai.
* **Mengira `dict` selalu `O(1)`** → itu rata-rata. Jika hash buruk atau banyak tabrakan, satu operasi bisa jadi `O(n)`.
* **Lupa `dict.get()` untuk kunci yang mungkin tidak ada** → `d[k]` memicu `KeyError`. Pakai `d.get(k, default)`.
* **Mengira `in` memeriksa nilai** → `k in d` memeriksa **kunci**, bukan nilai.
* **Lupa resize saat membuat HashMap sendiri** → bucket makin penuh, tabrakan makin banyak, pencarian melambat.
* **Memakai kunci yang bisa berubah lalu nilainya berubah** → kunci non-hashable atau hash berubah, data tidak bisa ditemukan lagi.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
