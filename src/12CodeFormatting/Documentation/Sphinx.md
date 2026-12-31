# Sphinx

**Sphinx** adalah alat untuk membuat dokumentasi dari teks sumber. Sphinx mengubah file **reStructuredText** (`.rst`) atau **Markdown** menjadi situs HTML, PDF, atau format lain.

Sphinx dibuat oleh Georg Brandl dan dipakai untuk mendokumentasikan Python sendiri. Sphinx bisa membaca **docstring** di kode Python lewat ekstensi `autodoc`, sehingga dokumentasi dan kode tidak terpisah.

Materi ini bagian dari [Code Formatting](../00INDEX.md). Daftar materi lain ada di [README.md](../../../README.md).

## Kenapa Sphinx?

| Fitur | Manfaat |
| --- | --- |
| `autodoc` | Ambil dokumentasi langsung dari docstring |
| `intersphinx` | Tautan ke dokumentasi Python dan library lain |
| Tema | Tampilan siap pakai (Furo, Read the Docs, Alabaster) |
| Banyak output | HTML, PDF (LaTeX), e-book |
| Pencarian | Pencarian bawaan di hasil HTML |
| Dipakai luas | Dokumentasi Python, NumPy, Django, dan lainnya |

## Instalasi

```bash
# di virtualenv proyek
pip install sphinx

# tema populer
pip install furo

# cek versi
sphinx-build --version
```

## Memulai Proyek Dokumentasi

```bash
mkdir docs
cd docs
sphinx-quickstart
```

`sphinx-quickstart` bertanya nama proyek, penulis, bahasa, dan versi. Hasilnya struktur seperti ini:

```text
docs/
├── Makefile
├── make.bat
├── build/              # hasil build (jangan di-commit)
└── source/
    ├── conf.py         # konfigurasi Sphinx
    ├── index.rst       # halaman utama
    └── _static/
```

## conf.py

`conf.py` berisi konfigurasi proyek. Contoh bagian penting:

```python
project = "Proyek Saya"
author = "Gh0sT4n"
release = "1.0.0"

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
]

html_theme = "furo"
templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]
```

| Kunci | Fungsi |
| --- | --- |
| `project` | Nama proyek |
| `extensions` | Daftar ekstensi Sphinx |
| `html_theme` | Tema HTML |
| `exclude_patterns` | File yang tidak diproses |
| `html_static_path` | Folder aset statis (gambar, CSS) |

## Menulis Halaman

Halaman utama `source/index.rst` memakai **reStructuredText**:

```text
Proyek Saya
===========

Dokumentasi singkat untuk proyek ini.

.. toctree::
   :maxdepth: 2

   panduan
   api
```

Halaman lain, misalnya `source/panduan.rst`:

```text
Panduan Cepat
=============

Ini halaman panduan.

Langkah
-------

1. Pasang package
2. Jalankan program
3. Baca dokumentasi

.. note::

   Ini kotak catatan.
```

Markup reStructuredText yang sering dipakai:

| Markup | Hasil |
| --- | --- |
| `Judul` lalu `=====` | Judul |
| `Subjudul` lalu `-----` | Subjudul |
| `**tebal**` | **tebal** |
| `` `kode` `` | `kode` |
| `.. code-block:: python` | Blok kode |
| `.. note::` | Kotak catatan |
| `.. warning::` | Kotak peringatan |
| `.. toctree::` | Daftar isi bertingkat |

## Build HTML

```bash
# dari folder docs
sphinx-build -b html source build/html

# atau lewat make
make html
```

Buka `docs/build/html/index.html` di browser. Setiap kali `.rst`/`.py` berubah, jalankan build lagi.

Mode *watch* yang berguna saat menulis:

```bash
sphinx-autobuild source build/html
```

`sphinx-autobuild` membuka browser dan membangun ulang setiap ada perubahan (`pip install sphinx-autobuild`).

## autodoc: Dokumentasi dari Docstring

Aktifkan `sphinx.ext.autodoc` di `conf.py`, lalu tulis file `source/api.rst`:

```text
API
===

.. automodule:: app
   :members:
   :undoc-members:
   :show-inheritance:
```

Sphinx akan membaca modul `app` dan menampilkan semua class dan fungsinya.

Contoh kode dengan docstring:

```python
def hitung_luas(p: float, l: float) -> float:
    """Hitung luas persegi panjang.

    :param p: panjang
    :param l: lebar
    :return: luas (p * l)
    """
    return p * l


print(hitung_luas(3, 4))      # 12
print(hitung_luas.__doc__)
```

Sphinx membutuhkan package proyek bisa diimpor. Jalankan `sphinx-build` dari root proyek atau tambahkan path ke `sys.path` di `conf.py`:

```python
import os
import sys

sys.path.insert(0, os.path.abspath(".."))
```

## Napoleon: Docstring Gaya Google/NumPy

Ekstensi `sphinx.ext.napoleon` membuat Sphinx memahami docstring gaya **Google** atau **NumPy**.

```python
def bagi(a: float, b: float) -> float:
    """Bagi dua angka.

    Args:
        a: pembilang
        b: penyebut

    Returns:
        Hasil pembagian.

    Raises:
        ZeroDivisionError: Jika b bernilai 0.
    """
    if b == 0:
        raise ZeroDivisionError("b tidak boleh 0")
    return a / b


print(bagi(10, 2))            # 5.0
```

