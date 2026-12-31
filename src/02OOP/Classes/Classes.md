# Classes

**Class** adalah cetakan untuk membuat objek. Class mendefinisikan data apa yang dimiliki objek dan apa yang bisa dilakukan objek.

**Object** adalah hasil buatan dari class. Satu class bisa membuat banyak object, dan tiap object punya datanya sendiri.

Contoh lengkap yang bisa langsung dijalankan ada di [Classes.py](./Classes.py). Pengantar OOP ada di [OOP.md](../OOP.md).

## Class Pertama

```python
class Siswa:
    """Cetakan data siswa."""

    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def info(self):
        return f"{self.nama}: {self.nilai}"


andi = Siswa("Andi", 80)
budi = Siswa("Budi", 95)

print(andi.info())      # Andi: 80
print(budi.info())      # Budi: 95
```

| Baris | Arti |
| --- | --- |
| `class Siswa:` | Membuat class bernama `Siswa` |
| `def __init__(self, ...)` | Konstruktor, jalan saat objek dibuat |
| `self.nama = nama` | Menyimpan data ke objek |
| `Siswa("Andi", 80)` | Membuat object dari class |
| `andi.info()` | Memanggil method pada objek |

Nama class ditulis dengan **PascalCase** (`Siswa`, `KeranjangBelanja`). Nama objek ditulis dengan **huruf kecil** (`andi`, `keranjang`).

## __init__ dan self

| Bagian | Tugas |
| --- | --- |
| `__init__` | Mengisi atribut saat objek pertama kali dibuat |
| `self` | Menunjuk objek yang sedang dipakai |

```python
class Buku:
    def __init__(self, judul, halaman=0):
        self.judul = judul
        self.halaman = halaman


b1 = Buku("Belajar Python", 200)
b2 = Buku("Data Structures")      # halaman pakai default 0

print(b1.judul, b1.halaman)       # Belajar Python 200
print(b2.judul, b2.halaman)       # Data Structures 0
```

`self` wajib ditulis pada atribut dan method lain di dalam class. Tanpa `self`, Python mengira itu variabel lokal.

## Atribut Instance vs. Atribut Class

| Jenis | Ditulis di | Dimiliki | Contoh |
| --- | --- | --- | --- |
| Instance | `__init__` dengan `self` | Tiap objek sendiri | `self.nama` |
| Class | Langsung di dalam class | Semua objek | `sekolah = "SMA"` |

```python
class SiswaSekolah:
    sekolah = "SMA Nusantara"        # atribut class

    def __init__(self, nama):
        self.nama = nama             # atribut instance


a = SiswaSekolah("Andi")
b = SiswaSekolah("Budi")

print(a.sekolah, b.sekolah)    # SMA Nusantara SMA Nusantara
```

Aturan perubahan:

| Perubahan | Efek |
| --- | --- |
| `a.sekolah = "X"` | `a` punya atribut sendiri. `b` dan class tidak berubah |
| `SiswaSekolah.sekolah = "Y"` | Semua objek yang belum punya atribut sendiri ikut berubah |

## Method

Method adalah fungsi di dalam class. Minimal punya `self` sebagai parameter pertama.

```python
class Dompet:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def isi(self, jumlah):
        self.saldo += jumlah

    def ambil(self, jumlah):
        if jumlah > self.saldo:
            raise ValueError("saldo tidak cukup")
        self.saldo -= jumlah

    def info(self):
        return f"saldo = {self.saldo}"


dompet = Dompet()
dompet.isi(50_000)
print(dompet.info())     # saldo = 50000

dompet.ambil(20_000)
print(dompet.info())     # saldo = 30000
```

Method bisa mengubah atribut objek. Itu sebabnya objek menyimpan **state** (keadaan).

## Validasi di __init__

Objek yang tidak valid sebaiknya ditolak sejak awal.

```python
class Nilai:
    def __init__(self, nama, skor):
        if not 0 <= skor <= 100:
            raise ValueError(f"skor {skor} di luar 0..100")
        self.nama = nama
        self.skor = skor


Nilai("Citra", 88)      # berhasil
Nilai("Dedi", 150)      # ValueError
```

## __str__, __repr__, dan __eq__

Method khusus (dunder) membuat objek lebih nyaman dipakai.

