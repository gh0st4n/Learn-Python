# Decorators

**Decorator** adalah fungsi yang menerima fungsi lain, menambah perilaku, lalu mengembalikan fungsi baru. Decorator dipakai untuk menambah fitur (log, ukur waktu, validasi, cache) tanpa mengubah isi fungsi asli.

Contoh lengkap yang bisa langsung dijalankan ada di [04Decorators.py](./04Decorators.py).

## Dasar: Fungsi adalah Objek

Decorator berdiri di atas sifat Python: fungsi adalah objek. Fungsi bisa disimpan, dikirim, dan dikembalikan seperti nilai biasa.

```python
def sapa(nama):
    return f"Halo, {nama}"


ucap = sapa                 # simpan fungsi di variabel
print(ucap("Andi"))         # Halo, Andi

def panggil(fungsi, argumen):   # fungsi jadi argumen
    return fungsi(argumen)

print(panggil(sapa, "Budi"))    # Halo, Budi

def buat_penyapa(awalan):       # fungsi dikembalikan dari fungsi
    def penyapa(nama):
        return f"{awalan}, {nama}"
    return penyapa
```

## Membuat Decorator Pertama

```python
def catat(fungsi):
    """Decorator: cetak nama fungsi sebelum dan sesudah dipanggil."""

    def pembungkus(*args, **kwargs):
        print(f"-> memanggil {fungsi.__name__}")
        hasil = fungsi(*args, **kwargs)
        print(f"<- selesai: {hasil!r}")
        return hasil

    return pembungkus
```

Tiga bagian penting:

| Bagian | Tugas |
| --- | --- |
| `catat(fungsi)` | Menerima fungsi asli |
| `pembungkus(*args, **kwargs)` | Fungsi baru yang menambah perilaku lalu memanggil fungsi asli |
| `return pembungkus` | Mengembalikan fungsi baru |

Cara memakai secara manual:

```python
def tambah(a, b):
    return a + b


tambah_tercatat = catat(tambah)
print(tambah_tercatat(2, 3))    # 5
```

## Sintaks `@`

Sintaks `@` adalah singkatan dari cara manual di atas.

```python
@catat
def kali(a, b):
    return a * b
```

Bentuk ini sama dengan:

```python
def kali(a, b):
    return a * b

kali = catat(kali)
```

Saat `kali(4, 5)` dipanggil, yang berjalan adalah `pembungkus(4, 5)`.

## functools.wraps: Jaga Nama dan Docstring

Setelah dibungkus, fungsi baru kehilangan nama asli. `kali.__name__` menjadi `"pembungkus"`, dan docstring hilang.

Perbaiki dengan `@wraps`:

```python
from functools import wraps


def dengan_wraps(fungsi):
    @wraps(fungsi)
    def pembungkus(*args, **kwargs):
        return fungsi(*args, **kwargs)
    return pembungkus


@dengan_wraps
def luas(p, l):
    """Hitung luas persegi panjang."""
    return p * l
```

| Tanpa `wraps` | Dengan `wraps` |
| --- | --- |
| `__name__` = `pembungkus` | `__name__` = `luas` |
| `__doc__` = `None` | `__doc__` = docstring asli |

Selalu pakai `@wraps(fungsi)` di dalam decorator.

## Decorator dengan Argumen

Decorator yang butuh pengaturan (misal "ulangi 3 kali") butuh satu lapisan lagi:

```python
def ulangi(jumlah):
    """Decorator factory: jalankan fungsi sebanyak `jumlah` kali."""

    def dekorator(fungsi):
        @wraps(fungsi)
        def pembungkus(*args, **kwargs):
            hasil = None
            for _ in range(jumlah):
                hasil = fungsi(*args, **kwargs)
            return hasil
        return pembungkus

    return dekorator


@ulangi(3)
def cet_progres():
    print("proses berjalan...")
```

Perhatikan tiga lapisan: `ulangi(3)` → `dekorator` → `pembungkus`.

