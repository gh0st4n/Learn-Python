# Variable Scope

**Scope** (lingkup) adalah wilayah tempat sebuah variabel bisa dipakai. Variabel yang dibuat di dalam fungsi belum tentu bisa dipakai di luar fungsi, dan sebaliknya.

Memahami scope mencegah bug seperti variabel tertimpa, `UnboundLocalError`, dan data yang tertinggal antar panggilan fungsi.

Contoh lengkap yang bisa langsung dijalankan ada di [07VariableScope.py](./07VariableScope.py).

## Empat Tingkat Scope (LEGB)

Python mencari nama variabel dari yang paling dekat ke yang paling jauh:

| Urutan | Nama | Lokasi |
| --- | --- | --- |
| 1 | **L**ocal | Di dalam fungsi yang sedang berjalan |
| 2 | **E**nclosing | Di fungsi luar yang membungkus fungsi ini |
| 3 | **G**lobal | Di tingkat file (modul) |
| 4 | **B**uilt-in | Nama bawaan Python (`len`, `print`, `range`) |

```python
x = "G"    # Global


def tes_legb():
    x = "E"    # Enclosing

    def dalam():
        x = "L"    # Local
        print(x)   # L


tes_legb()
print(x)           # G
print(len([1]))    # B: len bawaan
```

Nama yang ditemukan lebih dulu yang dipakai. Variabel di luar tidak dihapus, hanya tertutup sementara.

## Lokal vs. Global

Variabel yang dibuat **di dalam fungsi** bersifat lokal. Variabel yang dibuat **di luar fungsi** (tingkat file) bersifat global.

```python
nilai = 100          # global


def baca_global():
    print(nilai)     # 100 — boleh membaca


def buat_lokal():
    nilai = 5        # lokal, bukan global
    print(nilai)     # 5


baca_global()
buat_lokal()
print(nilai)         # 100 — global tidak berubah
```

### UnboundLocalError

Fungsi boleh **membaca** variabel global. Tetapi jika fungsi **memberi nilai** ke nama itu, Python menganggapnya variabel lokal di seluruh fungsi.

```python
nilai = 100


def ubah_tanpa_global():
    print(nilai)     # UnboundLocalError
    nilai = 999      # assignment membuat `nilai` jadi lokal


ubah_tanpa_global()
```

Error ini muncul karena `nilai` sudah dianggap lokal sebelum `print` jalan.

## Keyword global

Untuk mengubah variabel global dari dalam fungsi, nyatakan `global`.

```python
pengunjung = 0


def tambah_pengunjung():
    global pengunjung
    pengunjung += 1


tambah_pengunjung()
tambah_pengunjung()
print(pengunjung)    # 2
```

Gunakan `global` seperlunya. Variabel global yang bisa berubah dari mana saja sulit dilacak.

Alternatif yang lebih rapi: simpan state di **dict** atau **objek**. Mutasi isi dict tidak butuh `global`.

```python
statistik = {"pengunjung": 0}


def tambah():
    statistik["pengunjung"] += 1


tambah()
print(statistik)    # {'pengunjung': 1}
```

## Tidak Ada Block Scope

Python tidak punya scope khusus untuk `for`, `if`, atau `with`. Variabel yang dibuat di dalamnya tetap ada setelah blok selesai, asalkan berada di tingkat fungsi/modul yang sama.

```python
for i in range(3):
    sementara = i * 10

print(i)            # 2
print(sementara)    # 20

if True:
    dari_if = "bocor"

print(dari_if)      # bocor
```

Ini berbeda dari bahasa lain (C, Java) yang membatasi variabel di dalam blok.

## Enclosing dan nonlocal

Fungsi di dalam fungsi bisa **membaca** variabel fungsi luarnya.

```python
def luar():
    pesan = "halo"

    def dalam():
        print(pesan)     # halo

    dalam()
```

Untuk **mengubah** variabel enclosing, pakai `nonlocal`:

```python
def luar():
    hitungan = 0

    def dalam():
        nonlocal hitungan
        hitungan += 1
        return hitungan

    return dalam


penghitung = luar()
print(penghitung())    # 1
print(penghitung())    # 2
print(penghitung())    # 3
```

| Keyword | Mengubah variabel di |
| --- | --- |
| `global` | Tingkat file (modul) |
| `nonlocal` | Fungsi pembungkus |
| (tanpa keyword) | Lokal fungsi sendiri |

