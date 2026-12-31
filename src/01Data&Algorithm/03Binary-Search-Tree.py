"""
03Binary-Search-Tree.py — contoh kode untuk catatan src/01Data&Algorithm/03Binary-Search-Tree.md

Mencakup: Node, BST insert, search, traversal (inorder, preorder,
postorder, level order), min/max, height, delete (3 kasus),
BST tidak seimbang, dan perbandingan kecepatan.

Jalankan dengan:
    python3 "src/01Data&Algorithm/03Binary-Search-Tree.py"
"""

from collections import deque
from time import perf_counter


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Node: satu nilai dan dua penunjuk anak
# =========================================================
judul("1. Node")

class Node:
    """Satu node BST: nilai, anak kiri, anak kanan."""

    def __init__(self, nilai):
        self.nilai = nilai
        self.kiri = None
        self.kanan = None


akar = Node(8)
akar.kiri = Node(3)
akar.kanan = Node(10)

print("akar          :", akar.nilai)            # 8
print("anak kiri     :", akar.kiri.nilai)        # 3
print("anak kanan    :", akar.kanan.nilai)       # 10
print("kiri punya anak?", akar.kiri.kiri)         # None


# =========================================================
# 2. Binary Search Tree: insert dan search
# =========================================================
judul("2. BST: Insert dan Search")


class BST:
    """Binary Search Tree. Kiri < node < kanan."""

    def __init__(self, iterable=None):
        self.akar = None
        if iterable is not None:
            for nilai in iterable:
                self.insert(nilai)

    def insert(self, nilai):
        """Tambah nilai. O(log n) jika seimbang, O(n) jika miring."""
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
                return   # nilai sudah ada, tidak disimpan dobel

    def search(self, nilai):
        """Cari nilai. O(log n) rata-rata, O(n) terburuk."""
        sekarang = self.akar
        while sekarang is not None:
            if nilai == sekarang.nilai:
                return True
            if nilai < sekarang.nilai:
                sekarang = sekarang.kiri
            else:
                sekarang = sekarang.kanan
        return False

    def __contains__(self, nilai):
        return self.search(nilai)

    def max(self):
        """Nilai terbesar: jalan ke kanan sampai ujung."""
        if self.akar is None:
            return None
        sekarang = self.akar
        while sekarang.kanan is not None:
            sekarang = sekarang.kanan
        return sekarang.nilai

    def min(self):
        """Nilai terkecil: jalan ke kiri sampai ujung."""
        if self.akar is None:
            return None
        sekarang = self.akar
        while sekarang.kiri is not None:
            sekarang = sekarang.kiri
        return sekarang.nilai

    def tinggi(self):
        """Tinggi pohon. Pohon kosong = 0, satu node = 1."""

        def hitung(node):
            if node is None:
                return 0
            return 1 + max(hitung(node.kiri), hitung(node.kanan))

        return hitung(self.akar)


tree = BST([8, 3, 10, 1, 6, 14, 4, 7, 13])

print("nilai        : [8, 3, 10, 1, 6, 14, 4, 7, 13]")
print("cari 6       :", tree.search(6))        # True
print("cari 5       :", tree.search(5))        # False
print("13 in tree   :", 13 in tree)           # True
print("min / max    :", tree.min(), "/", tree.max())
print("tinggi       :", tree.tinggi())


# =========================================================
# 3. Traversal: urutan kunjungan node
# =========================================================
judul("3. Traversal")

def inorder(node):
    """Kiri -> node -> kanan. Hasil BST selalu terurut naik."""
    if node is None:
        return []
    return inorder(node.kiri) + [node.nilai] + inorder(node.kanan)


def preorder(node):
    """Node -> kiri -> kanan. Cocok untuk menyalin pohon."""
    if node is None:
        return []
    return [node.nilai] + preorder(node.kiri) + preorder(node.kanan)


def postorder(node):
    """Kiri -> kanan -> node. Cocok untuk menghapus pohon."""
    if node is None:
        return []
    return postorder(node.kiri) + postorder(node.kanan) + [node.nilai]


def level_order(node):
    """Per tingkat, dari atas ke bawah. Pakai queue."""
    if node is None:
        return []
    hasil = []
    antrean = deque([node])
    while antrean:
        sekarang = antrean.popleft()
        hasil.append(sekarang.nilai)
        if sekarang.kiri is not None:
            antrean.append(sekarang.kiri)
        if sekarang.kanan is not None:
            antrean.append(sekarang.kanan)
    return hasil


