# Functions

**Function** (fungsi) adalah blok kode bernama yang bisa dipanggil berulang kali. Fungsi menerima input (*parameter*), menjalankan proses, lalu bisa mengembalikan hasil (*return*).

Fungsi membuat kode lebih pendek, mudah dibaca, dan mudah diuji. Prinsipnya: satu fungsi, satu tugas.

Contoh lengkap yang bisa langsung dijalankan ada di [13Functions.py](./13Functions.py).

## Membuat dan Memanggil Fungsi

```python
def sapa():
    """Fungsi tanpa parameter dan tanpa return."""
    print("Halo dari dalam fungsi!")


sapa()
sapa()
```

| Bagian | Keterangan |
| --- | --- |
| `def` | kata kunci untuk membuat fungsi |
| `sapa` | nama fungsi |
| `()` | tempat parameter |
| `:` | awal blok fungsi |
| isi menjorok | badan fungsi |

Nama fungsi ditulis huruf kecil dengan garis bawah: `hitung_total`, bukan `HitungTotal`.

## Parameter dan Argumen

**Parameter** adalah nama variabel di definisi fungsi. **Argumen** adalah nilai yang dikirim saat fungsi dipanggil.

```python
def sapa_nama(nama):        # `nama` = parameter
    print("Halo,", nama)


sapa_nama("Andi")           # "Andi" = argumen
```

Jika argumen wajib tidak diisi, muncul `TypeError: missing 1 required positional argument`.

## Return

`return` mengirim nilai keluar dari fungsi dan langsung menghentikan fungsi itu.

```python
def tambah(a, b):
    return a + b


print(tambah(3, 4))         # 7
```

Fungsi tanpa `return` mengembalikan `None`.

```python
def tanpa_return(a):
    a * 2                   # hasil tidak dikembalikan


print(tanpa_return(5))      # None
```

`return` juga bisa dipakai untuk keluar lebih awal.

```python
def cek_angka(n):
    if n < 0:
        return "negatif"
    if n == 0:
        return "nol"
    return "positif"
```

## Beberapa Nilai Balik

Python membungkus beberapa nilai menjadi satu **tuple**.

```python
def bagi(a, b):
    return a // b, a % b        # sebenarnya mengembalikan tuple


hasil = bagi(7, 2)
print(hasil)                    # (3, 1)

bulat, sisa = bagi(7, 2)        # unpacking
print(bulat, sisa)              # 3 1
```

## Default Parameter

Parameter bisa punya nilai bawaan. Parameter dengan default harus ditulis **setelah** parameter wajib.

```python
def pangkat(angka, eksponen=2):
    return angka ** eksponen


print(pangkat(5))       # 25
print(pangkat(5, 3))    # 125
```

### Jebakan default mutable

Jangan pakai list, dict, atau set sebagai nilai default. Nilai default dibuat **sekali** saat fungsi didefinisikan, lalu dipakai ulang.

```python
def salah(item, daftar=[]):
    daftar.append(item)
    return daftar


print(salah("a"))       # ['a']
print(salah("b"))       # ['a', 'b'] -> seharusnya ['b']
```

Solusinya: pakai `None`, lalu buat objek baru di dalam fungsi.

```python
def benar(item, daftar=None):
    if daftar is None:
        daftar = []
    daftar.append(item)
    return daftar
```

## Keyword Argument

Argumen bisa dikirim dengan nama parameternya. Urutannya jadi bebas, dan kode lebih jelas.

```python
def buat_profil(nama, umur, kota):
    return f"{nama}, {umur} tahun, {kota}"


print(buat_profil("Andi", 20, "Jakarta"))           # posisional
print(buat_profil(kota="Bandung", umur=22, nama="Budi"))  # keyword
```

Aturan: argumen posisional dulu, baru keyword.

```python
buat_profil("Andi", kota="Jakarta", umur=20)    # benar
buat_profil(nama="Andi", 20, "Jakarta")         # SyntaxError
```

## *args — Jumlah Argumen Bebas

`*args` menampung semua argumen posisional tambahan dalam bentuk **tuple**.

```python
def jumlahkan(*angka):
    print(type(angka))      # <class 'tuple'>
    return sum(angka)


print(jumlahkan(1, 2))          # 3
print(jumlahkan(1, 2, 3, 4))    # 10
print(jumlahkan())              # 0
```

Nama `args` hanya kebiasaan. Yang penting tanda bintangnya: `*angka` juga sah.

