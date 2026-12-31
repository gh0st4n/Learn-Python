# Object Oriented Programming

**Object Oriented Programming (OOP)** adalah cara menulis program dengan mengelompokkan data dan fungsi ke dalam **objek**. Objek dibuat dari cetakan bernama **class**.

OOP membantu program besar tetap rapi: data dan perilakunya disimpan di satu tempat, lalu dipakai ulang lewat pewarisan.

Contoh kode gabungan yang menerapkan Classes, Encapsulation, Inheritance, dan Methods ada di [OOP.py](./OOP.py).

## Class dan Object

| Istilah | Arti | Analogi |
| --- | --- | --- |
| **Class** | Cetakan atau blueprint | Denah rumah |
| **Object** | Hasil buatan dari class | Rumah yang sudah dibangun |
| **Atribut** | Data yang dimiliki objek | Warna, luas rumah |
| **Method** | Fungsi di dalam class | Cara membuka pintu |

```python
class Siswa:
    """Cetakan untuk data siswa."""

    def __init__(self, nama, nilai):
        self.nama = nama      # atribut
        self.nilai = nilai

    def info(self):           # method
        return f"{self.nama}: {self.nilai}"


andi = Siswa("Andi", 80)      # object
print(andi.info())            # Andi: 80
```

## __init__ dan self

| Bagian | Tugas |
| --- | --- |
| `__init__` | Konstruktor, jalan otomatis saat objek dibuat |
| `self` | Menunjuk objek yang sedang dipakai |

```python
class Buku:
    def __init__(self, judul, halaman):
        self.judul = judul
        self.halaman = halaman


buku1 = Buku("Belajar Python", 200)
buku2 = Buku("Data Structures", 350)

print(buku1.judul)    # Belajar Python
print(buku2.judul)    # Data Structures
```

Setiap objek punya atributnya sendiri. Mengubah `buku1` tidak mengubah `buku2`.

## Atribut Instance vs. Class

| Jenis | Ditulis di | Dimiliki oleh | Contoh |
| --- | --- | --- | --- |
| Instance | Di dalam `__init__` | Setiap objek | `self.nama` |
| Class | Langsung di dalam class | Semua objek | `jumlah_siswa = 0` |

```python
class Siswa:
    sekolah = "SMA Nusantara"      # atribut class

    def __init__(self, nama):
        self.nama = nama           # atribut instance


a = Siswa("Andi")
b = Siswa("Budi")

print(a.sekolah, b.sekolah)    # SMA Nusantara SMA Nusantara
```

Atribut class cocok untuk nilai yang sama pada semua objek. Jangan menaruh list atau dict yang bisa berubah sebagai atribut class jika tiap objek harus punya sendiri.

## Method

Method adalah fungsi di dalam class. Ada tiga jenis:

| Jenis | Parameter pertama | Mengakses | Contoh pemakaian |
| --- | --- | --- | --- |
| Instance method | `self` | Data objek | `andi.info()` |
| Classmethod | `cls` | Data class | `Siswa.dari_csv(...)` |
| Staticmethod | (tidak ada) | Tidak keduanya | `Matematika.tambah(1, 2)` |

```python
class Siswa:
    def __init__(self, nama):
        self.nama = nama

    def sapa(self):                # instance method
        return f"Halo, {self.nama}"

    @classmethod
    def buat_anonim(cls):          # classmethod
        return cls("Tanpa Nama")

    @staticmethod
    def validasi(nilai):           # staticmethod
        return 0 <= nilai <= 100
```

## Empat Pilar OOP

| Pilar | Arti singkat | Keyword / alat |
| --- | --- | --- |
| **Encapsulation** | Sembunyikan data, sediakan jalan masuk | `_`, `__`, `@property` |
| **Inheritance** | Class baru mewarisi class lama | `class Anak(Induk)` |
| **Polymorphism** | Nama method sama, perilaku beda | override method |
| **Abstraction** | Tentukan bentuk wajib, sembunyikan detail | `ABC`, `@abstractmethod` |

Detail tiap pilar ada di folder materi masing-masing: [Classes](./Classes/Classes.md), [Methods](./Methods/Methods.md), [Encapsulation](./Encapsulation/Encapsulation.md), dan [Inheritance](./Inheritance/Inheritance.md).

### Encapsulation

Data penting tidak diakses langsung dari luar. Akses lewat method atau `property`.

```python
class Rekening:
    def __init__(self, saldo=0):
        self._saldo = saldo        # tanda _ = jangan diakses langsung

    def setor(self, jumlah):
        if jumlah <= 0:
            raise ValueError("jumlah harus positif")
        self._saldo += jumlah

    @property
    def saldo(self):
        return self._saldo


rekening = Rekening()
rekening.setor(100_000)
print(rekening.saldo)    # 100000
```

### Inheritance

Class anak mewarisi atribut dan method class induk, lalu bisa menambah atau mengubah perilaku.

```python
class Hewan:
    def __init__(self, nama):
        self.nama = nama

    def suara(self):
        return "..."

    def info(self):
        return f"{self.nama}: {self.suara()}"


class Anjing(Hewan):
    def suara(self):           # override
        return "guk guk"


class Kucing(Hewan):
    def suara(self):
        return "meong"


print(Anjing("Rex").info())    # Rex: guk guk
print(Kucing("Milo").info())   # Milo: meong
```