print("inorder      :", inorder(tree.akar))     # terurut naik
print("preorder     :", preorder(tree.akar))
print("postorder    :", postorder(tree.akar))
print("level order  :", level_order(tree.akar))


# =========================================================
# 4. Delete: tiga kasus
# =========================================================
judul("4. Delete: Tiga Kasus")

# Tambah method delete ke BST yang sudah ada.
def _delete(node, nilai):
    """Hapus nilai, kembalikan akar subtree yang baru."""
    if node is None:
        return None
    if nilai < node.nilai:
        node.kiri = _delete(node.kiri, nilai)
    elif nilai > node.nilai:
        node.kanan = _delete(node.kanan, nilai)
    else:
        # Kasus 1: daun -> langsung hapus
        if node.kiri is None and node.kanan is None:
            return None
        # Kasus 2: satu anak -> anak menggantikan posisi node
        if node.kiri is None:
            return node.kanan
        if node.kanan is None:
            return node.kiri
        # Kasus 3: dua anak -> ganti dengan penerus inorder (min di kanan)
        pengganti = node.kanan
        while pengganti.kiri is not None:
            pengganti = pengganti.kiri
        node.nilai = pengganti.nilai
        node.kanan = _delete(node.kanan, pengganti.nilai)
    return node


BST.delete = lambda self, nilai: setattr(self, "akar", _delete(self.akar, nilai))

print("awal         :", inorder(tree.akar))
tree.delete(1)     # daun
print("hapus 1 (daun):", inorder(tree.akar))
tree.delete(7)     # daun
print("hapus 7 (daun):", inorder(tree.akar))
tree.delete(14)    # satu anak (13 di kiri)
print("hapus 14     :", inorder(tree.akar))
tree.delete(3)     # dua anak (4 dan 6)
print("hapus 3      :", inorder(tree.akar))
print("cari 3       :", tree.search(3))        # False


# =========================================================
# 5. BST tidak seimbang: data terurut membuat pohon miring
# =========================================================
judul("5. BST Tidak Seimbang")

seimbang = BST([8, 4, 12, 2, 6, 10, 14])
miring = BST([1, 2, 3, 4, 5, 6, 7])

print("data seimbang:", [8, 4, 12, 2, 6, 10, 14])
print("tinggi       :", seimbang.tinggi(), "(7 node, tinggi ~3)")
print()
print("data terurut :", [1, 2, 3, 4, 5, 6, 7])
print("tinggi       :", miring.tinggi(), "(miring jadi rantai, tinggi 7)")
print("search di miring = O(n), bukan O(log n)")


# =========================================================
# 6. Perbandingan: search list vs BST (data seimbang)
# =========================================================
judul("6. Perbandingan Kecepatan")

N = 8191            # 2^13 - 1, pohon seimbang sempurna
data = list(range(0, N * 2, 2))   # bilangan genap 0 .. 16380
pohon = BST()


def bangun_seimbang(daftar, target):
    """Insert elemen tengah dulu supaya pohon seimbang."""
    if not daftar:
        return
    tengah = len(daftar) // 2
    target.insert(daftar[tengah])
    bangun_seimbang(daftar[:tengah], target)
    bangun_seimbang(daftar[tengah + 1:], target)


bangun_seimbang(data, pohon)

target = data[-1]   # elemen terakhir


def waktu(fungsi):
    """Jalankan fungsi sekali, kembalikan waktu dalam milidetik."""
    mulai = perf_counter()
    fungsi()
    return (perf_counter() - mulai) * 1000


print(f"list.index   : {waktu(lambda: data.index(target)):.3f} ms  (O(n))")
print(f"bst.search   : {waktu(lambda: pohon.search(target)):.3f} ms  (O(log n))")
print(f"jumlah node  : {N}, tinggi pohon: {pohon.tinggi()}")


# =========================================================
# 7. Contoh nyata: daftar nilai ujian
# =========================================================
judul("7. Contoh Nyata: Nilai Ujian")

nilai_ujian = BST([75, 90, 60, 85, 100, 70, 80])
print("semua nilai  :", inorder(nilai_ujian.akar))    # terurut naik
print("nilai min    :", nilai_ujian.min())            # 60
print("nilai max    :", nilai_ujian.max())            # 100
print("ada nilai 85?:", nilai_ujian.search(85))       # True
print("ada nilai 65?:", nilai_ujian.search(65))       # False

nilai_ujian.insert(65)
print("setelah tambah 65:", inorder(nilai_ujian.akar))