## Contoh: Validasi Input

```python
def butuh_positif(fungsi):
    @wraps(fungsi)
    def pembungkus(n):
        if n < 0:
            raise ValueError(f"{fungsi.__name__} butuh angka positif, dapat {n}")
        return fungsi(n)
    return pembungkus


@butuh_positif
def akar(n):
    return n ** 0.5


print(akar(16))    # 4.0
akar(-4)           # ValueError
```

Polanya: cek dulu, panggil fungsi asli jika aman, lempar error jika tidak.

## Menumpuk Beberapa Decorator

```python
@tambah_log
@tambah_cek
def hantar(x):
    print("fungsi jalan")
    return x * 2
```

Urutan pemakaian:

1. `tambah_cek` membungkus `hantar` lebih dulu.
2. `tambah_log` membungkus hasilnya.
3. Setara dengan `hantar = tambah_log(tambah_cek(hantar))`.

Saat dipanggil, lapisan terluar (`tambah_log`) berjalan lebih dulu:

```text
[log] sebelum
[cek] sebelum
[fungsi] jalan
[cek] sesudah
[log] sesudah
```

## Decorator Berbasis Class

Objek bisa jadi decorator jika punya method `__call__`.

```python
class HitungPanggilan:
    def __init__(self, fungsi):
        self.fungsi = fungsi
        self.jumlah = 0
        wraps(fungsi)(self)

    def __call__(self, *args, **kwargs):
        self.jumlah += 1
        return self.fungsi(*args, **kwargs)


@HitungPanggilan
def dobel(x):
    return x * 2


dobel(3)
dobel(4)
print(dobel.jumlah)    # 2
```

Kelebihan: state (`jumlah`) tersimpan di objek.

## Decorator Bawaan Python

| Decorator | Kegunaan |
| --- | --- |
| `@lru_cache` | Simpan hasil fungsi agar tidak dihitung ulang |
| `@staticmethod` | Method yang tidak butuh `self` |
| `@classmethod` | Method yang menerima `cls` |
| `@property` | Ubah method jadi atribut |

```python
from functools import lru_cache


@lru_cache(maxsize=None)
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


print(fib(40))              # 102334155
print(fib.cache_info())     # data cache
```

```python
class Alat:
    @staticmethod
    def tambah(a, b):
        return a + b

    @classmethod
    def nama_kelas(cls):
        return cls.__name__


print(Alat.tambah(2, 3))    # 5
print(Alat.nama_kelas())    # Alat
```

Decorator juga dipakai untuk mengukur waktu fungsi:

```python
from time import perf_counter


def ukur_waktu(fungsi):
    @wraps(fungsi)
    def pembungkus(*args, **kwargs):
        mulai = perf_counter()
        hasil = fungsi(*args, **kwargs)
        print(f"{fungsi.__name__} butuh {(perf_counter() - mulai) * 1000:.3f} ms")
        return hasil
    return pembungkus
```

## Kesalahan yang Sering Terjadi

* **Lupa `return pembungkus`** → nama fungsi jadi `None` dan tidak bisa dipanggil.
* **Lupa `return fungsi(...)` di dalam pembungkus** → fungsi selalu mengembalikan `None`.
* **Tidak memakai `*args, **kwargs`** → fungsi dengan jumlah argumen lain gagal dipanggil.
* **Tidak memakai `@wraps`** → nama dan docstring asli hilang, traceback membingungkan.
* **Menulis `@dekorator()` padahal dekorator tidak punya argumen** → `TypeError`. Tanpa tanda kurung untuk dekorator biasa; dengan kurung hanya untuk decorator factory.
* **Salah urutan saat menumpuk decorator** → hasil berbeda. Ingat: yang paling dekat ke `def` membungkus lebih dulu.
* **Decorator yang sama memodifikasi state saat diimport** → kode di dalam dekorator jalan saat `def` dibaca, bukan saat fungsi dipanggil.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
