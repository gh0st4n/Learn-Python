# Custom Modules

**Custom module** adalah modul yang kita tulis sendiri. Bentuknya file `.py` biasa. Setiap fungsi, kelas, atau variabel di file itu bisa dipakai file lain lewat `import`.

Contoh lengkap yang bisa langsung dijalankan ada di [custom.py](./custom.py). File kode itu membuat modul contoh di folder sementara, jadi bisa jalan sendiri tanpa file tambahan.

## Membuat Modul Pertama

Buat file `sapa.py`:

```python
# sapa.py
def halo(nama):
    """Kembalikan sapaan untuk nama."""
    return f"Halo, {nama}!"


print("sapa.py diimport")
```

Lalu import dari file lain di folder yang sama:

```python
# main.py
import sapa

print(sapa.halo("Andi"))    # Halo, Andi!
print(sapa.halo("Budi"))    # Halo, Budi!
```

Hasil saat `main.py` dijalankan:

```text
sapa.py diimport
Halo, Andi!
Halo, Budi!
```

Nama modul adalah nama file tanpa `.py`. `sapa.py` → modul `sapa`.

## Aturan Letak File

Python hanya mencari modul di folder yang ada di `sys.path`:

1. Folder file yang sedang dijalankan.
2. Folder standard library.
3. Folder package dari `pip` (di `site-packages`).
4. Folder tambahan yang ditambahkan sendiri ke `sys.path`.

Jika modul ada di folder lain, tambahkan foldernya:

```python
import sys

sys.path.insert(0, "folder/modul")
import sapa
```

Cara ini cukup untuk belajar. Untuk proyek nyata, lebih rapi memakai package.

## from-import dan Alias

```python
# matematika.py
PHI = 3.14


def tambah(a, b):
    return a + b


def kali(a, b):
    return a * b
```

```python
# main.py
from matematika import PHI, tambah as jumlah
import matematika as mt

print(jumlah(2, 3))    # 5
print(PHI)             # 3.14
print(mt.kali(4, 5))   # 20
```

| Cara | Kelebihan | Kekurangan |
| --- | --- | --- |
| `import matematika` | Jelas asal fungsi | Harus tulis `matematika.` |
| `import matematika as mt` | Singkat | Nama `mt` kurang jelas kalau tidak lazim |
| `from matematika import tambah` | Langsung dipakai | Tidak jelas asalnya di kode panjang |

## if `__name__ == "__main__"`

Setiap modul punya atribut `__name__`:

* File **dijalankan langsung**: `__name__ == "__main__"`.
* File **diimport**: `__name__` = nama modul.

```python
# kalkulator.py
def kali(a, b):
    return a * b


print("kalkulator diimport, __name__ =", __name__)

if __name__ == "__main__":
    print("kalkulator dijalankan langsung, 3 * 4 =", kali(3, 4))
```

Hasil saat diimport dan saat dijalankan langsung:

```text
# diimport dari file lain
kalkulator diimport, __name__ = kalkulator

# dijalankan dengan: python3 kalkulator.py
kalkulator diimport, __name__ = __main__
kalkulator dijalankan langsung, 3 * 4 = 12
```

Gunakan blok ini untuk kode uji. Dengan begitu, kode uji tidak ikut berjalan saat modul dipakai file lain.

## Package

**Package** adalah folder berisi modul. File `__init__.py` menandai folder sebagai package dan bisa dipakai untuk mendaftarkan isi yang mudah diakses.

```text
alat/
├── __init__.py
├── teks.py
└── hitung.py
```

```python
# alat/teks.py
def rapikan(teks):
    return " ".join(teks.split())
```

```python
# alat/hitung.py
def tambah(a, b):
    return a + b
```

```python
# alat/__init__.py
"""Package alat: kumpulan fungsi kecil."""
from .teks import rapikan
from .hitung import tambah
```

Tanda `.` di `from .teks` artinya "modul di folder yang sama". Ini disebut **relative import**.

Sekarang package bisa dipakai:

