# Binary Search Tree

**Binary Search Tree (BST)** adalah pohon biner dengan satu aturan urutan:

* Semua nilai di **subtree kiri** lebih kecil dari node.
* Semua nilai di **subtree kanan** lebih besar dari node.

Aturan ini berlaku untuk setiap node, bukan hanya akar. Karena itu pencarian bisa langsung memilih kiri atau kanan, tanpa memeriksa semua node.

Contoh lengkap yang bisa langsung dijalankan ada di [03Binary-Search-Tree.py](./03Binary-Search-Tree.py).

## Bentuk Pohon

```text
          8
        /   \
       3     10
      / \      \
     1   6      14
        / \     /
       4   7   13
```

Setiap kotak adalah **node**. Node paling atas disebut **akar** (*root*). Node tanpa anak disebut **daun** (*leaf*).

Untuk mencari `6` mulai dari akar `8`:

1. `6 < 8` → ke kiri ke `3`.
2. `6 > 3` → ke kanan ke `6`. Ketemu.

Hanya 3 langkah, bukan 9.

## Istilah Penting

| Istilah | Arti |
| --- | --- |
| Akar (*root*) | Node paling atas, tidak punya induk |
| Daun (*leaf*) | Node tanpa anak |
| Tinggi (*height*) | Jumlah node terpanjang dari akar ke daun |
| Kedalaman (*depth*) | Jarak node dari akar |
| Subtree | Pohon kecil di bawah sebuah node |

## Node di Python

Setiap node BST butuh tiga hal: nilai, anak kiri, anak kanan.

```python
class Node:
    """Satu node BST: nilai, anak kiri, anak kanan."""

    def __init__(self, nilai):
        self.nilai = nilai
        self.kiri = None
        self.kanan = None


akar = Node(8)
akar.kiri = Node(3)
akar.kanan = Node(10)

print(akar.nilai)        # 8
print(akar.kiri.nilai)   # 3
print(akar.kiri.kiri)    # None
```

## Insert

Insert berjalan seperti search. Bandingkan nilai baru dengan node, lalu turun ke kiri atau kanan sampai menemukan tempat kosong.

```python
def insert(self, nilai):
    if self.akar is None:
        self.akar = Node(nilai)
        return
    sekarang = self.akar
    while True:
        if nilai < sekarang.nilai:
            if sekarang.kiri is None:
                sekarang.kiri = Node(nilai)
                return
            sekarang = sekarang.kiri
        elif nilai > sekarang.nilai:
            if sekarang.kanan is None:
                sekarang.kanan = Node(nilai)
                return
            sekarang = sekarang.kanan
        else:
            return   # nilai sudah ada
```

BST biasanya tidak menyimpan nilai dobel. Nilai yang sama diabaikan.

## Search

```python
def search(self, nilai):
    sekarang = self.akar
    while sekarang is not None:
        if nilai == sekarang.nilai:
            return True
        if nilai < sekarang.nilai:
            sekarang = sekarang.kiri
        else:
            sekarang = sekarang.kanan
    return False
```

Di pohon seimbang, setiap langkah membuang setengah kemungkinan. Hasilnya `O(log n)`.

## Min, Max, dan Tinggi

| Operasi | Cara | Kompleksitas |
| --- | --- | --- |
| `min()` | Jalan ke kiri sampai ujung | `O(log n)` rata-rata |
| `max()` | Jalan ke kanan sampai ujung | `O(log n)` rata-rata |
| `tinggi()` | Hitung jalur terpanjang ke daun | `O(n)` |

Tinggi pohon kosong = `0`. Tinggi pohon dengan satu node = `1`.

```python
def tinggi(self):
    def hitung(node):
        if node is None:
            return 0
        return 1 + max(hitung(node.kiri), hitung(node.kanan))

    return hitung(self.akar)
```

## Traversal: Urutan Mengunjungi Node

Ada empat cara umum:

| Traversal | Urutan | Kegunaan |
| --- | --- | --- |
| Inorder | kiri → node → kanan | Menghasilkan data BST **terurut naik** |
| Preorder | node → kiri → kanan | Menyalin pohon |
| Postorder | kiri → kanan → node | Menghapus pohon |
| Level order | per tingkat, atas ke bawah | Menampilkan bentuk pohon |

Hasil untuk pohon di atas:

