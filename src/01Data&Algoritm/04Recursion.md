# Recursion

**Rekursi** adalah teknik saat sebuah fungsi memanggil dirinya sendiri untuk menyelesaikan masalah yang lebih kecil.

Masalah besar dipecah jadi masalah kecil yang bentuknya sama. Bagian kecil itu dipecah lagi sampai mencapai kasus paling sederhana yang bisa dijawab langsung.

Contoh lengkap yang bisa langsung dijalankan ada di [04Recursion.py](./04Recursion.py).

## Dua Bagian Wajib

Setiap fungsi rekursif harus punya dua bagian:

| Bagian | Fungsi | Contoh (faktorial) |
| --- | --- | --- |
| **Base case** | Kapan berhenti | `n <= 1` → kembalikan `1` |
| **Recursive case** | Memanggil diri sendiri dengan masalah lebih kecil | `n * faktorial(n - 1)` |

Tanpa base case, fungsi memanggil dirinya terus sampai memori habis dan Python melempar `RecursionError`.

## Contoh: Faktorial

`5! = 5 × 4 × 3 × 2 × 1 = 120`.

```python
def faktorial(n):
    if n <= 1:                    # base case
        return 1
    return n * faktorial(n - 1)   # recursive case


print(faktorial(5))    # 120
```

Cara kerjanya:

```text
faktorial(4)
= 4 * faktorial(3)
= 4 * 3 * faktorial(2)
= 4 * 3 * 2 * faktorial(1)
= 4 * 3 * 2 * 1
= 24
```

## Call Stack

Setiap panggilan fungsi disimpan di **call stack** (tumpukan panggilan).

```text
faktorial(1)  -> 1
faktorial(2)  -> 2 * 1
faktorial(3)  -> 3 * 2
faktorial(4)  -> 4 * 6
faktorial(5)  -> 5 * 24 = 120
```

Fungsi turun dulu sampai base case. Setelah itu hasil dikembalikan naik dari panggilan terdalam.

Call stack terbatas. Default Python sekitar 1000 panggilan. Rekursi yang terlalu dalam melempar `RecursionError`.

## Countdown dan Jumlah List

```python
def hitung_mundur(n):
    if n <= 0:
        print("Selesai!")
        return
    print(n)
    hitung_mundur(n - 1)


hitung_mundur(3)     # 3, 2, 1, Selesai!


def jumlah_list(daftar):
    if not daftar:
        return 0
    return daftar[0] + jumlah_list(daftar[1:])


print(jumlah_list([1, 2, 3, 4]))    # 10
```

## Fibonacci: Rekursi Naif dan Memoization

Fibonacci: `0, 1, 1, 2, 3, 5, 8, 13, ...`. Setiap angka adalah jumlah dua angka sebelumnya.

```python
def fib_naif(n):
    if n <= 1:
        return n
    return fib_naif(n - 1) + fib_naif(n - 2)
```

Versi ini benar, tetapi lambat: `O(2^n)`. Fungsi menghitung ulang nilai yang sama berkali-kali. `fib(5)` memanggil `fib(3)` dua kali, `fib(2)` tiga kali.

Solusinya **memoization**: simpan hasil yang sudah dihitung.

```python
from functools import lru_cache


@lru_cache(maxsize=None)
def fib_memo(n):
    if n <= 1:
        return n
    return fib_memo(n - 1) + fib_memo(n - 2)
```

Dengan memo, setiap nilai dihitung sekali. Kompleksitasnya jadi `O(n)`.

| Versi | Kompleksitas | `fib(30)` | `fib(50)` |
| --- | --- | --- | --- |
| `fib_naif` | `O(2^n)` | lama | sangat lama |
| `fib_memo` | `O(n)` | cepat | cepat |

## Rekursi pada String: Palindrom

```python
def palindrom(teks):
    if len(teks) <= 1:               # base case
        return True
    if teks[0] != teks[-1]:          # ujung beda, sudah pasti salah
        return False
    return palindrom(teks[1:-1])     # buang ujung kiri dan kanan


print(palindrom("katak"))    # True
print(palindrom("kasur"))    # False
```

