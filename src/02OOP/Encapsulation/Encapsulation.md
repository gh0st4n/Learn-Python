# Encapsulation

**Encapsulation** (enkapsulasi) adalah cara menyembunyikan data di dalam objek. Data hanya diubah lewat method atau `property` yang sudah dijaga, bukan langsung dari luar.

Tujuannya: objek selalu berada pada keadaan yang benar. Contoh: saldo rekening tidak bisa berubah jadi angka negatif sesuka hati.

Contoh lengkap yang bisa langsung dijalankan ada di [Encapsulation.py](./Encapsulation.py). Pengantar OOP ada di [OOP.md](../OOP.md).

## Atribut Publik

Tanpa encapsulation, semua atribut bebas diakses dan diubah dari luar.

```python
class RekeningPublik:
    def __init__(self, saldo):
        self.saldo = saldo


r = RekeningPublik(100_000)
r.saldo = -500_000        # lolos tanpa peringatan
print(r.saldo)            # -500000
```

Tidak ada yang salah secara sintaks, tetapi data jadi tidak masuk akal.

## Tiga Tingkat Akses di Python

| Bentuk | Nama | Arti | Bisa diakses dari luar? |
| --- | --- | --- | --- |
| `saldo` | Publik | Aman dipakai siapa saja | Ya |
| `_saldo` | Protected | Internal, jangan disentuh dari luar | Ya (hanya kesepakatan) |
| `__saldo` | Private | Disembunyikan lewat *name mangling* | TIDAK (diubah nama) |

Python tidak punya keyword `private` seperti Java. Semua pengamanan di Python berbasis kesepakatan, bukan larangan mutlak.

## Protected dengan `_`

Satu garis bawah `_` berarti "ini internal, jangan pakai dari luar". Python tidak mencegah aksesnya.

```python
class RekeningProtected:
    def __init__(self, saldo):
        self._saldo = saldo

    def saldo_aman(self):
        return self._saldo


rp = RekeningProtected(100_000)
print(rp.saldo_aman())    # 100000
print(rp._saldo)          # 100000 — masih bisa, tapi melanggar kesepakatan
```

## Private dengan `__`

Dua garis bawah `__` memicu **name mangling**. Python mengganti nama atribut menjadi `_NamaKelas__nama`.

```python
class RekeningPrivate:
    def __init__(self, saldo):
        self.__saldo = saldo

    def saldo_aman(self):
        return self.__saldo


rpr = RekeningPrivate(100_000)
print(rpr.saldo_aman())            # 100000
print(hasattr(rpr, "__saldo"))     # False
print(rpr.__dict__)                # {'_RekeningPrivate__saldo': 100000}
```

Mangling mencegah kesalahan tidak sengaja, bukan keamanan penuh. Orang tetap bisa mengakses `rpr._RekeningPrivate__saldo` jika mau. Itu cukup: kode luar tahu bahwa ia sedang melanggar aturan.

Name mangling juga dipakai untuk atribut yang tidak boleh bentrok dengan atribut class anak.

## Property

`@property` membuat method bisa diakses seperti atribut biasa, tanpa tanda kurung.

```python
class Rekening:
    def __init__(self, saldo=0):
        self._saldo = saldo

    def setor(self, jumlah):
        if jumlah <= 0:
            raise ValueError("jumlah setor harus positif")
        self._saldo += jumlah

    def tarik(self, jumlah):
        if jumlah <= 0:
            raise ValueError("jumlah tarik harus positif")
        if jumlah > self._saldo:
            raise ValueError("saldo tidak cukup")
        self._saldo -= jumlah

    @property
    def saldo(self):
        return self._saldo


rek = Rekening()
rek.setor(100_000)
print(rek.saldo)      # 100000 — tanpa tanda kurung
```

Karena tidak ada setter, `saldo` menjadi **read-only**:

```python
rek.saldo = 999_999    # AttributeError: property has no setter
```

## Property Setter dengan Validasi

Tambahkan `@nama.setter` untuk mengizinkan perubahan, lengkap dengan validasi.

