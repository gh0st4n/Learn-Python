# Sorting Algorithms

**Sorting** adalah proses menyusun data agar terurut, dari kecil ke besar atau sebaliknya.

Urutan penting: data terurut membuat pencarian seperti **binary search** jadi cepat (`O(log n)`), dan laporan lebih mudah dibaca.

Contoh lengkap yang bisa langsung dijalankan ada di [05SortingAlgorithm.py](./05SortingAlgorithm.py).

## Tiga Kelompok Algoritma

| Kelompok | Contoh | Kompleksitas |
| --- | --- | --- |
| Sederhana | Bubble, Selection, Insertion | `O(n²)` |
| Cepat, divide and conquer | Merge, Quick, Heap | `O(n log n)` |
| Tidak berbasis perbandingan | Counting, Radix, Bucket | `O(n + k)` |

Materi ini membahas empat yang paling sering dipakai: bubble, selection, insertion, merge, dan quick. Lalu `sorted()` bawaan Python.

## Bubble Sort

Bandingkan dua elemen bersebelahan. Jika urutannya salah, tukar. Ulangi sampai tidak ada tukar lagi.

```python
def bubble_sort(data):
    hasil = data.copy()
    n = len(hasil)
    for i in range(n - 1):
        tukar = False
        for j in range(n - 1 - i):
            if hasil[j] > hasil[j + 1]:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
                tukar = True
        if not tukar:
            break
    return hasil


print(bubble_sort([5, 2, 9, 1, 7, 3]))   # [1, 2, 3, 5, 7, 9]
```

Cara kerjanya untuk `[5, 2, 9, 1, 7, 3]`:

```text
putaran 1: [2, 5, 1, 7, 3, 9]   <- 9 sudah di tempat
putaran 2: [2, 1, 5, 3, 7, 9]   <- 7 sudah di tempat
putaran 3: [1, 2, 3, 5, 7, 9]   <- 3, 5, ... ikut beres
```

Kekurangan: banyak tukar, `O(n²)`. Untuk 10.000 data, langkahnya bisa sampai 100 juta.

## Selection Sort

Cari nilai terkecil di sisa list, lalu tukar ke posisi paling depan.

```python
def selection_sort(data):
    hasil = data.copy()
    n = len(hasil)
    for i in range(n - 1):
        terkecil = i
        for j in range(i + 1, n):
            if hasil[j] < hasil[terkecil]:
                terkecil = j
        hasil[i], hasil[terkecil] = hasil[terkecil], hasil[i]
    return hasil
```

Jumlah perbandingan tetap `O(n²)`, tetapi jumlah tukar lebih sedikit dari bubble sort (paling banyak `n - 1`).

## Insertion Sort

Seperti mengurutkan kartu di tangan: ambil satu kartu, sisipkan ke posisi yang benar di antara kartu yang sudah urut.

```python
def insertion_sort(data):
    hasil = data.copy()
    for i in range(1, len(hasil)):
        kunci = hasil[i]
        j = i - 1
        while j >= 0 and hasil[j] > kunci:
            hasil[j + 1] = hasil[j]
            j -= 1
        hasil[j + 1] = kunci
    return hasil
```

| Kondisi data | Kompleksitas |
| --- | --- |
| Acak | `O(n²)` |
| Sudah urut | `O(n)` — loop dalam langsung berhenti |
| Nyaris urut | Hampir `O(n)` |

Karena itu insertion sort sering dipakai untuk data kecil atau data nyaris urut.

## Merge Sort

**Divide and conquer** (pecah dan menaklukkan):

1. Pecah list jadi dua bagian sama panjang.
2. Urutkan tiap bagian dengan cara yang sama (rekursi).
3. Gabung dua bagian yang sudah urut.

```python
def merge_sort(data):
    if len(data) <= 1:                 # base case
        return data
    tengah = len(data) // 2
    kiri = merge_sort(data[:tengah])
    kanan = merge_sort(data[tengah:])
    return _merge(kiri, kanan)


def _merge(kiri, kanan):
    hasil = []
    i = j = 0
    while i < len(kiri) and j < len(kanan):
        if kiri[i] <= kanan[j]:        # <= menjaga kestabilan
            hasil.append(kiri[i])
            i += 1
        else:
            hasil.append(kanan[j])
            j += 1
    hasil.extend(kiri[i:])
    hasil.extend(kanan[j:])
    return hasil
```

| Sifat | Nilai |
| --- | --- |
| Waktu | `O(n log n)` di semua kondisi |
| Memori tambahan | `O(n)` |
| Stabil | Ya |

Pohon pemecahannya untuk 8 item: `8 → 4 → 2 → 1`, tinggi 3 = `log₂ 8`. Tiap tingkat butuh `O(n)` untuk menggabung, jadi total `O(n log n)`.

## Quick Sort

