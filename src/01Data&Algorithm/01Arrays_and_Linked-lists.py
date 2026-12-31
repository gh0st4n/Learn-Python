"""
01Arrays_and_Linked-lists.py — contoh kode untuk catatan src/01Data&Algorithm/01Arrays_and_Linked-lists.md

Mencakup: array/list Python, modul array, operasi sisip/hapus,
Node, SinglyLinkedList (append, prepend, insert, delete,
search, reverse), dan perbandingan kecepatan.

Jalankan dengan:
    python3 "src/01Data&Algorithm/01Arrays_and_Linked-lists.py"
"""

from array import array
from time import perf_counter


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Array di Python: list
# =========================================================
judul("1. Array sebagai List")

angka = [10, 20, 30, 40]
print("angka       :", angka)
print("angka[2]    :", angka[2])      # akses indeks -> O(1)
print("len(angka)  :", len(angka))

angka[1] = 99
print("setelah angka[1] = 99:", angka)


# =========================================================
# 2. Modul array: semua elemen satu tipe
# =========================================================
judul("2. Modul array")

arr = array("i", [10, 20, 30])
print("array       :", arr)
print("typecode    :", arr.typecode)   # "i" = int
print("itemsize    :", arr.itemsize, "byte per elemen")
print("arr[2]      :", arr[2])

arr.append(40)
print("setelah append(40):", arr)

# Semua elemen harus satu tipe
# array("i", [1, "x"])  # TypeError


# =========================================================
# 3. Sisip dan hapus di tengah list (O(n), geser elemen)
# =========================================================
judul("3. Sisip dan Hapus di List")

data = [10, 20, 30, 40]

data.insert(1, 15)
print("insert(1, 15) :", data)   # [10, 15, 20, 30, 40]

terhapus = data.pop(1)
print("pop(1)        :", terhapus, "| sisa:", data)

data.append(50)
print("append(50)    :", data)

data.remove(30)
print("remove(30)    :", data)   # [10, 20, 40, 50]


# =========================================================
# 4. Node: bahan dasar linked list
# =========================================================
judul("4. Node")

class Node:
    """Satu node: satu nilai dan penunjuk ke node berikutnya."""

    def __init__(self, nilai):
        self.nilai = nilai
        self.berikutnya = None


a = Node(10)
b = Node(20)
c = Node(30)
a.berikutnya = b
b.berikutnya = c

print("a.nilai              :", a.nilai)             # 10
print("a.berikutnya.nilai   :", a.berikutnya.nilai)   # 20
print("b.berikutnya.berikutnya:", b.berikutnya.berikutnya)  # None
print("c.berikutnya         :", c.berikutnya)         # None


# =========================================================
# 5. SinglyLinkedList
# =========================================================
judul("5. Singly Linked List")

class SinglyLinkedList:
    """Linked list satu arah. Node terakhir menunjuk ke None."""

    def __init__(self, iterable=None):
        self.head = None
        self._panjang = 0
        if iterable is not None:
            for nilai in iterable:
                self.append(nilai)

    def append(self, nilai):
        """Tambah nilai di akhir. O(n): jalan sampai ujung."""
        baru = Node(nilai)
        if self.head is None:
            self.head = baru
        else:
            sekarang = self.head
            while sekarang.berikutnya is not None:
                sekarang = sekarang.berikutnya
            sekarang.berikutnya = baru
        self._panjang += 1

    def prepend(self, nilai):
        """Tambah nilai di depan. O(1): ubah head saja."""
        baru = Node(nilai)
        baru.berikutnya = self.head
        self.head = baru
        self._panjang += 1

    def insert_at(self, posisi, nilai):
        """Sisip nilai pada posisi (0-based). O(n): jalan ke posisi."""
        if posisi < 0 or posisi > self._panjang:
            raise IndexError("posisi di luar jangkauan")
        if posisi == 0:
            self.prepend(nilai)
            return
        sekarang = self.head
        for _ in range(posisi - 1):
            sekarang = sekarang.berikutnya
        baru = Node(nilai)
        baru.berikutnya = sekarang.berikutnya
        sekarang.berikutnya = baru
        self._panjang += 1

    def delete(self, nilai):
        """Hapus node pertama dengan nilai itu. O(n)."""
        if self.head is None:
            return False
        if self.head.nilai == nilai:
            self.head = self.head.berikutnya
            self._panjang -= 1
            return True
        sekarang = self.head
        while sekarang.berikutnya is not None:
            if sekarang.berikutnya.nilai == nilai:
                sekarang.berikutnya = sekarang.berikutnya.berikutnya
                self._panjang -= 1
                return True
            sekarang = sekarang.berikutnya
        return False

    def search(self, nilai):
        """Cari nilai dengan jalan dari head. O(n)."""
        sekarang = self.head
        while sekarang is not None:
            if sekarang.nilai == nilai:
                return True
            sekarang = sekarang.berikutnya
        return False

    def __contains__(self, nilai):
        return self.search(nilai)

    def __len__(self):
        return self._panjang

    def __iter__(self):
        sekarang = self.head
        while sekarang is not None:
            yield sekarang.nilai
            sekarang = sekarang.berikutnya

    def to_list(self):
        """Ubah linked list menjadi list Python. O(n)."""
        return list(self)

    def reverse(self):
        """Balik urutan tanpa membuat list baru. O(n) waktu, O(1) memori."""
        sebelumnya = None
        sekarang = self.head
        while sekarang is not None:
            berikutnya = sekarang.berikutnya
            sekarang.berikutnya = sebelumnya
            sebelumnya = sekarang
            sekarang = berikutnya
        self.head = sebelumnya

    def __str__(self):
        if self.head is None:
            return "[] (kosong)"
        bagian = [str(n) for n in self]
        return " -> ".join(bagian) + " -> None"


