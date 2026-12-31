"""
05SortingAlgorithm.py — contoh kode untuk catatan src/01Data&Algorithm/05SortingAlgorithm.md

Mencakup: bubble sort, selection sort, insertion sort, merge sort,
quick sort, sorted() bawaan Python (Timsort), stabilitas, dan
perbandingan kecepatan.

Jalankan dengan:
    python3 "src/01Data&Algorithm/05SortingAlgorithm.py"
"""

import random
from time import perf_counter


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Bubble sort: tukar pasangan bersebelahan
# =========================================================
judul("1. Bubble Sort")


def bubble_sort(data):
    """Salin list lalu tukar elemen bersebelahan sampai urut. O(n^2)."""
    hasil = data.copy()
    n = len(hasil)
    for i in range(n - 1):
        tukar = False
        # Elemen terbesar naik ke ujung kanan tiap putaran
        for j in range(n - 1 - i):
            if hasil[j] > hasil[j + 1]:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
                tukar = True
        if not tukar:          # tidak ada tukar -> sudah urut
            break
    return hasil


angka = [5, 2, 9, 1, 7, 3]
print("awal :", angka)
print("hasil:", bubble_sort(angka))
print("list asli tidak berubah:", angka)


# =========================================================
# 2. Selection sort: pilih nilai terkecil, taruh di depan
# =========================================================
judul("2. Selection Sort")


def selection_sort(data):
    """Cari nilai terkecil di sisa list, lalu tukar ke posisi i. O(n^2)."""
    hasil = data.copy()
    n = len(hasil)
    for i in range(n - 1):
        terkecil = i
        for j in range(i + 1, n):
            if hasil[j] < hasil[terkecil]:
                terkecil = j
        hasil[i], hasil[terkecil] = hasil[terkecil], hasil[i]
    return hasil


angka = [5, 2, 9, 1, 7, 3]
print("awal :", angka)
print("hasil:", selection_sort(angka))


# =========================================================
# 3. Insertion sort: sisipkan ke posisi yang benar
# =========================================================
judul("3. Insertion Sort")


def insertion_sort(data):
    """Seperti mengurutkan kartu di tangan. O(n^2), cepat untuk data nyaris urut."""
    hasil = data.copy()
    for i in range(1, len(hasil)):
        kunci = hasil[i]
        j = i - 1
        while j >= 0 and hasil[j] > kunci:
            hasil[j + 1] = hasil[j]
            j -= 1
        hasil[j + 1] = kunci
    return hasil


angka = [5, 2, 9, 1, 7, 3]
print("awal :", angka)
print("hasil:", insertion_sort(angka))


# =========================================================
# 4. Merge sort: pecah jadi dua, urutkan, gabung
# =========================================================
judul("4. Merge Sort")


def merge_sort(data):
    """Pecah-belajar. O(n log n), stabil, butuh memori tambahan O(n)."""
    if len(data) <= 1:                 # base case
        return data
    tengah = len(data) // 2
    kiri = merge_sort(data[:tengah])
    kanan = merge_sort(data[tengah:])
    return _merge(kiri, kanan)


def _merge(kiri, kanan):
    """Gabung dua list yang sudah terurut."""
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


angka = [5, 2, 9, 1, 7, 3]
print("awal :", angka)
print("hasil:", merge_sort(angka))


# =========================================================
# 5. Quick sort: pilih pivot, partisi kiri-kanan
# =========================================================
judul("5. Quick Sort")


def quick_sort(data):
    """Partisi dengan pivot. O(n log n) rata-rata, O(n^2) terburuk."""
    if len(data) <= 1:
        return data
    pivot = data[len(data) // 2]
    kiri = [x for x in data if x < pivot]
    tengah = [x for x in data if x == pivot]
    kanan = [x for x in data if x > pivot]
    return quick_sort(kiri) + tengah + quick_sort(kanan)


angka = [5, 2, 9, 1, 7, 3]
print("awal :", angka)
print("hasil:", quick_sort(angka))


# =========================================================
# 6. sorted() bawaan Python: Timsort
# =========================================================
judul("6. sorted() Bawaan Python (Timsort)")

data = [5, 2, 9, 1, 7, 3]
print("sorted(data)      :", sorted(data))            # list baru
print("sorted(reverse=True):", sorted(data, reverse=True))

# list.sort() mengubah list asli, tanpa salinan
data.sort()
print("data.sort()       :", data)

# Urutkan berdasarkan kunci
pasangan = [("Budi", 75), ("Andi", 90), ("Citra", 80)]
print("urut nama         :", sorted(pasangan))
print("urut nilai        :", sorted(pasangan, key=lambda x: x[1]))
print("urut nilai turun  :", sorted(pasangan, key=lambda x: x[1], reverse=True))


# =========================================================
# 7. Stabilitas: data dengan nilai sama mempertahankan urutan asal
# =========================================================
judul("7. Stabilitas")


def merge_sort_stabil(data, kunci=lambda x: x):
    """Merge sort yang menjaga urutan asal untuk nilai yang sama."""
    if len(data) <= 1:
        return data
    tengah = len(data) // 2
    kiri = merge_sort_stabil(data[:tengah], kunci)
    kanan = merge_sort_stabil(data[tengah:], kunci)
    hasil = []
    i = j = 0
    while i < len(kiri) and j < len(kanan):
        if kunci(kiri[i]) <= kunci(kanan[j]):    # <=, bukan <
            hasil.append(kiri[i])
            i += 1
        else:
            hasil.append(kanan[j])
            j += 1
    hasil.extend(kiri[i:])
    hasil.extend(kanan[j:])
    return hasil


nilai = [("Andi", 80), ("Budi", 80), ("Citra", 70), ("Dedi", 80)]
print("awal      :", nilai)
print("merge     :", merge_sort_stabil(nilai, kunci=lambda x: x[1]))
print("Timsort   :", sorted(nilai, key=lambda x: x[1]))


# =========================================================
# 8. Perbandingan kecepatan
# =========================================================
judul("8. Perbandingan Kecepatan")

random.seed(42)
data_acak = [random.randint(0, 100_000) for _ in range(2000)]
data_urut = sorted(data_acak)
data_terbalik = data_urut[::-1]


def waktu(fungsi):
    """Jalankan fungsi sekali, kembalikan waktu dalam milidetik."""
    mulai = perf_counter()
    fungsi()
    return (perf_counter() - mulai) * 1000


for nama, fungsi in [
    ("bubble_sort", bubble_sort),
    ("selection_sort", selection_sort),
    ("insertion_sort", insertion_sort),
    ("merge_sort", merge_sort),
    ("quick_sort", quick_sort),
    ("sorted()", sorted),
]:
    hasil = fungsi(data_acak)
    assert hasil == data_urut
    print(f"{nama:16s}: {waktu(lambda f=fungsi: f(data_acak)):8.3f} ms  (acak, 2000 item)")

print()
print("Data sudah urut (2000 item):")
print(f"{'insertion_sort':16s}: {waktu(lambda: insertion_sort(data_urut)):8.3f} ms")
print(f"{'bubble_sort':16s}: {waktu(lambda: bubble_sort(data_urut)):8.3f} ms")
print("Data terbalik (2000 item):")
print(f"{'insertion_sort':16s}: {waktu(lambda: insertion_sort(data_terbalik)):8.3f} ms")
print(f"{'quick_sort':16s}: {waktu(lambda: quick_sort(data_terbalik)):8.3f} ms")