Setiap panggilan memperkecil string dua karakter. Masalah awal `n` jadi `n - 2`, jadi `O(n)` panggilan.

## Binary Search Rekursif

Binary search mencari target di list terurut dengan membuang setengah bagian tiap langkah.

```python
def binary_search(daftar, target, kiri=0, kanan=None):
    if kanan is None:
        kanan = len(daftar) - 1
    if kiri > kanan:                       # base case: tidak ketemu
        return -1
    tengah = (kiri + kanan) // 2
    if daftar[tengah] == target:
        return tengah                      # base case: ketemu
    if target < daftar[tengah]:
        return binary_search(daftar, target, kiri, tengah - 1)
    return binary_search(daftar, target, tengah + 1, kanan)


data = [1, 3, 5, 7, 9, 11, 13, 15]
print(binary_search(data, 7))    # 3
print(binary_search(data, 8))    # -1
```

Setiap langkah memotong separuh ruang pencarian. Hasilnya `O(log n)`.

## Rekursi pada Struktur Pohon

Struktur pohon (seperti BST di [03Binary-Search-Tree.md](./03Binary-Search-Tree.md)) adalah tempat rekursi paling alami. Setiap node punya subtree kiri dan kanan yang bentuknya sama.

```python
class Node:
    def __init__(self, nilai):
        self.nilai = nilai
        self.kiri = None
        self.kanan = None


def jumlah_node(node):
    if node is None:                 # base case
        return 0
    return 1 + jumlah_node(node.kiri) + jumlah_node(node.kanan)


def tinggi(node):
    if node is None:
        return 0
    return 1 + max(tinggi(node.kiri), tinggi(node.kanan))
```

Traversal inorder, preorder, dan postorder juga memakai pola yang sama.

## Rekursi vs. Iterasi

| Aspek | Rekursi | Iterasi (`for`/`while`) |
| --- | --- | --- |
| Kode | Lebih singkat untuk masalah bercabang | Lebih panjang |
| Memori | Memakai call stack | Hanya variabel loop |
| Kecepatan | Sedikit lebih lambat | Biasanya lebih cepat |
| Risiko | `RecursionError` jika dalam | Tidak ada batas panggilan |
| Cocok untuk | Pohon, graf, divide and conquer | Perhitungan sederhana, data linear |

Contoh: faktorial dengan loop.

```python
def faktorial_iteratif(n):
    hasil = 1
    for i in range(2, n + 1):
        hasil *= i
    return hasil
```

## Batas Rekursi di Python

```python
import sys

print(sys.getrecursionlimit())    # sekitar 1000
# sys.setrecursionlimit(2000)     # naikkan kalau perlu
```

Naikkan batas hanya jika perlu. Rekursi terlalu dalam berisiko menghabiskan memori.

Python tidak punya **tail call optimization** (pemanggilan di akhir fungsi tetap menambah stack). Jika rekursi sangat dalam, ubah ke iterasi.

## Kapan Pakai Rekursi?

| Kebutuhan | Pilih |
| --- | --- |
| Traversal pohon atau graf | Rekursi |
| Divide and conquer (merge sort, quick sort) | Rekursi |
| Masalah punya submasalah kecil yang sama | Rekursi (+ memo jika berulang) |
| Loop sederhana pada list | Iterasi |
| Rekursi sangat dalam | Iterasi |

## Kesalahan yang Sering Terjadi

* **Lupa base case** → `RecursionError`. Fungsi memanggil diri terus tanpa berhenti.
* **Base case ada tetapi tidak pernah kena** → sama seperti lupa. Pastikan input selalu mendekati base case.
* **Lupa `return` pada recursive case** → hasil jadi `None`. `return n * faktorial(n - 1)`, bukan `n * faktorial(n - 1)`.
* **Rekursi tanpa memo untuk masalah berulang** → Fibonacci naif jadi `O(2^n)`.
* **Mengira Python punya tail call optimization** → tidak. Stack tetap bertambah.
* **Menaikkan `setrecursionlimit` terlalu besar** → risiko crash karena memori habis.
* **Rekursi dengan slicing `daftar[1:]` untuk data sangat besar** → setiap panggilan menyalin list. Pakai indeks jika perlu cepat.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