### Polymorphism

Objek berbeda bisa diperlakukan sama lewat method yang sama. Contoh di atas: `Anjing` dan `Kucing` sama-sama punya `suara()`, jadi `info()` bekerja untuk keduanya.

```python
hewan = [Anjing("Rex"), Kucing("Milo")]

for h in hewan:
    print(h.info())    # perilaku berbeda, pemanggil sama
```

### Abstraction

Class abstrak menetapkan method yang **wajib** dibuat oleh class anak. Class abstrak tidak bisa dibuat objeknya langsung.

```python
from abc import ABC, abstractmethod


class Bentuk(ABC):
    @abstractmethod
    def luas(self):
        """Wajib diisi oleh class anak."""


class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi ** 2


print(Persegi(4).luas())     # 16
```

## Composition: "Punya" vs "Adalah"

| Hubungan | Arti | Cara |
| --- | --- | --- |
| Inheritance | "B adalah A" | `class B(A)` |
| Composition | "B punya A" | Objek A disimpan di atribut B |

Sering kali composition lebih baik daripada inheritance.

```python
class Mesin:
    def nyalakan(self):
        return "mesin menyala"


class Mobil:
    def __init__(self):
        self.mesin = Mesin()      # composition

    def nyalakan(self):
        return self.mesin.nyalakan()


print(Mobil().nyalakan())    # mesin menyala
```

## Dunder Method

**Dunder** (*double underscore*) adalah method khusus yang membuat objek terasa seperti tipe bawaan.

| Method | Dipicu oleh | Contoh hasil |
| --- | --- | --- |
| `__init__` | Membuat objek | konstruktor |
| `__str__` | `print(obj)`, `str(obj)` | teks ramah pengguna |
| `__repr__` | `repr(obj)` | teks untuk debugging |
| `__len__` | `len(obj)` | angka panjang |
| `__eq__` | `==` | perbandingan |
| `__add__` | `+` | operator |
| `__iter__`, `__next__` | `for` | iterasi |
| `__getitem__` | `obj[k]` | indeks |

```python
class Keranjang:
    def __init__(self, isi=None):
        self.isi = list(isi) if isi else []

    def __len__(self):
        return len(self.isi)

    def __str__(self):
        return f"Keranjang({len(self.isi)} item)"

    def __add__(self, lain):
        return Keranjang(self.isi + lain.isi)


a = Keranjang(["apel"])
b = Keranjang(["jeruk"])
print(len(a), str(a))     # 1 Keranjang(1 item)
print(a + b)              # Keranjang(2 item)
```

## Contoh Lengkap: Kelas Nilai

```python
class Nilai:
    """Nilai satu siswa, dibatasi 0..100."""

    def __init__(self, nama, skor):
        self.nama = nama
        self.skor = skor

    @property
    def skor(self):
        return self._skor

    @skor.setter
    def skor(self, nilai):
        if not 0 <= nilai <= 100:
            raise ValueError("skor harus 0 sampai 100")
        self._skor = nilai

    def predikat(self):
        if self.skor >= 90:
            return "A"
        if self.skor >= 75:
            return "B"
        if self.skor >= 60:
            return "C"
        return "D"

    def __str__(self):
        return f"{self.nama}: {self.skor} ({self.predikat()})"


n = Nilai("Andi", 82)
print(n)                 # Andi: 82 (B)

n.skor = 95
print(n)                 # Andi: 95 (A)

try:
    n.skor = 120
except ValueError as e:
    print(e)             # skor harus 0 sampai 100
```

## Kapan Pakai OOP?

| Kebutuhan | Pilihan |
| --- | --- |
| Data dan perilaku saling terikat | Class |
| Banyak objek sejenis dengan perilaku sama | Class + inheritance |
| State yang berubah dan harus dijaga | Class + encapsulation |
| Fungsi sederhana tanpa state | Fungsi biasa |
| Hanya mengolah list/dict | Fungsi biasa |

Jangan membuat class hanya karena OOP terdengar keren. Class berguna saat data dan perilaku memang menyatu.

## Kesalahan yang Sering Terjadi

* **Lupa `self` pada atribut di dalam method** → `NameError` atau salah objek. Tulis `self.nama`.
* **Lupa `self` sebagai parameter method** → `TypeError: method() takes 0 positional arguments but 1 was given`.
* **Atribut class berupa list/dict yang diubah** → semua objek ikut berubah. Buat di `__init__`.
* **Mengira `__private` benar-benar tersembunyi** → Python hanya mengganti namanya menjadi `_Kelas__private`. Itu pengaman kesepakatan, bukan keamanan.
* **Warisan bertumpuk terlalu dalam** → sulit dilacak. Utamakan composition jika hubungannya "punya".
* **Memakai huruf kapital sebagai nama variabel objek** → `Siswa = Siswa(...)` menimpa nama class. Pakai huruf kecil untuk objek (`siswa`).
* **Method tidak mengembalikan nilai** → hasil `None`. Tambahkan `return`.
* **Lupa `super().__init__()` di class anak** → atribut induk tidak terpasang. Panggil di `__init__` class anak.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
