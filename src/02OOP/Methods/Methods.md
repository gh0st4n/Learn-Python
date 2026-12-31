# Methods

**Method** adalah fungsi yang berada di dalam class. Method menjelaskan apa yang bisa dilakukan objek atau class.

Ada tiga jenis method di Python: **instance method**, **classmethod**, dan **staticmethod**. Bedanya di parameter pertama dan data yang bisa diakses.

Contoh lengkap yang bisa langsung dijalankan ada di [Methods.py](./Methods.py). Pengantar OOP ada di [OOP.md](../OOP.md).

## Tiga Jenis Method

| Jenis | Dekorator | Parameter pertama | Mengakses |
| --- | --- | --- | --- |
| Instance method | — | `self` | Data objek |
| Classmethod | `@classmethod` | `cls` | Data class |
| Staticmethod | `@staticmethod` | (tidak ada) | Tidak keduanya |

## Instance Method

Instance method bekerja dengan data objek. Parameter pertama `self` menunjuk objek yang dipanggil.

```python
class Siswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def info(self):
        return f"{self.nama}: {self.nilai}"

    def naikkan(self, tambahan):
        self.nilai += tambahan
        return self.nilai

    def lulus(self):
        return self.nilai >= 75


andi = Siswa("Andi", 70)
print(andi.info())        # Andi: 70
print(andi.naikkan(10))   # 80
print(andi.lulus())       # True
```

Method juga bisa memanggil method lain lewat `self`:

```python
def lulus(self):
    return self.nilai >= 75
```

`self` wajib ada di daftar parameter. Saat `andi.info()` dipanggil, Python otomatis mengisi `self` dengan `andi`.

## Classmethod

Classmethod bekerja dengan **class**, bukan objek. Parameter pertama `cls` menunjuk class itu sendiri.

Pemakaian paling umum: **factory**, yaitu cara lain membuat objek.

```python
class Tanggal:
    def __init__(self, hari, bulan, tahun):
        self.hari = hari
        self.bulan = bulan
        self.tahun = tahun

    @classmethod
    def dari_string(cls, teks):
        """Buat objek dari teks 'dd-mm-yyyy'."""
        hari, bulan, tahun = map(int, teks.split("-"))
        return cls(hari, bulan, tahun)

    def __str__(self):
        return f"{self.hari:02d}-{self.bulan:02d}-{self.tahun}"


t = Tanggal.dari_string("17-08-2026")
print(t)          # 17-08-2026
```

`cls(...)` sama dengan memanggil nama class. Keuntungannya: jika nanti ada class turunan `TanggalLibur`, `cls` otomatis menunjuk class turunan itu.

Classmethod juga bisa mengakses atribut class.

## Staticmethod

Staticmethod adalah fungsi yang "menumpang" di class, tetapi tidak memakai data objek maupun class.

```python
class Matematika:
    @staticmethod
    def tambah(a, b):
        return a + b

    @staticmethod
    def rata_rata(daftar):
        if not daftar:
            return 0
        return sum(daftar) / len(daftar)


print(Matematika.tambah(2, 3))        # 5
print(Matematika.rata_rata([70, 80, 90]))  # 80.0
```

Gunakan staticmethod untuk fungsi bantu yang masih berhubungan dengan class, seperti validasi atau konversi.

## Memanggil Method

| Cara | Contoh | Catatan |
| --- | --- | --- |
| Lewat objek | `s.info()` | Cara biasa untuk instance method |
| Lewat class (instance method) | `Siswa.info(s)` | `self` diisi manual, jarang dipakai |
| Lewat class (classmethod) | `Tanggal.dari_string(...)` | Cara biasa |
| Lewat class (staticmethod) | `Matematika.tambah(2, 3)` | Cara biasa |
| Lewat objek (classmethod) | `t.dari_string(...)` | Boleh, tetapi tidak lazim |

```python
s = Siswa("Budi", 80)

print(s.info())          # Budi: 80
print(Siswa.info(s))     # Budi: 80
print(Tanggal.dari_string("01-01-2026"))
print(Matematika.tambah(1, 1))
```

