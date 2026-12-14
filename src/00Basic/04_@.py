"""
04_@.py — contoh kode untuk catatan src/00Basic/04_@.md

Mencakup: operator `@` (matrix multiplication), dunder method
`__matmul__`, `__rmatmul__`, `__imatmul__`, dan perbandingan
dengan NumPy.

Jalankan dengan:
    python3 src/00Basic/04_@.py
"""


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. List Tidak Mendukung Operator @
# =========================================================
judul("1. List Tidak Mendukung Operator @")

try:
    hasil = [[1, 2], [3, 4]] @ [[5, 6], [7, 8]]
except TypeError as e:
    print("list @ list  -> TypeError")
    print("pesan:", e)


# =========================================================
# 2. Membuat Kelas Matrix
# =========================================================
judul("2. Kelas Matrix")


class Matrix:
    """Matriks sederhana yang mendukung operator `@`."""

    def __init__(self, data):
        self.data = [list(baris) for baris in data]
        if not self.data or not self.data[0]:
            raise ValueError("matriks tidak boleh kosong")
        kolom = len(self.data[0])
        if any(len(baris) != kolom for baris in self.data):
            raise ValueError("setiap baris harus punya panjang yang sama")

    @property
    def shape(self):
        """Ukuran matriks dalam bentuk (baris, kolom)."""
        return len(self.data), len(self.data[0])

    def __repr__(self):
        return "Matrix(" + repr(self.data) + ")"

    def __eq__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented
        return self.data == other.data

    def _matmul(self, other):
        """Hitung perkalian matriks, atau NotImplemented."""
        if not isinstance(other, Matrix):
            return NotImplemented

        baris_a, kolom_a = self.shape
        baris_b, kolom_b = other.shape

        if kolom_a != baris_b:
            raise ValueError(
                f"ukuran tidak cocok: {self.shape} @ {other.shape}"
            )

        hasil = [
            [
                sum(self.data[i][k] * other.data[k][j] for k in range(kolom_a))
                for j in range(kolom_b)
            ]
            for i in range(baris_a)
        ]
        return Matrix(hasil)

    def __matmul__(self, other):
        """Dipanggil saat `a @ b`."""
        return self._matmul(other)

    def __rmatmul__(self, other):
        """Dipanggil saat `lain @ a` dan `other` tidak mendukung `@`."""
        return NotImplemented

    def __imatmul__(self, other):
        """Dipanggil saat `a @= b`."""
        hasil = self._matmul(other)
        if hasil is NotImplemented:
            return NotImplemented
        self.data = hasil.data
        return self


A = Matrix([[1, 2, 3],
            [4, 5, 6]])          # 2 × 3

B = Matrix([[7, 8],
            [9, 10],
            [11, 12]])           # 3 × 2

print("A      :", A)
print("B      :", B)
print("shape A:", A.shape)
print("shape B:", B.shape)


# =========================================================
# 3. Perkalian Matriks dengan @
# =========================================================
judul("3. Perkalian Matriks dengan @")

C = A @ B
print("C = A @ B :", C)
print("shape C   :", C.shape)          # (2, 2)
print("hasil     : [[58, 64], [139, 154]]")


# =========================================================
# 4. Perkalian Manual (Loop Tiga Tingkat)
# =========================================================
judul("4. Perkalian Manual")

baris_a, kolom_a = A.shape
baris_b, kolom_b = B.shape

hasil = [[0] * kolom_b for _ in range(baris_a)]

for i in range(baris_a):
    for j in range(kolom_b):
        for k in range(kolom_a):
            hasil[i][j] += A.data[i][k] * B.data[k][j]

print("hasil manual:", hasil)
print("sama dengan @ :", hasil == C.data)


# =========================================================
# 5. Ukuran Tidak Cocok
# =========================================================
judul("5. Ukuran Tidak Cocok")

D = Matrix([[1, 2],
            [3, 4]])             # 2 × 2

try:
    A @ D                        # (2 × 3) @ (2 × 2) -> gagal
except ValueError as e:
    print("ValueError:", e)


# =========================================================
# 6. Augmented Assignment @=
# =========================================================
judul("6. Augmented Assignment @=")

matriks = Matrix([[1, 2],
                  [3, 4]])
print("sebelum @= :", matriks)

matriks @= Matrix([[5, 6],
                   [7, 8]])
print("sesudah @= :", matriks)        # [[19, 22], [43, 50]]
print("hasil benar :", matriks == Matrix([[19, 22], [43, 50]]))


# =========================================================
# 7. Matriks Identitas
# =========================================================
judul("7. Matriks Identitas")


def identitas(n):
    """Matriks identitas n × n."""
    return Matrix([[1 if i == j else 0 for j in range(n)] for i in range(n)])


# A berukuran 2 × 3, jadi identitasnya harus 3 × 3
I = identitas(3)
print("I          :", I)
print("A @ I      :", A @ I)
print("A @ I == A :", (A @ I) == A)


# =========================================================
# 8. NumPy (Opsional)
# =========================================================
judul("8. NumPy (Opsional)")

try:
    import numpy as np
except ImportError:
    np = None

if np is None:
    print("numpy tidak terpasang, bagian ini dilewati.")
    print("pasang dengan: pip install numpy")
else:
    na = np.array(A.data)
    nb = np.array(B.data)

    print("A @ B :")
    print(na @ nb)
    print("A * A (per elemen) :")
    print(na * na)