Tanpa `napoleon`, gaya `:param:` (reST) tetap didukung.

## Tema dan Kustomisasi

```python
html_theme = "furo"                     # atau "sphinx_rtd_theme"
html_title = "Dokumentasi Proyek Saya"
html_static_path = ["_static"]
```

| Tema | Ciri |
| --- | --- |
| `alabaster` | Bawaan Sphinx, sederhana |
| `furo` | Modern, bersih, populer |
| `sphinx_rtd_theme` | Mirip Read the Docs |
| `pydata_sphinx_theme` | Mirip dokumentasi NumPy/Pandas |

CSS tambahan bisa diletakkan di `_static/custom.css` dan didaftarkan lewat `html_css_files = ["custom.css"]`.

## Menulis dengan Markdown (MyST)

Sphinx aslinya memakai reStructuredText. Jika ingin menulis dokumentasi dalam Markdown, pasang ekstensi **MyST**:

```bash
pip install myst-parser
```

Tambahkan di `conf.py`:

```python
extensions = ["myst_parser"]
source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}
```

Sekarang file `.md` bisa dipakai sebagai halaman dokumentasi.

## Publikasi ke Read the Docs

**Read the Docs** adalah layanan gratis untuk membangun dan meng-hosting dokumentasi Sphinx.

1. Buat akun di <https://readthedocs.org>.
2. Impor repositori GitHub.
3. Read the Docs membaca `.readthedocs.yaml` di root repo:

```yaml
version: 2

build:
  os: ubuntu-22.04
  tools:
    python: "3.12"

sphinx:
  configuration: docs/source/conf.py

python:
  install:
    - requirements: docs/requirements.txt
```

File `docs/requirements.txt` berisi:

```text
sphinx
furo
```

Setelah itu, setiap push ke branch utama akan membangun dokumentasi otomatis.

## Sphinx di CI

```yaml
# .github/workflows/docs.yml
name: docs
on: [push, pull_request]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r docs/requirements.txt
      - run: sphinx-build -W -b html docs/source docs/build/html
```

Opsi `-W` membuat peringatan (*warning*) dianggap error. Ini berguna agar tautan rusak atau referensi salah ketahuan.

## Sphinx vs. MkDocs

| Aspek | Sphinx | MkDocs |
| --- | --- | --- |
| Format sumber | reStructuredText, Markdown (MyST) | Markdown |
| Autodoc dari docstring | Sangat kuat | Terbatas (perlu plugin) |
| Kurva belajar | Lebih curam | Ramah pemula |
| Cocok untuk | Dokumentasi API/library | Situs dokumentasi umum |
| Tema populer | Furo, Read the Docs | Material for MkDocs |

## Kapan Pakai Sphinx?

| Kebutuhan | Pilihan |
| --- | --- |
| Dokumentasi API dari docstring | Sphinx + `autodoc` |
| Library Python publik | Sphinx |
| Situs dokumentasi sederhana | MkDocs |
| Menulis Markdown saja | MkDocs atau Sphinx + MyST |

## Kesalahan yang Sering Terjadi

* **Menjalankan `sphinx-build` dari folder yang salah** → Sphinx tidak menemukan `conf.py`. Jalankan dari folder `docs` atau tunjuk path `source`.
* **`autodoc` tidak menampilkan apa pun** → modul tidak bisa diimpor. Tambahkan path proyek ke `sys.path` di `conf.py`.
* **Lupa menambahkan halaman ke `toctree`** → halaman dibangun tetapi tidak muncul di navigasi dan memunculkan peringatan "document isn't included in any toctree".
* **Format direktif salah** → `.. note::` butuh dua titik diikuti spasi. `.. automodule::` juga.
* **Indentasi reStructuredText salah** → konten di bawah direktif harus menjorok konsisten (biasanya 3 spasi).
* **Build gagal karena warning** → `-W` mengubah warning jadi error. Perbaiki warning atau hapus `-W` sementara.
* **Tema tidak ditemukan** → package tema belum dipasang (`pip install furo`).
* **Menulis docstring gaya Google tanpa `napoleon`** → Sphinx tidak memformat `Args:`/`Returns:` dengan benar.
* **Meng-commit folder `build/`** → hasil build besar dan tidak perlu. Tambahkan ke `.gitignore`.
* **Mengira Sphinx membaca docstring otomatis** → perlu ekstensi `autodoc` dan direktif `automodule`/`autofunction`.
* **Lupa memasang Sphinx di CI** → build gagal. Pasang dari `requirements.txt`.
* **Sintaks Markdown di file `.rst`** → reStructuredText dan Markdown berbeda. Pakai MyST untuk file `.md`.

## Ringkasan

| Perintah / bagian | Fungsi |
| --- | --- |
| `pip install sphinx` | Pasang Sphinx |
| `sphinx-quickstart` | Buat proyek dokumentasi |
| `sphinx-build -b html source build/html` | Build HTML |
| `make html` | Build lewat Makefile |
| `conf.py` | Konfigurasi proyek |
| `index.rst` | Halaman utama |
| `sphinx.ext.autodoc` | Ambil docstring sebagai dokumentasi |
| `sphinx.ext.napoleon` | Dukung docstring gaya Google/NumPy |
| `myst-parser` | Dukungan Markdown |

Contoh proyek Sphinx ada di [example/](./example/).

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