## **kwargs — Keyword Argument Bebas

`**kwargs` menampung keyword argument tambahan dalam bentuk **dict**.

```python
def tampilkan_data(**data):
    for key, value in data.items():
        print(key, "=", value)


tampilkan_data(nama="Andi", umur=20)
# nama = Andi
# umur = 20
```

## Urutan Parameter

Urutan resmi di definisi fungsi:

```python
def lengkap(a, b=2, *args, **kwargs):
    ...
```

| Urutan | Jenis | Contoh |
| --- | --- | --- |
| 1 | parameter biasa | `a` |
| 2 | default | `b=2` |
| 3 | `*args` | `*args` |
| 4 | `**kwargs` | `**kwargs` |

```python
lengkap(1, 3, 5, 7, nama="Andi", umur=20)
# a=1, b=3, args=(5, 7), kwargs={'nama': 'Andi', 'umur': 20}
```

## Scope: Local dan Global

Variabel di dalam fungsi bersifat **local**: hanya hidup di dalam fungsi itu.

```python
global_var = "aku global"


def lihat_scope():
    local_var = "aku local"
    print(local_var)        # bisa
    print(global_var)       # bisa, global dibaca


print(local_var)            # NameError
```

Untuk **mengubah** variabel global dari dalam fungsi, pakai `global`. Ini jarang disarankan karena membuat kode sulit dilacak.

```python
angka = 10


def ubah_global():
    global angka
    angka = 99


ubah_global()
print(angka)        # 99
```

Prioritas pencarian nama: local → enclosing → global → built-in (aturan LEGB).

## Docstring

Docstring adalah string pertama di dalam fungsi. Isinya menjelaskan fungsi itu.

```python
def luas_persegi(sisi):
    """Hitung luas persegi."""
    return sisi * sisi


print(luas_persegi.__doc__)     # Hitung luas persegi.
```

Untuk fungsi yang lebih besar, tulis parameter dan nilai balik.

```python
def luas_persegi(sisi):
    """Hitung luas persegi.

    Parameter:
        sisi (int | float): panjang sisi.

    Return:
        int | float: sisi * sisi.
    """
```

## Lambda

`lambda` adalah fungsi kecil satu baris tanpa nama.

```python
kuadrat = lambda x: x ** 2
print(kuadrat(5))           # 25

tambah = lambda a, b: a + b
print(tambah(2, 3))         # 5
```

Lambda paling berguna sebagai argumen fungsi lain.

```python
angka = [3, 1, 4, 2]
print(sorted(angka, key=lambda n: -n))      # [4, 3, 2, 1]

pasangan = [("apel", 5000), ("jeruk", 7000), ("mangga", 3000)]
print(sorted(pasangan, key=lambda item: item[1]))
# [('mangga', 3000), ('apel', 5000), ('jeruk', 7000)]
```

Untuk logika lebih dari satu baris, pakai `def`.

## Type Hint

Type hint memberi petunjuk tipe data. Python **tidak** memaksa tipe ini saat runtime.

```python
def kali(a: int, b: int = 2) -> int:
    return a * b


print(kali("a", 3))     # "aaa", tetap jalan
print(kali.__annotations__)
# {'a': <class 'int'>, 'b': <class 'int'>, 'return': <class 'int'>}
```

Type hint berguna untuk editor, pembaca kode, dan alat pemeriksa seperti `mypy`.

## Kapan Membuat Fungsi?

Buat fungsi jika:

* Kode yang sama dipakai lebih dari sekali.
* Satu blok kode punya satu tugas yang jelas.
* Kode perlu diuji terpisah.
* Nama fungsi yang baik membuat kode utama lebih mudah dibaca.

## Kesalahan yang Sering Terjadi

* **`TypeError: missing required positional argument`** → argumen wajib belum diisi.
* **`TypeError: got an unexpected keyword argument`** → nama parameter salah tulis.
* **`TypeError: positional argument follows keyword argument`** → posisional harus sebelum keyword.
* **Default `[]` atau `{}`** → nilainya dipakai ulang antar panggilan. Pakai `None`.
* **Lupa `return`** → fungsi mengembalikan `None`.
* **`NameError` di luar fungsi** → variabel local tidak terlihat dari luar.
* **Mengubah global tanpa `global`** → Python membuat variabel local baru, bukan mengubah global.
* **`*args` dianggap list** → isinya tuple.
* **Mengira type hint menolak tipe salah** → type hint tidak dipaksa saat runtime.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