ll = SinglyLinkedList()
ll.append(10)
ll.append(20)
ll.append(30)
print(ll)                              # 10 -> 20 -> 30 -> None

ll.prepend(5)
print("prepend(5)    :", ll)          # 5 -> 10 -> 20 -> 30 -> None

ll.insert_at(1, 7)
print("insert_at(1,7):", ll)          # 5 -> 7 -> 10 -> 20 -> 30 -> None
print("to_list()     :", ll.to_list())
print("len           :", len(ll))
print("7 in ll       :", 7 in ll)
print("99 in ll      :", 99 in ll)

ll.delete(7)
print("delete(7)     :", ll)          # 5 -> 10 -> 20 -> 30 -> None
print("delete(99)    :", ll.delete(99))  # False, tidak berubah
print("sekarang      :", ll)

ll.reverse()
print("reverse()     :", ll)          # 30 -> 20 -> 10 -> 5 -> None

# Siklus: node menunjuk kembali -> penelusuran tak berhenti
# a.berikutnya = a  # jangan lakukan ini


# =========================================================
# 6. Perbandingan: akses indeks list vs linked list
# =========================================================
judul("6. Perbandingan Kecepatan (10.000 item)")

N = 10_000
daftar = list(range(N))
rantai = SinglyLinkedList(range(N))

def waktu(fungsi):
    """Jalankan fungsi sekali, kembalikan waktu dalam milidetik."""
    mulai = perf_counter()
    fungsi()
    return (perf_counter() - mulai) * 1000

# Bandingkan akses elemen terakhir:
# list langsung lompat ke indeks 9999 (O(1)).
# linked list harus jalan dari head sampai ke sana (O(n)).
indeks_terakhir = len(rantai) - 1
_sementara = waktu(lambda: daftar[indeks_terakhir])
print(f"list[{indeks_terakhir}]        : {_sementara:.3f} ms")

def _ke_indeks_terakhir():
    sekarang = rantai.head
    while sekarang.berikutnya is not None:
        sekarang = sekarang.berikutnya
    return sekarang.nilai

print(f"ll ke-{indeks_terakhir} (jalan): {waktu(_ke_indeks_terakhir):.3f} ms")

# Tambah di depan: linked list O(1), list O(n)
def tambah_depan_list():
    daftar.insert(0, -1)

def tambah_depan_ll():
    rantai.prepend(-1)
    rantai.delete(-1)

print(f"list.insert(0, x) : {waktu(tambah_depan_list):.3f} ms")
print(f"ll.prepend(x)     : {waktu(tambah_depan_ll):.3f} ms")


# =========================================================
# 7. Contoh nyata: antrean nama dengan linked list
# =========================================================
judul("7. Contoh Nyata: Antrean Nama")

antrean = SinglyLinkedList(["Andi", "Budi", "Citra"])
print("awal antrean :", antrean)

antrean.prepend("Zara")   # orang baru datang paling depan? tidak lazim
antrean.delete("Zara")    # batal
print("setelah batal:", antrean)

antrean.append("Dedi")    # orang baru masuk paling akhir
print("Dedi datang  :", antrean)

print("Budi ada?    :", "Budi" in antrean)
print("jumlah orang :", len(antrean))