```python
class Nilai:
    def __init__(self, nama, skor):
        self.nama = nama
        self.skor = skor          # lewat setter, jadi divalidasi

    @property
    def skor(self):
        return self._skor

    @skor.setter
    def skor(self, nilai):
        if not isinstance(nilai, (int, float)):
            raise TypeError("skor harus angka")
        if not 0 <= nilai <= 100:
            raise ValueError("skor harus 0 sampai 100")
        self._skor = nilai


n = Nilai("Andi", 80)
n.skor = 95            # aman
n.skor = 150           # ValueError
n.skor = "A"           # TypeError
```

Pola ini disebut juga **getter** dan **setter**. Di Python, getter dan setter ditulis dengan `property`, bukan method `get_x()` / `set_x()` ala Java.

## Property Terhitung

Property bisa menghitung nilai dari atribut lain. Nilainya tidak disimpan, jadi selalu ikut berubah saat atribut berubah.

```python
class PersegiPanjang:
    def __init__(self, panjang, lebar):
        self.panjang = panjang
        self.lebar = lebar

    @property
    def luas(self):
        return self.panjang * self.lebar

    @property
    def keliling(self):
        return 2 * (self.panjang + self.lebar)


pp = PersegiPanjang(5, 3)
print(pp.luas)        # 15
pp.panjang = 10
print(pp.luas)        # 30 — otomatis ikut
```

Ini lebih aman daripada menyimpan `self.luas = panjang * lebar` yang bisa basi.

## Property Deleter

`del obj.atribut` bisa diatur dengan `@nama.deleter`.

```python
class Suhu:
    def __init__(self):
        self._riwayat = []

    @property
    def riwayat(self):
        return list(self._riwayat)       # salinan, aman dari luar

    @riwayat.setter
    def riwayat(self, nilai):
        self._riwayat.append(nilai)

    @riwayat.deleter
    def riwayat(self):
        self._riwayat.clear()


s = Suhu()
s.riwayat = 30
s.riwayat = 32
print(s.riwayat)      # [30, 32]
del s.riwayat
print(s.riwayat)      # []
```

## Pola Aman: Kembalikan Salinan

Jika atribut internal berupa list atau dict, jangan kembalikan objek aslinya. Kembalikan salinan agar luar tidak bisa mengubah isi internal secara diam-diam.

```python
class Keranjang:
    def __init__(self):
        self._items = []

    def lihat(self):
        return [dict(item) for item in self._items]    # salinan

    def tambah(self, nama, jumlah=1):
        if jumlah <= 0:
            raise ValueError("jumlah harus positif")
        self._items.append({"nama": nama, "jumlah": jumlah})

    @property
    def total_item(self):
        return sum(item["jumlah"] for item in self._items)
```

Dengan salinan, `k.lihat()` aman dipegang pemanggil.

## Encapsulation yang Baik

| Kebiasaan | Alasan |
| --- | --- |
| Semua atribut internal pakai `_` | Tanda jelas untuk kode lain |
| Ubah data lewat method | Validasi dan aturan bisnis terjaga |
| Data read-only pakai `@property` tanpa setter | Tidak bisa diubah sembarangan |
| Validasi di setter, bukan di pemanggil | Aturan cukup ditulis sekali |
| Kembalikan salinan dari getter list/dict | Isi internal tidak bisa diubah dari luar |
| Jangan bikin `get_x()`/`set_x()` | Di Python, pakai `property` |

## Kesalahan yang Sering Terjadi

* **Mengira `__private` benar-benar aman** → name mangling hanya mengubah nama. Jangan simpan rahasia bergantung pada `_` atau `__`.
* **Memakai `_private` lalu diubah dari luar** → melanggar kesepakatan dan berisiko saat kode berubah.
* **Lupa `@property` sebelum `def saldo`** → `obj.saldo` jadi method, harus dipanggil `obj.saldo()`.
* **Setter tanpa validasi** → encapsulation tidak ada gunanya, data tetap bisa tidak valid.
* **Mengembalikan `self._items` langsung** → list internal bisa diubah dari luar. Kembalikan salinan.
* **Setter dan getter memakai nama atribut sama** → `self._saldo` di property `saldo` aman, tetapi menulis `self.saldo = ...` di dalam setter memicu pengulangan tanpa akhir.
* **Property berlebihan untuk atribut sederhana** → tidak semua atribut butuh property. Mulai dari atribut publik biasa; tambah property saat butuh validasi.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