1. Pilih satu nilai sebagai **pivot**.
2. Partisi: nilai lebih kecil ke kiri, lebih besar ke kanan.
3. Urutkan kiri dan kanan dengan rekursi.

```python
def quick_sort(data):
    if len(data) <= 1:
        return data
    pivot = data[len(data) // 2]
    kiri = [x for x in data if x < pivot]
    tengah = [x for x in data if x == pivot]
    kanan = [x for x in data if x > pivot]
    return quick_sort(kiri) + tengah + quick_sort(kanan)
```

| Sifat | Nilai |
| --- | --- |
| Rata-rata | `O(n log n)` |
| Terburuk | `O(n²)` — pivot selalu nilai terkecil/terbesar |
| Memori tambahan | `O(log n)` untuk stack (versi in-place) |
| Stabil | Tidak |

Versi di atas memakai list baru agar mudah dibaca. Versi *in-place* mempartisi langsung di list yang sama.

## sorted() Bawaan Python: Timsort

Python sudah punya sorting cepat dan stabil di `sorted()` dan `list.sort()`. Algoritmanya **Timsort**, gabungan merge sort dan insertion sort.

```python
data = [5, 2, 9, 1, 7, 3]

print(sorted(data))              # list baru: [1, 2, 3, 5, 7, 9]
data.sort()                      # mengubah list asli
print(sorted(data, reverse=True))  # [9, 7, 5, 3, 2, 1]
```

Urutkan berdasarkan kunci dengan `key`:

```python
pasangan = [("Budi", 75), ("Andi", 90), ("Citra", 80)]

print(sorted(pasangan))                              # urut nama
print(sorted(pasangan, key=lambda x: x[1]))          # urut nilai
print(sorted(pasangan, key=lambda x: x[1], reverse=True))
```

| Fungsi | Efek |
| --- | --- |
| `sorted(data)` | Mengembalikan list baru, data asli tetap |
| `data.sort()` | Mengubah data asli, mengembalikan `None` |

Di kode nyata, pakai `sorted()` atau `.sort()`. Algoritma manual berguna untuk belajar dan untuk wawancara kerja.

## Stabilitas

**Stabil** artinya urutan asal dipertahankan untuk nilai yang sama.

```python
nilai = [("Andi", 80), ("Budi", 80), ("Citra", 70), ("Dedi", 80)]

print(sorted(nilai, key=lambda x: x[1]))
# [('Citra', 70), ('Andi', 80), ('Budi', 80), ('Dedi', 80)]
```

`Andi`, `Budi`, dan `Dedi` tetap dalam urutan itu. Merge sort dan Timsort stabil. Bubble dan insertion sort juga stabil. Quick sort versi di atas tidak stabil.

## Perbandingan Algoritma

| Algoritma | Terbaik | Rata-rata | Terburuk | Memori | Stabil |
| --- | --- | --- | --- | --- | --- |
| Bubble | `O(n)` | `O(n²)` | `O(n²)` | `O(1)` | Ya |
| Selection | `O(n²)` | `O(n²)` | `O(n²)` | `O(1)` | Tidak |
| Insertion | `O(n)` | `O(n²)` | `O(n²)` | `O(1)` | Ya |
| Merge | `O(n log n)` | `O(n log n)` | `O(n log n)` | `O(n)` | Ya |
| Quick | `O(n log n)` | `O(n log n)` | `O(n²)` | `O(log n)` | Tidak |
| Timsort | `O(n)` | `O(n log n)` | `O(n log n)` | `O(n)` | Ya |

## Memilih Algoritma

| Kebutuhan | Pilih |
| --- | --- |
| Kode nyata di Python | `sorted()` / `.sort()` |
| Data kecil atau nyaris urut | Insertion sort |
| Butuh stabilitas dan waktu terjamin | Merge sort |
| Kecepatan rata-rata dan hemat memori | Quick sort |
| Belajar konsep | Bubble, selection, insertion |

## Kesalahan yang Sering Terjadi

* **Mengira `data.sort()` mengembalikan list** → hasilnya `None`. Tulis `hasil = sorted(data)` atau `data.sort()` tanpa assignment.
* **Mengira bubble sort cepat karena ada `break`** → tetap `O(n²)` untuk data acak.
* **Lupa `<=` pada merge** → merge sort jadi tidak stabil.
* **Memilih pivot terburuk di quick sort** → jika data sudah urut dan pivot selalu elemen pertama, kasus jadi `O(n²)`.
* **Membandingkan tipe campuran** → `[1, "a"]` memicu `TypeError` saat diurutkan.
* **Mengira sorting manual lebih cepat dari `sorted()`** → Timsort jauh lebih cepat.
* **Lupa menyalin list sebelum sorting manual** → jika fungsi mengubah list asli, data pemanggil ikut berubah.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
