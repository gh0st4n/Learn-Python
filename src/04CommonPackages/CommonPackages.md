# Common Packages

Python punya ekosistem package yang besar. Untuk hampir semua pekerjaan ada package siap pakai: mengambil data dari web, mengolah tabel, membuat grafik, menguji kode, sampai membuat aplikasi web.

Materi ini memperkenalkan package yang paling sering dipakai, dikelompokkan per kebutuhan.

## Module, Package, dan Library

| Istilah | Arti | Contoh |
| --- | --- | --- |
| **Module** | Satu file `.py` berisi fungsi, class, dan variabel | `math`, `json` |
| **Package** | Folder berisi modul dan sub-package | `requests`, `pandas` |
| **Library** | Kumpulan package untuk satu tujuan | NumPy, Django |
| **Standard library** | Package bawaan Python | `os`, `sys`, `datetime` |
| **Pihak ketiga** | Package dari PyPI | `requests`, `pytest` |

Semua package di materi ini adalah **pihak ketiga**. Pasang dulu dengan pip, uv, atau alat lain. Cara memasang ada di [PackageManager.md](../03PackageManagers/PackageManager.md).

## Kebutuhan Web dan HTTP

| Package | Kegunaan | Perintah pasang |
| --- | --- | --- |
| `requests` | Mengirim permintaan HTTP sederhana | `pip install requests` |
| `httpx` | HTTP modern, mendukung async | `pip install httpx` |
| `flask` | Framework web kecil | `pip install flask` |
| `fastapi` | Framework API modern berbasis async | `pip install fastapi uvicorn` |
| `django` | Framework web lengkap (ORM, admin, auth) | `pip install django` |

```python
import requests

res = requests.get("https://api.github.com", timeout=10)
print(res.status_code)          # 200
```

## Olah Data dan Angka

| Package | Kegunaan | Perintah pasang |
| --- | --- | --- |
| `numpy` | Array dan hitungan numerik cepat | `pip install numpy` |
| `pandas` | Tabel data (DataFrame), baca CSV/Excel | `pip install pandas` |
| `scipy` | Hitungan ilmiah dan statistik | `pip install scipy` |
| `matplotlib` | Membuat grafik dan plot | `pip install matplotlib` |
| `seaborn` | Grafik statistik di atas matplotlib | `pip install seaborn` |

```python
import pandas as pd

data = pd.DataFrame({"nama": ["Andi", "Budi"], "nilai": [80, 95]})
print(data)
print(data["nilai"].mean())     # 87.5
```

## Machine Learning dan AI

| Package | Kegunaan | Perintah pasang |
| --- | --- | --- |
| `scikit-learn` | Algoritma ML klasik | `pip install scikit-learn` |
| `tensorflow` | Deep learning (Google) | `pip install tensorflow` |
| `torch` | Deep learning (PyTorch) | `pip install torch` |
| `transformers` | Model bahasa dan NLP siap pakai | `pip install transformers` |

## Scraping dan Otomasi

| Package | Kegunaan | Perintah pasang |
| --- | --- | --- |
| `beautifulsoup4` | Membaca dan mengambil data dari HTML | `pip install beautifulsoup4` |
| `lxml` | Parser HTML/XML cepat | `pip install lxml` |
| `selenium` | Mengendalikan browser (untuk halaman JS) | `pip install selenium` |
| `playwright` | Otomasi browser modern | `pip install playwright` |

```python
from bs4 import BeautifulSoup

html = "<p>Halo <b>dunia</b></p>"
soup = BeautifulSoup(html, "html.parser")
print(soup.get_text())          # Halo dunia
```

## Pengujian dan Kualitas Kode

| Package | Kegunaan | Perintah pasang |
| --- | --- | --- |
| `pytest` | Menjalankan test dengan mudah | `pip install pytest` |
| `ruff` | Linter dan formatter cepat | `pip install ruff` |
| `mypy` | Pemeriksa tipe (type checker) | `pip install mypy` |
| `coverage` | Mengukur bagian kode yang diuji | `pip install coverage` |

```bash
pytest -q
ruff check .
mypy .
```

## Tampilan Terminal dan Antarmuka