## Method Chaining

Method bisa mengembalikan `self` agar pemanggilan bisa dirangkai.

```python
class Pesan:
    def __init__(self):
        self.bagian = []

    def tambah(self, teks):
        self.bagian.append(teks)
        return self

    def akhir(self, tanda="!"):
        self.bagian.append(tanda)
        return self

    def hasil(self):
        return " ".join(self.bagian)


pesan = Pesan().tambah("Halo").tambah("dunia").akhir().hasil()
print(pesan)      # Halo dunia !
```

Pola ini dipakai di banyak library, misalnya builder query database.

## Overloading: Python Memakai Default Argumen

Bahasa lain (Java, C++) mengizinkan beberapa method dengan nama sama dan parameter berbeda. Python **tidak** mendukung itu. Method kedua dengan nama sama akan menimpa yang pertama.

Gantinya, pakai default argumen atau `*args`.

```python
class Kalkulator:
    def tambah(self, a, b=0, c=0):
        return a + b + c

    def sapa(self, nama="teman"):
        return f"Halo, {nama}"


kl = Kalkulator()
print(kl.tambah(5))        # 5
print(kl.tambah(5, 3))     # 8
print(kl.tambah(5, 3, 2))  # 10
print(kl.sapa())           # Halo, teman
```

## Helper Method Private dengan `_`

Method internal yang hanya dipakai class sendiri diberi awalan `_`.

```python
class Laporan:
    def __init__(self, data):
        self.data = data

    def _rata_rata(self):
        """Helper internal."""
        return sum(self.data) / len(self.data) if self.data else 0

    def ringkas(self):
        return f"n={len(self.data)}, rata-rata={self._rata_rata():.1f}"


print(Laporan([70, 80, 90]).ringkas())    # n=3, rata-rata=80.0
```

Tanda `_` adalah kesepakatan: kode luar sebaiknya tidak memanggil `_rata_rata()`.

## Contoh: Tiga Jenis Method dalam Satu Class

```python
class Akun:
    platform = "BelajarPython"          # atribut class

    def __init__(self, username):
        self.username = username
        self.aktif = True

    # instance method
    def nonaktifkan(self):
        self.aktif = False
        return f"{self.username} dinonaktifkan"

    # classmethod: factory
    @classmethod
    def buat_tamu(cls, nomor):
        return cls(f"tamu{nomor}")

    # staticmethod: aturan umum
    @staticmethod
    def validasi_username(nama):
        return len(nama) >= 3 and nama.isalnum()


akun = Akun("andi123")
tamu = Akun.buat_tamu(7)

print(akun.nonaktifkan())                # andi123 dinonaktifkan
print(Akun.validasi_username("ab"))      # False
print(Akun.validasi_username("andi123")) # True
```

## Method vs. Property vs. Atribut

| Bentuk | Cara pakai | Untuk |
| --- | --- | --- |
| Atribut | `obj.nama` | Data biasa |
| Property | `obj.nama` (diakses seperti atribut) | Data dengan validasi atau hitungan |
| Method | `obj.nama()` | Aksi atau hitungan |

Lihat [Encapsulation.md](../Encapsulation/Encapsulation.md) untuk property.

## Kesalahan yang Sering Terjadi

* **Lupa `self` di parameter method** → `TypeError: takes 0 positional arguments but 1 was given`.
* **Lupa `self.` saat memakai atribut** → `NameError`. Tulis `self.nilai`.
* **Menulis dua method dengan nama sama** → method kedua menimpa yang pertama. Gunakan default argumen.
* **Memakai `@classmethod` padahal butuh data objek** → `cls` tidak punya data objek. Pakai instance method.
* **Memakai `@staticmethod` untuk hal yang butuh class** → lebih baik `@classmethod` agar bisa memakai `cls`.
* **Method lupa `return`** → hasil `None`. Tambahkan `return`.
* **Memanggil `obj.method` tanpa `()`** → yang didapat objek method, bukan hasilnya.
* **Menamai helper tanpa `_`** → kode luar menganggapnya API publik dan memakainya.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