```text
inorder      : [1, 3, 4, 6, 7, 8, 10, 13, 14]
preorder     : [8, 3, 1, 6, 4, 7, 10, 14, 13]
postorder    : [1, 4, 7, 6, 3, 13, 14, 10, 8]
level order  : [8, 3, 10, 1, 6, 14, 4, 7, 13]
```

Inorder ditulis dengan rekursi sederhana:

```python
def inorder(node):
    if node is None:
        return []
    return inorder(node.kiri) + [node.nilai] + inorder(node.kanan)
```

**Level order** memakai queue. Node diambil dari depan antrean, lalu anak kiri dan kanannya masuk ke belakang.

## Delete: Tiga Kasus

Menghapus node harus menjaga aturan urutan tetap benar. Ada tiga kasus:

| Kasus | Node yang dihapus | Cara |
| --- | --- | --- |
| 1 | Daun (tanpa anak) | Hapus langsung |
| 2 | Satu anak | Anak menggantikan posisi node |
| 3 | Dua anak | Ganti dengan **penerus inorder** (nilai terkecil di subtree kanan), lalu hapus penerus itu |

```python
def _delete(node, nilai):
    if node is None:
        return None
    if nilai < node.nilai:
        node.kiri = _delete(node.kiri, nilai)
    elif nilai > node.nilai:
        node.kanan = _delete(node.kanan, nilai)
    else:
        if node.kiri is None and node.kanan is None:
            return None                       # kasus 1
        if node.kiri is None:
            return node.kanan                 # kasus 2
        if node.kanan is None:
            return node.kiri                  # kasus 2
        pengganti = node.kanan                # kasus 3
        while pengganti.kiri is not None:
            pengganti = pengganti.kiri
        node.nilai = pengganti.nilai
        node.kanan = _delete(node.kanan, pengganti.nilai)
    return node
```

## BST Tidak Seimbang

Kecepatan `O(log n)` hanya berlaku jika pohon **seimbang** (kiri dan kanan sama tinggi).

Jika data masuk berurutan, pohon menjadi rantai miring:

```text
insert 1, 2, 3, 4, 5, 6, 7

1
 \
  2
   \
    3
     \
      4
```

Tingginya `7` untuk `7` node. Pencarian jadi `O(n)`, sama lambatnya dengan list.

| Bentuk pohon | Tinggi | Search |
| --- | --- | --- |
| Seimbang (7 node) | 3 | `O(log n)` |
| Miring (7 node) | 7 | `O(n)` |

Solusinya pohon yang bisa menyeimbangkan diri, seperti AVL Tree dan Red-Black Tree. Python tidak punya BST bawaan.

## BST vs. List vs. HashMap

| Aspek | `list` | BST | `dict` |
| --- | --- | --- | --- |
| Cari nilai | `O(n)` | `O(log n)` rata-rata | `O(1)` rata-rata |
| Data terurut otomatis | Tidak | Ya (inorder) | Tidak (urutan tambah) |
| Range query (`10..20`) | `O(n)` | `O(log n + k)` | Tidak cocok |
| Terburuk | `O(n)` | `O(n)` jika miring | `O(n)` jika banyak tabrakan |

## Kapan Pakai BST?

| Kebutuhan | Pilih |
| --- | --- |
| Cari nilai dengan urutan terjaga | BST (atau `bisect` pada list terurut) |
| Cari berdasarkan kunci, tanpa urutan | `dict` |
| Ambil range nilai | BST |
| Data sering tambah dan hapus, urutan penting | BST seimbang |

## Kesalahan yang Sering Terjadi

* **Memakai `insert` data terurut** → pohon miring dan operasi jadi `O(n)`.
* **Lupa mengembalikan node saat delete** → subtree hilang. `node.kiri = _delete(...)` wajib menyimpan hasilnya.
* **Menghapus node dua anak dengan hanya menebak pengganti** → harus penerus inorder (min di kanan) atau pendahulu (max di kiri), bukan anak sembarang.
* **Mengira inorder selalu urut untuk pohon sembarang** → hanya untuk **BST**.
* **Lupa cek `node is None`** → `AttributeError: 'NoneType' object has no attribute 'nilai'`.
* **Menyimpan nilai dobel tanpa aturan** → tentukan di awal: abaikan, atau simpan hitungan di node.
* **Mengira BST lebih cepat dari `dict`** → untuk cari satu kunci, `dict` (`O(1)`) lebih cepat. BST unggul saat butuh data terurut atau range.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