```python
import alat
from alat import hitung, teks

print(alat.rapikan("  halo   dunia  "))   # halo dunia
print(alat.tambah(2, 3))                  # 5
print(teks.rapikan("  a   b  "))          # a b
print(hitung.tambah(10, 5))               # 15
```

Atribut penting package:

| Atribut | Isi |
| --- | --- |
| `alat.__name__` | `alat` |
| `teks.__name__` | `alat.teks` |
| `alat.__doc__` | Docstring `__init__.py` |
| `alat.__file__` | Path file `__init__.py` |

## Melihat Isi Modul

```python
import alat

print(dir(alat))            # daftar nama di modul
print(alat.__doc__)         # docstring
print(alat.__file__)        # lokasi file modul
print(alat.rapikan.__doc__) # docstring fungsi
```

`dir()` menampilkan semua nama, termasuk yang diimpor dari modul lain.

## Reload Setelah Modul Diubah

Python menyimpan modul yang sudah diimport di `sys.modules`. Mengubah file lalu `import` lagi **tidak** memuat perubahan. Program harus dijalankan ulang, atau pakai `importlib.reload`.

```python
# versi.py
NILAI = 1
```

```python
import importlib
import versi

print(versi.NILAI)          # 1

# versi.py diubah menjadi: NILAI = 2
import versi as versi_lagi
print(versi_lagi.NILAI)     # masih 1 (dari cache)

versi = importlib.reload(versi)
print(versi.NILAI)          # 2
```

Saat file diubah dalam detik yang sama, cache bytecode `__pycache__/` bisa membuat perubahan belum terbaca. Hapus folder `__pycache__/` atau jalankan ulang program.

## Menjalankan Modul sebagai Script

Package bisa punya file yang dijalankan dengan `-m`. Contoh: `alat/cetak.py` berisi cetakan laporan.

```bash
python3 -m alat.cetak
```

Aturan penting: gunakan `-m` dengan nama modul (pakai titik), bukan path file, agar relative import di dalam package tetap bekerja.

## Modul vs. Script

| Aspek | Modul | Script |
| --- | --- | --- |
| Tujuan | Dipakai file lain lewat `import` | Dijalankan langsung |
| `__name__` saat diimport | Nama modul | — |
| `__name__` saat dijalankan | `"__main__"` | `"__main__"` |
| Penanda | Isi fungsi dan kelas | Ada blok `if __name__ == "__main__"` |

Satu file `.py` bisa berperan sebagai keduanya.

## Membagikan Modul

| Cara | Untuk siapa | Contoh |
| --- | --- | --- |
| Salin file `.py` | Teman satu folder/proyek | kirim lewat chat |
| Package folder `pip` lokal | Beberapa proyek sendiri | `pip install .` |
| Upload ke PyPI | Semua orang | `pip install nama-paket` |

Untuk berbagi lewat PyPI dibutuhkan `pyproject.toml`, versi, dan dokumentasi. Itu di luar materi ini.

## Kesalahan yang Sering Terjadi

* **`ModuleNotFoundError: No module named 'sapa'`** → file modul tidak ada di folder yang sama atau foldernya belum masuk `sys.path`.
* **Menamai modul sama dengan modul bawaan (`random.py`, `json.py`)** → file sendiri yang dipakai, modul bawaan tertimpa. Ganti namanya.
* **Lupa `__init__.py`** → package tetap jalan di Python 3.3+, tetapi beberapa alat dan import relatif lebih rapi dengan file ini. Tambahkan saja.
* **Relative import dijalankan langsung (`python3 alat/teks.py`)** → `ImportError: attempted relative import with no known parent package`. Jalankan dengan `python3 -m alat.teks`.
* **`from .teks import rapikan` di file di luar package** → relative import hanya berlaku di dalam package.
* **Mengira modul dimuat ulang otomatis setelah diubah** → pakai `importlib.reload` atau jalankan ulang program.
* **Kode uji di luar blok `if __name__ == "__main__"`** → ikut berjalan setiap kali modul diimport.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
