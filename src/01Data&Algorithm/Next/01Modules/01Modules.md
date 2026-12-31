# Modules

**Module** adalah file Python berisi pernyataan dan definisi. File `example.py` adalah sebuah modul, dan nama modulnya `example`.

```
example.py   →  nama modul: example
```

Modul dipakai untuk memecah program besar jadi beberapa file kecil yang rapi. Modul juga membuat kode bisa dipakai ulang di file lain.

Contoh lengkap yang bisa langsung dijalankan ada di [01Modules.py](./01Modules.py).

## Kenapa Pakai Modul?

| Alasan | Penjelasan |
| --- | --- |
| Program lebih rapi | File besar dipecah per tugas |
| Kode dipakai ulang | Fungsi sekali tulis, dipakai di banyak file |
| Mudah dirawat | Perbaikan cukup di satu file |
| Berbagi kode | Modul bisa dibagikan lewat `pip` |
| Menghindari nama bentrok | Isi modul punya ruang nama sendiri |

## Dua Jenis Modul

| Jenis | Contoh | Sumber |
| --- | --- | --- |
| Modul bawaan (*built-in*) | `math`, `random`, `json`, `os`, `sys`, `datetime` | Sudah ada saat Python dipasang |
| Modul buatan sendiri | `sapa.py`, `cnn.py` | Kita tulis sendiri |
| Modul pihak ketiga | `requests`, `numpy`, `pandas` | Dipasang lewat `pip` |

Modul bawaan dan modul lain dari Python disebut **standard library**. Isinya lebih dari 200 modul, siap pakai tanpa `pip`.

## Cara Import

| Cara | Contoh | Pemakaian |
| --- | --- | --- |
| `import` | `import math` | `math.sqrt(16)` |
| `import` + alias | `import math as m` | `m.sqrt(16)` |
| `from ... import` | `from math import sqrt` | `sqrt(16)` |
| `from ... import` + alias | `from math import sqrt as akar` | `akar(16)` |
| Impor semua | `from math import *` | `sqrt(16)` — hindari |

```python
import math
import math as m
from math import sqrt, pi

print(math.sqrt(16))    # 4.0
print(m.sqrt(25))       # 5.0
print(sqrt(25))         # 5.0
print(round(pi, 4))     # 3.1416
```

**Hindari `from math import *`.** Semua nama masuk ke ruang nama file dan bisa menimpa nama lain tanpa disadari. Lebih jelas impor nama yang dipakai saja.

## Contoh Modul Bawaan

### math

```python
import math

print(math.sqrt(16))          # 4.0
print(math.pi)                # 3.14159...
print(math.floor(3.7))        # 3
print(math.ceil(3.2))         # 4
print(math.factorial(5))      # 120
```

### random

```python
import random

random.seed(42)                                  # seed tetap -> hasil sama tiap run
print(random.randint(1, 100))                    # 1 sampai 100
print(random.choice(["batu", "kertas", "gunting"]))

kartu = [1, 2, 3, 4, 5]
random.shuffle(kartu)                            # urutan diubah di tempat
```

### datetime

```python
from datetime import date, timedelta

awal = date(2026, 1, 1)
print(awal)                          # 2026-01-01
print(awal.isoformat())              # '2026-01-01'
print(awal + timedelta(days=30))     # 2026-01-31
print((date(2026, 12, 31) - awal).days)   # 364
```

### json

`json` mengubah `dict` dan `list` menjadi teks, dan sebaliknya. Cocok untuk simpan data atau kirim lewat API.

```python
import json

siswa = {"nama": "Andi", "nilai": [80, 90, 75], "aktif": True}

teks = json.dumps(siswa)       # dict -> teks JSON
kembali = json.loads(teks)     # teks JSON -> dict

print(kembali["nama"])         # Andi
print(kembali == siswa)        # True
```

Gunakan `indent=2` di `json.dumps` agar teks lebih mudah dibaca.

### os dan sys

```python
import os
import sys

print(os.path.join("data", "file.txt"))          # gabung path
print(os.path.basename("/home/user/catatan.txt")) # catatan.txt
print(sys.version_info.major, sys.version_info.minor)
print(sys.argv[0])                               # nama file yang dijalankan
```

## Melihat Isi Modul

`dir()` menampilkan semua nama di modul. `help()` menampilkan dokumentasinya.

```python
import math

print(dir(math))        # daftar nama di math
help(math.sqrt)         # tampilkan penjelasan fungsi
print(math.sqrt.__doc__)  # docstring singkat, tanpa mode help
```

## Modul Buatan Sendiri

Buat file `sapa.py` di folder yang sama dengan file pemakai:

```python
# sapa.py
def halo(nama):
    return f"Halo, {nama}!"


if __name__ == "__main__":
    print("sapa.py dijalankan langsung")
```

Lalu import di file lain:

```python
# main.py
import sapa

print(sapa.halo("Andi"))    # Halo, Andi!
```

Aturan penting:

| Aturan | Alasan |
| --- | --- |
| File modul ada di folder yang sama, atau foldernya masuk `sys.path` | Python hanya mencari di `sys.path` |
| Nama file tidak sama dengan modul bawaan (`math.py`, `json.py`) | Bisa menimpa modul bawaan |
| Python membuat `__pycache__/` saat modul diimport | Cache bytecode, normal dan boleh diabaikan |

### if `__name__ == "__main__"`

Saat file dijalankan langsung, nilai `__name__` adalah `"__main__"`. Saat file diimport, nilainya nama modul (`"sapa"`).

```python
if __name__ == "__main__":
    print("hanya jalan kalau file ini dijalankan langsung")
```

Blok ini mencegah kode uji ikut berjalan saat modul diimport file lain.

## Package: Folder Berisi Modul

**Package** adalah folder berisi modul-modul. File `__init__.py` menandai folder sebagai package (Python 3.3+ tetap bisa tanpa file ini, tetapi menambahkannya tetap praktik yang baik).

```text
proyek/
├── main.py
└── alat/
    ├── __init__.py
    ├── teks.py
    └── angka.py
```

```python
# main.py
from alat import teks, angka

print(teks.rapikan("  halo  "))
print(angka.tambah(2, 3))
```

## Modul Pihak Ketiga

Modul dari luar dipasang dengan `pip`. Sebaiknya pakai virtual environment (*venv*) agar tidak mengganggu Python sistem.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install requests
pip freeze > requirements.txt
```

Lalu pakai seperti modul biasa:

```python
import requests

print(requests.get("https://example.com").status_code)
```

## Kesalahan yang Sering Terjadi

* **`ModuleNotFoundError: No module named 'sapa'`** → file modul tidak ada di folder yang sama atau foldernya belum masuk `sys.path`.
* **Menamai file sendiri `random.py` atau `math.py`** → modul buatan menimpa modul bawaan. Ganti namanya.
* **Memakai `from math import *`** → nama saling timpa tanpa disadari. Impor nama yang perlu saja.
* **Mengira `import` selalu menjalankan ulang isi modul** → modul hanya dieksekusi sekali per proses, lalu disimpan di `sys.modules`.
* **Lupa `if __name__ == "__main__"`** → kode uji di modul ikut berjalan saat diimport.
* **Mengubah modul lalu tidak melihat perubahan** → jalankan ulang program. Python tidak memuat ulang modul yang sudah diimport.
* **Memasang paket dengan `pip install` tanpa venv** → paket bercampur dengan Python sistem. Pakai venv.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
