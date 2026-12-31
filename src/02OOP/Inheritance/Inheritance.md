# Inheritance

**Inheritance** (pewarisan) adalah cara membuat class baru dari class yang sudah ada. Class baru mendapat semua atribut dan method class lama, lalu bisa menambah atau mengubah perilakunya.

Class lama disebut **induk** (*parent* / *base class*). Class baru disebut **anak** (*child* / *subclass*).

Contoh lengkap yang bisa langsung dijalankan ada di [Inheritance.py](./Inheritance.py). Pengantar OOP ada di [OOP.md](../OOP.md).

## Class Induk dan Anak

```python
class Hewan:
    """Class induk."""

    def __init__(self, nama):
        self.nama = nama

    def suara(self):
        return "..."

    def info(self):
        return f"{self.nama}: {self.suara()}"


class Anjing(Hewan):        # Anjing mewarisi Hewan
    def suara(self):        # override: ganti suara milik induk
        return "guk guk"


class Kucing(Hewan):
    def suara(self):
        return "meong"


rex = Anjing("Rex")
print(rex.info())       # Rex: guk guk
```

`Anjing` tidak menulis `__init__` atau `info()`, tetapi tetap bisa memakainya karena diwarisi dari `Hewan`.

## Method Override

**Override** berarti class anak menulis ulang method yang sudah ada di induk.

| Tanpa override | Dengan override |
| --- | --- |
| Anak memakai method induk | Anak memakai method sendiri |
| `Hewan.suara()` → `"..."` | `Anjing.suara()` → `"guk guk"` |

## super()

`super()` memanggil method versi induk. Biasanya dipakai di `__init__` agar atribut induk ikut terpasang.

```python
class HewanPelajar(Hewan):
    def __init__(self, nama, umur):
        super().__init__(nama)       # panggil __init__ Hewan
        self.umur = umur

    def info(self):
        return f"{super().info()}, umur {self.umur} tahun"

    def suara(self):
        return "uhuk uhuk"


kakaktua = HewanPelajar("Kiki", 3)
print(kakaktua.info())     # Kiki: uhuk uhuk, umur 3 tahun
```

`super().info()` menjalankan `info()` milik `Hewan`, lalu hasilnya digabung dengan data baru.

## Jenjang Pewarisan

Pewarisan bisa berlapis: cucu mewarisi anak, anak mewarisi induk.

```python
class Kendaraan:
    def __init__(self, roda):
        self.roda = roda

    def jenis(self):
        return f"Kendaraan roda {self.roda}"


class Mobil(Kendaraan):
    def __init__(self, roda, merek):
        super().__init__(roda)
        self.merek = merek

    def jenis(self):
        return f"{super().jenis()}, merek {self.merek}"


class MobilListrik(Mobil):
    def __init__(self, merek, baterai):
        super().__init__(roda=4, merek=merek)
        self.baterai = baterai

    def jenis(self):
        return f"{super().jenis()}, baterai {self.baterai} kWh"


ev = MobilListrik("Nusantara EV", 40)
print(ev.jenis())
# Kendaraan roda 4, merek Nusantara EV, baterai 40 kWh
```

Setiap tingkat memanggil `super()` sehingga semua atribut terpasang berurutan.

## isinstance dan issubclass

| Fungsi | Pertanyaan | Contoh |
| --- | --- | --- |
| `isinstance(obj, Kelas)` | Apakah objek termasuk kelas itu (atau turunannya)? | `isinstance(rex, Hewan)` → `True` |
| `issubclass(Anak, Induk)` | Apakah kelas Anak turunan Induk? | `issubclass(Anjing, Hewan)` → `True` |

```python
print(isinstance(rex, Hewan))          # True
print(isinstance(rex, Anjing))         # True
print(issubclass(Anjing, Hewan))       # True
print(issubclass(Hewan, Anjing))       # False
```

Gunakan `isinstance` daripada memeriksa `type(obj) == Hewan`, karena `isinstance` ikut mengenali class turunan.

