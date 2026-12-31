"""
04Recursion.py — contoh kode untuk catatan src/01Data&Algorithm/04Recursion.md

Mencakup: faktorial, countdown, jumlah list, Fibonacci (naif vs memo),
palindrom, binary search rekursif, traversal pohon, dan batas rekursi.

Jalankan dengan:
    python3 "src/01Data&Algorithm/04Recursion.py"
"""

from functools import lru_cache
from time import perf_counter


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Faktorial: base case dan recursive case
# =========================================================
judul("1. Faktorial")


def faktorial(n):
    """n! = n * (n-1) * ... * 1. Base case: n <= 1 -> 1."""
    if n <= 1:              # base case
        return 1
    return n * faktorial(n - 1)   # recursive case


for n in range(1, 7):
    print(f"{n}! = {faktorial(n)}")


# Cara memvisualkan turunnya pemanggilan
def faktorial_jejak(n, kedalaman=0):
    """Sama seperti faktorial, tapi cetak setiap panggilan."""
    print("  " * kedalaman + f"faktorial({n})")
    if n <= 1:              # base case
        print("  " * kedalaman + f"-> kembali 1")
        return 1
    hasil = n * faktorial_jejak(n - 1, kedalaman + 1)
    print("  " * kedalaman + f"-> kembali {hasil}")
    return hasil


print("\njejak faktorial(4):")
print("hasil:", faktorial_jejak(4))


# =========================================================
# 2. Countdown dan jumlah list
# =========================================================
judul("2. Countdown dan Jumlah List")


def hitung_mundur(n):
    """Cetak n sampai 1."""
    if n <= 0:              # base case
        print("Selesai!")
        return
    print(n)
    hitung_mundur(n - 1)    # recursive case


hitung_mundur(5)


def jumlah_list(daftar):
    """Jumlahkan isi list tanpa loop."""
    if not daftar:          # base case: list kosong
        return 0
    return daftar[0] + jumlah_list(daftar[1:])   # recursive case


print("jumlah_list([1, 2, 3, 4, 5]):", jumlah_list([1, 2, 3, 4, 5]))
print("jumlah_list([]):", jumlah_list([]))


# =========================================================
# 3. Fibonacci: naif vs memo
# =========================================================
judul("3. Fibonacci: Naif vs Memo")

# Naif: O(2^n), menghitung ulang banyak nilai yang sama
def fib_naif(n):
    if n <= 1:
        return n
    return fib_naif(n - 1) + fib_naif(n - 2)


# Memo: simpan hasil yang sudah dihitung, O(n)
@lru_cache(maxsize=None)
def fib_memo(n):
    if n <= 1:
        return n
    return fib_memo(n - 1) + fib_memo(n - 2)


print("fib_naif(10):", fib_naif(10))       # 55
print("fib_memo(10):", fib_memo(10))       # 55
print("fib_memo(50):", fib_memo(50))       # 12586269025


def waktu(fungsi):
    """Jalankan fungsi sekali, kembalikan waktu dalam milidetik."""
    mulai = perf_counter()
    fungsi()
    return (perf_counter() - mulai) * 1000


print(f"naif(30) : {waktu(lambda: fib_naif(30)):.2f} ms  (O(2^n))")
fib_memo.cache_clear()
print(f"memo(30) : {waktu(lambda: fib_memo(30)):.3f} ms  (O(n))")


# =========================================================
# 4. Rekursi pada string: palindrom
# =========================================================
judul("4. Palindrom")


def palindrom(teks):
    """True jika teks sama dibaca depan-belakang."""
    if len(teks) <= 1:                 # base case
        return True
    if teks[0] != teks[-1]:            # sudah pasti bukan palindrom
        return False
    return palindrom(teks[1:-1])       # buang ujung kiri dan kanan


for kata in ["kasur", "katak", "malam", "python"]:
    print(f"{kata:8s}: {palindrom(kata)}")


# =========================================================
# 5. Binary search rekursif
# =========================================================
judul("5. Binary Search Rekursif")


def binary_search(daftar, target, kiri=0, kanan=None):
    """Cari target di list terurut. Kembalikan indeks atau -1."""
    if kanan is None:
        kanan = len(daftar) - 1
    if kiri > kanan:                   # base case: tidak ketemu
        return -1
    tengah = (kiri + kanan) // 2
    if daftar[tengah] == target:
        return tengah                  # base case: ketemu
    if target < daftar[tengah]:
        return binary_search(daftar, target, kiri, tengah - 1)
    return binary_search(daftar, target, tengah + 1, kanan)


data = [1, 3, 5, 7, 9, 11, 13, 15]
print("data   :", data)
print("cari 7 :", binary_search(data, 7))     # 3
print("cari 1 :", binary_search(data, 1))     # 0
print("cari 8 :", binary_search(data, 8))     # -1


# =========================================================
# 6. Rekursi pada pohon
# =========================================================
judul("6. Rekursi pada Pohon")

class Node:
    def __init__(self, nilai):
        self.nilai = nilai
        self.kiri = None
        self.kanan = None


akar = Node(8)
akar.kiri = Node(3)
akar.kanan = Node(10)
akar.kiri.kiri = Node(1)
akar.kiri.kanan = Node(6)


def jumlah_node(node):
    """Hitung semua node di subtree."""
    if node is None:
        return 0
    return 1 + jumlah_node(node.kiri) + jumlah_node(node.kanan)


def tinggi(node):
    """Tinggi subtree. Kosong = 0, satu node = 1."""
    if node is None:
        return 0
    return 1 + max(tinggi(node.kiri), tinggi(node.kanan))


def inorder(node):
    """Kiri -> node -> kanan. Untuk BST hasilnya terurut naik."""
    if node is None:
        return []
    return inorder(node.kiri) + [node.nilai] + inorder(node.kanan)


print("jumlah node :", jumlah_node(akar))      # 5
print("tinggi      :", tinggi(akar))           # 3
print("inorder     :", inorder(akar))          # [1, 3, 6, 8, 10]


# =========================================================
# 7. Batas rekursi dan RecursionError
# =========================================================
judul("7. Batas Rekursi")

import sys

print("batas default:", sys.getrecursionlimit())


def turun(n):
    """Fungsi tanpa base case yang benar -> RecursionError."""
    return turun(n - 1)


try:
    turun(0)
except RecursionError:
    print("RecursionError: panggilan terlalu dalam, base case tidak pernah kena")

# Naikkan batas kalau benar-benar perlu, tetapi jangan berlebihan
# sys.setrecursionlimit(2000)


# =========================================================
# 8. Rekursi vs iterasi: faktorial
# =========================================================
judul("8. Rekursi vs Iterasi")

def faktorial_iteratif(n):
    """Versi loop. Tidak memakai call stack tambahan."""
    hasil = 1
    for i in range(2, n + 1):
        hasil *= i
    return hasil


print("rekursif (10):", faktorial(10))
print("iteratif (10):", faktorial_iteratif(10))
print("sama?        :", faktorial(10) == faktorial_iteratif(10))
print(f"waktu rekursif: {waktu(lambda: faktorial(400)):.3f} ms")
print(f"waktu iteratif: {waktu(lambda: faktorial_iteratif(400)):.3f} ms")