| Method | Dipicu oleh | Untuk |
| --- | --- | --- |
| `__str__` | `print(obj)`, `str(obj)` | Teks untuk pengguna |
| `__repr__` | `repr(obj)`, tampilan di shell | Teks untuk debugging |
| `__eq__` | `obj == lain` | Perbandingan isi |
| `__len__` | `len(obj)` | Jumlah item |
| `__dict__` | (atribut bawaan) | Isi atribut objek |

```python
class Titik:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Titik ({self.x}, {self.y})"

    def __repr__(self):
        return f"Titik(x={self.x}, y={self.y})"

    def __eq__(self, lain):
        if not isinstance(lain, Titik):
            return NotImplemented
        return (self.x, self.y) == (lain.x, lain.y)


t1 = Titik(1, 2)
t2 = Titik(1, 2)

print(str(t1))       # Titik (1, 2)
print(repr(t2))      # Titik(x=1, y=2)
print(t1 == t2)      # True
print(t1 is t2)      # False — object berbeda
```

Tanpa `__eq__`, `t1 == t2` bernilai `False` karena Python membandingkan alamat objek.

## Jebakan: Atribut Class yang Bisa Berubah

List atau dict sebagai atribut class dipakai **bersama** semua objek.

```python
class KeranjangSalah:
    isi = []                         # SALAH

    def tambah(self, item):
        self.isi.append(item)


c1 = KeranjangSalah()
c2 = KeranjangSalah()
c1.tambah("apel")
c2.tambah("jeruk")
print(c1.isi)    # ['apel', 'jeruk']
print(c2.isi)    # ['apel', 'jeruk'] — ikut terisi
```

Perbaiki dengan atribut instance:

```python
class KeranjangBenar:
    def __init__(self, isi=None):
        self.isi = list(isi) if isi else []    # list baru tiap objek
```

## dataclass: Class Data Tanpa Boilerplate

Untuk class yang isinya kebanyakan data, `dataclasses` membuat `__init__`, `__repr__`, dan `__eq__` secara otomatis.

```python
from dataclasses import dataclass, field


@dataclass
class Mahasiswa:
    nama: str
    nim: str
    nilai: list[int] = field(default_factory=list)

    def rata_rata(self):
        if not self.nilai:
            return 0
        return sum(self.nilai) / len(self.nilai)


m1 = Mahasiswa("Andi", "A01", [80, 90])
m2 = Mahasiswa("Budi", "A02")

print(m1)                 # Mahasiswa(nama='Andi', nim='A01', nilai=[80, 90])
print(m1.rata_rata())     # 85.0
print(m1 == m2)           # False
```

Gunakan `field(default_factory=list)` untuk nilai default berupa list, bukan `nilai: list = []`. Dengan `default_factory`, setiap objek mendapat list baru.

## Class vs. Object

| Aspek | Class | Object |
| --- | --- | --- |
| Bentuk | Cetakan | Hasil cetakan |
| Jumlah | Satu definisi | Banyak |
| Data | Atribut class (sama) | Atribut instance (sendiri) |
| Dibuat dengan | `class Nama:` | `Nama(...)` |

## Kapan Pakai Class?

| Kebutuhan | Pilihan |
| --- | --- |
| Data dan perilaku menyatu, banyak objek sejenis | Class |
| Sekadar menyimpan beberapa field | `dataclass` atau `dict` |
| Hanya satu objek dengan state | Class atau modul biasa |
| Fungsi tanpa state | Fungsi biasa |

## Kesalahan yang Sering Terjadi

* **Lupa `self` pada atribut** → `NameError` atau salah objek. Tulis `self.nama`.
* **Lupa `self` di parameter method** → `TypeError` saat dipanggil.
* **Atribut class berupa list/dict yang diubah** → semua objek ikut berubah. Buat di `__init__` atau pakai `field(default_factory=...)`.
* **Menamai variabel objek dengan huruf besar** → `Siswa = Siswa("Andi")` menimpa class. Pakai huruf kecil.
* **Method tidak mengembalikan nilai** → hasil `None`.
* **Mengira `print(obj)` sudah rapi tanpa `__str__`** → tampilan bawaan hanya `<__main__.Siswa object at 0x...>`.
* **Mengubah atribut lewat nama class** → semua objek tanpa atribut sendiri ikut berubah.
* **Lupa `self` saat memanggil method lain dari dalam class** → tulis `self.method_lain()`.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