## Multiple Inheritance dan MRO

Satu class boleh mewarisi beberapa class sekaligus.

```python
class Terbang:
    def bergerak(self):
        return "terbang"


class Berenang:
    def bergerak(self):
        return "berenang"


class Bebek(Terbang, Berenang):
    pass


bebek = Bebek()
print(bebek.bergerak())          # terbang
print(Bebek.__mro__)             # (Bebek, Terbang, Berenang, object)
```

**MRO** (*Method Resolution Order*) adalah urutan Python mencari method. Untuk `Bebek`, urutannya `Bebek → Terbang → Berenang → object`. Karena `Terbang` lebih dulu, `bergerak()` mengembalikan `"terbang"`.

Gunakan multiple inheritance dengan hati-hati. Kebanyakan kasus lebih rapi dengan **composition**.

## Abstract Base Class

**Class abstrak** adalah class yang tidak boleh dibuat objeknya langsung. Ia menetapkan method yang wajib diisi class anak.

```python
from abc import ABC, abstractmethod


class Bentuk(ABC):
    @abstractmethod
    def luas(self):
        """Wajib dibuat oleh class anak."""

    def info(self):
        return f"Luas = {self.luas()}"


class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi ** 2


class Lingkaran(Bentuk):
    def __init__(self, r):
        self.r = r

    def luas(self):
        return round(3.14 * self.r ** 2, 2)


print(Persegi(4).info())        # Luas = 16
print(Lingkaran(7).info())      # Luas = 153.86

Bentuk()    # TypeError: tidak bisa membuat objek dari class abstrak
```

Class anak wajib membuat `luas()`. Jika lupa, objeknya tidak bisa dibuat.

## Composition: "Punya" vs "Adalah"

| Hubungan | Arti | Cara |
| --- | --- | --- |
| Inheritance | "B **adalah** A" | `class B(A)` |
| Composition | "B **punya** A" | Objek A disimpan di atribut B |

```python
class Mesin:
    def nyalakan(self):
        return "mesin menyala"


class Mobil:
    def __init__(self, merek):
        self.merek = merek
        self.mesin = Mesin()          # Mobil punya Mesin

    def nyalakan(self):
        return f"{self.merek}: {self.mesin.nyalakan()}"
```

Mobil bukan kendaraan jenis mesin. Mobil **punya** mesin. Jadi composition lebih tepat.

## Inheritance vs. Composition

| Aspek | Inheritance | Composition |
| --- | --- | --- |
| Hubungan | "adalah" | "punya" |
| Ketergantungan | Anak bergantung pada induk | Longgar, mudah ganti bagian |
| Perubahan induk | Bisa merusak anak | Tidak langsung terdampak |
| Kedalaman | Bisa bertumpuk jauh | Rata |
| Contoh | `Anjing(Hewan)` | `Mobil` menyimpan `Mesin` |

## Kesalahan yang Sering Terjadi

* **Lupa memanggil `super().__init__()`** → atribut induk tidak terpasang, muncul `AttributeError`.
* **Lupa `super()` di override** → perilaku induk hilang seluruhnya, padahal hanya ingin menambah.
* **Memakai inheritance untuk hubungan "punya"** → `Mobil(Mesin)` tidak masuk akal. Pakai composition.
* **Jenjang pewarisan terlalu dalam** → sulit dilacak. Dua sampai tiga tingkat sudah cukup.
* **Mengira semua method induk bisa dioverride** → method dengan nama `__init__` dan dunder lain punya aturan khusus.
* **Memeriksa kelas dengan `type(obj) == Kelas`** → class turunan tidak dikenali. Pakai `isinstance`.
* **Multiple inheritance tanpa memahami MRO** → method yang terpanggil bisa berbeda dari dugaan.
* **Class abstrak tidak punya `@abstractmethod`** → objeknya bisa dibuat, padahal maksudnya tidak.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