`nonlocal` tidak bisa dipakai untuk variabel di tingkat file. Untuk itu gunakan `global`.

## Closure

**Closure** adalah fungsi yang mengingat variabel dari tempat ia dibuat, walaupun fungsi luarnya sudah selesai.

```python
def buat_pengali(faktor):
    def kali(x):
        return x * faktor     # `faktor` dari enclosing
    return kali


kali_tiga = buat_pengali(3)
kali_lima = buat_pengali(5)

print(kali_tiga(4))    # 12
print(kali_lima(4))    # 20
```

`kali_tiga` dan `kali_lima` mengingat nilai `faktor` masing-masing. Setiap panggilan `buat_pengali` membuat lingkungan baru.

Closure juga bisa menyimpan state dengan `nonlocal`:

```python
def buat_akumulator():
    total = 0

    def tambah(n):
        nonlocal total
        total += n
        return total

    return tambah


akumulasi = buat_akumulator()
print(akumulasi(10))    # 10
print(akumulasi(5))     # 15
```

## Shadowing

**Shadowing** terjadi saat variabel di lingkup dalam memakai nama yang sama dengan lingkup luar. Lingkup luar tidak berubah, tetapi tertutup di wilayah itu.

```python
angka = 10


def shadow():
    angka = 99        # menutupi global di fungsi ini
    print(angka)      # 99


shadow()
print(angka)          # 10
```

Shadowing boleh untuk nama yang memang lokal. Tetapi **jangan** menamai variabel sama dengan fungsi bawaan seperti `list`, `dict`, `sum`, `len`, atau `str`. Nama bawaan jadi tidak bisa dipakai di lingkup itu.

```python
# Jangan:
# len = 5          # len asli hilang di tingkat ini
# list = []        # list bawaan tertimpa
```

## Jebakan: Default Argumen Dievaluasi Sekali

Default argumen dihitung **satu kali** saat fungsi dibuat, bukan setiap kali dipanggil.

```python
def tambah_salah(item, wadah=[]):
    wadah.append(item)
    return wadah


print(tambah_salah("a"))    # ['a']
print(tambah_salah("b"))    # ['a', 'b'] — list yang sama dipakai lagi
```

Perbaiki dengan `None`:

```python
def tambah_benar(item, wadah=None):
    if wadah is None:
        wadah = []
    wadah.append(item)
    return wadah
```

## Pola Aman

| Masalah | Solusi |
| --- | --- |
| State yang diubah dari banyak fungsi | Simpan di class atau objek |
| Butuh banyak variabel global | Masukkan ke `dict` atau konfigurasi |
| Fungsi bergantung variabel global | Jadikan parameter |
| Konstanta | Tulis dengan nama HURUF_BESAR dan jangan diubah |
| Butuh nilai tetap saat fungsi dibuat | Ikat lewat argumen default (`i=i`) |

Fungsi yang hasilnya hanya tergantung argumen (tanpa mengubah state luar) disebut **fungsi murni**. Fungsi seperti ini mudah diuji dan tidak punya kejutan.

```python
def diskon(harga, persen):
    return harga - harga * persen / 100


print(diskon(100_000, 10))    # 90000.0
print(diskon(100_000, 10))    # 90000.0 — selalu sama
```

## Kesalahan yang Sering Terjadi

* **`UnboundLocalError`** → fungsi memberi nilai ke variabel yang juga ada di global. Tambahkan `global`, atau pakai nama lain / parameter.
* **Lupa `global` saat `x += 1`** → `UnboundLocalError`. Perlu `global x` atau `nonlocal x`.
* **Lupa `nonlocal` di fungsi bersarang** → perubahan tidak tersimpan; Python membuat variabel lokal baru.
* **Mengira variabel loop lokal ke blok** → di Python, `i` dan variabel di dalam `for`/`if` tetap ada setelah blok selesai.
* **Menamai variabel `list`, `sum`, `str`** → fungsi bawaan tertimpa. Pakai nama yang jelas.
* **Default argumen berupa list/dict kosong** → dipakai bersama semua panggilan. Pakai `None` lalu buat objek baru di dalam fungsi.
* **Terlalu banyak `global`** → alur data sulit dilacak dan fungsi saling bergantung. Bawa nilai lewat parameter dan `return`.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