| Package | Kegunaan | Perintah pasang |
| --- | --- | --- |
| `rich` | Tabel, warna, progress bar di terminal | `pip install rich` |
| `tqdm` | Progress bar untuk loop | `pip install tqdm` |
| `click` | Membuat program CLI | `pip install click` |
| `typer` | CLI modern berbasis type hint | `pip install typer` |

```python
from tqdm import tqdm
import time

for i in tqdm(range(5)):
    time.sleep(0.1)
```

## Tanggal, Waktu, dan Teks

| Package | Kegunaan | Perintah pasang |
| --- | --- | --- |
| `python-dateutil` | Olah tanggal yang lebih lengkap | `pip install python-dateutil` |
| `pendulum` | Tanggal dan waktu dengan API ramah | `pip install pendulum` |
| `python-dotenv` | Membaca file `.env` | `pip install python-dotenv` |
| `pydantic` | Validasi data berbasis type hint | `pip install pydantic` |
| `Pillow` | Mengolah gambar | `pip install pillow` |

```python
from dotenv import load_dotenv
import os

load_dotenv()                  # membaca file .env
# print(os.getenv("NAMA_VARIABEL"))
```

## Database dan Serialisasi

| Package | Kegunaan | Perintah pasang |
| --- | --- | --- |
| `sqlalchemy` | ORM dan akses database SQL | `pip install sqlalchemy` |
| `psycopg` | Driver PostgreSQL | `pip install psycopg` |
| `redis` | Klien Redis | `pip install redis` |
| `pymongo` | Klien MongoDB | `pip install pymongo` |

Untuk data sederhana, `sqlite3` sudah ada di standard library dan tidak perlu dipasang.

## Cara Memilih Package

| Yang dicek | Kenapa penting |
| --- | --- |
| Jumlah unduhan dan rating | Tanda package dipakai banyak orang |
| Tanggal rilis terakhir | Package yang tidak dirawat rawan masalah |
| Tautan source code (GitHub) | Bisa dilihat isi kode dan issue-nya |
| Dependensi (`Requires`) | Package kecil bisa menarik banyak dependensi |
| Lisensi | Pastikan sesuai kebutuhan proyek |
| Dokumentasi | Dokumentasi baik menghemat waktu belajar |

Aturan praktis:

1. Cari di <https://pypi.org> atau lewat rekomendasi komunitas.
2. Cek apakah package masih dirawat.
3. Pasang di dalam **venv** proyek, bukan di Python sistem.
4. Kunci versi di `requirements.txt` atau lock file.
5. Baca dokumentasi resminya sebelum menyalin kode dari internet.

## Instalasi Sekaligus

```bash
# pakai pip
python3 -m pip install requests pandas matplotlib pytest

# atau tulis di requirements.txt lalu
python3 -m pip install -r requirements.txt
```

## Contoh Gabungan: Ringkas Data CSV

Contoh kecil memakai `pandas` untuk membaca CSV, `matplotlib` untuk grafik. Keduanya perlu dipasang dulu.

```python
# isi file nilai.csv:
# nama,nilai
# Andi,80
# Budi,95
# Citra,70

import pandas as pd

data = pd.read_csv("nilai.csv")
print(data.sort_values("nilai", ascending=False))
print("rata-rata:", data["nilai"].mean())
```

## Kesalahan yang Sering Terjadi

* **Memasang package tanpa venv** → versi bercampur dengan Python sistem. Selalu pakai venv.
* **Memakai package untuk hal yang sudah ada di standard library** → `json` sudah ada, tidak perlu package JSON lain.
* **Mengira semua package populer aman** → periksa dulu sebelum memasang, terutama package dengan nama mirip.
* **Mengimpor dengan nama package padahal modulnya beda** → nama di PyPI tidak selalu sama dengan nama import. Contoh: `pip install beautifulsoup4`, import `bs4`; `pip install pillow`, import `PIL`; `pip install scikit-learn`, import `sklearn`.
* **Lupa mengunci versi** → proyek bisa tiba-tiba error setelah dependency merilis versi terbaru.
* **Memakai package berat untuk tugas ringan** → `pandas` berlebihan untuk file CSV 10 baris; `csv` bawaan cukup.
* **Menyalin kode tanpa membaca dokumentasi** → API package bisa berubah antar versi.

Contoh kode pendamping ada di [CommonPackages.py](./CommonPackages.py).

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
