# Package Managers

**Package manager** adalah alat untuk memasang, membarui, dan menghapus **dependensi** (kode dari luar yang dibutuhkan proyek).

Python sendiri hanya membawa **standard library**. Untuk hal di luar itu (request web, olah data, machine learning), kita memakai package dari luar dan memasangnya dengan package manager.

## Kenapa Butuh Package Manager?

| Tanpa package manager | Dengan package manager |
| --- | --- |
| Download file zip, salin manual | Satu perintah: `pip install nama` |
| Versi tidak tercatat | Versi tercatat di file |
| Susah memperbarui | `pip install --upgrade` |
| Bentrok antar proyek | Virtual environment per proyek |

## Istilah Penting

| Istilah | Arti |
| --- | --- |
| **Package** | Kumpulan kode Python yang bisa dipasang |
| **Dependency** | Package lain yang dibutuhkan package/proyek |
| **PyPI** | Gudang paket Python di internet |
| **pip** | Alat pemasang package standar Python |
| **Virtual environment (venv)** | Lingkungan terpisah untuk satu proyek |
| **Wheel** | Format paket yang sudah siap pasang |
| **requirements.txt** | Daftar dependensi proyek |
| **Lock file** | Daftar dependensi beserta versi persis yang terkunci |

## PyPI

**PyPI** (*Python Package Index*) adalah gudang paket Python. Isinya ratusan ribu package, dari contoh `hello world` sampai library machine learning.

* Situs: <https://pypi.org>
* Mencari package: kolom *Search projects*
* Setiap package punya halaman dengan versi, dokumentasi, dan perintah pemasangan

PyPI hanya **menyimpan** package. Untuk memasang, butuh alat seperti pip, uv, atau Poetry.

## pip

**pip** adalah package manager standar Python. Hampir semua tutorial memakai pip.

```bash
# cek pip
python3 -m pip --version

# pasang package
python3 -m pip install requests

# pasang versi tertentu
python3 -m pip install requests==2.32.0

# upgrade
python3 -m pip install --upgrade requests

# lihat package terpasang
python3 -m pip list

# hapus package
python3 -m pip uninstall requests
```

Pakai `python3 -m pip` agar pip yang dipanggil pasti milik Python yang sama.

### requirements.txt

Catat dependensi proyek di satu file:

```bash
pip freeze > requirements.txt   # simpan semua versi terpasang
pip install -r requirements.txt  # pasang ulang di komputer lain
```

Contoh isi `requirements.txt`:

```text
requests==2.32.0
rich==13.9.4
```

## Virtual Environment

Tanpa virtual environment, semua package dipasang ke Python sistem. Proyek A dan proyek B jadi saling berebut versi yang sama.

**venv** membuat folder terpisah berisi Python dan package sendiri per proyek.

```bash
# buat venv di folder proyek
python3 -m venv .venv

# aktifkan (Linux/macOS)
source .venv/bin/activate

# aktifkan (Windows PowerShell)
.venv\Scripts\Activate.ps1

# setelah aktif, prompt berubah jadi (.venv)
python3 -m pip install requests

# keluar
deactivate
```

| Perintah | Fungsi |
| --- | --- |
| `python3 -m venv .venv` | Buat virtual environment |
| `source .venv/bin/activate` | Aktifkan venv (Linux/macOS) |
| `deactivate` | Keluar dari venv |
| `pip freeze` | Lihat package terpasang di venv |

Folder `.venv` jangan masuk git. Tambahkan ke `.gitignore`.

## Alat Lain

| Alat | Pengertian | Kapan dipilih |
| --- | --- | --- |
| **PyPI** | Gudang package | Tempat mencari package |
| **pip** | Pemasang package standar | Proyek kecil, tutorial, kebutuhan umum |
| **Conda** | Package + environment manager lintas bahasa | Data science, butuh versi Python berbeda |
| **uv** | Pengganti pip yang sangat cepat (Rust) | Ingin cepat, satu alat untuk venv + pip |
| **Poetry** | Manajemen dependensi + build | Proyek yang akan dibagikan/dipublikasikan |
| **PDM** | Package manager modern (PEP 582) | Ingin struktur `__pypackages__` / pendekatan modern |

Detail tiap alat ada di folder [PM](./PM/01PyPI.md): [PyPI](./PM/01PyPI.md), [pip](./PM/02Pip.md), [Conda](./PM/03Conda.md), [uv](./PM/04uv.md), [Poetry](./PM/05Poetry.md), dan [PDM](./PM/06PDM.md).

### Contoh cepat

```bash
# pip + venv
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install requests
python3 -m pip freeze > requirements.txt
```

```bash
# uv: cepat, sekaligus buat venv
uv venv
uv pip install requests
```

```bash
# Poetry: proyek dengan pyproject.toml dan lock file
poetry init
poetry add requests
poetry run python main.py
```

## File Konfigurasi Proyek

| File | Dipakai oleh | Isi |
| --- | --- | --- |
| `requirements.txt` | pip `-r`, uv | daftar `nama==versi` |
| `pyproject.toml` | uv, Poetry, PDM, tools modern | metadata proyek, dependensi |
| `uv.lock` | uv | versi persis yang terkunci |
| `poetry.lock` | Poetry | versi persis yang terkunci |
| `pdm.lock` | PDM | versi persis yang terkunci |

Dependensi tertulis di `pyproject.toml` atau `requirements.txt`. Lock file dibuat otomatis oleh alatnya dan sebaiknya ikut di-commit ke git agar semua orang memakai versi yang sama.

## Memilih Alat

| Kebutuhan | Pilihan |
| --- | --- |
| Belajar Python dan tutorial | pip + venv |
| Proyek kecil | pip + venv + `requirements.txt` |
| Butuh paling cepat | uv |
| Proyek yang dipublikasikan ke PyPI | Poetry atau uv |
| Data science dengan banyak library C/C++ | Conda |
| Ingin satu alat untuk semua | uv |

Tidak ada yang wajib. Mulai saja dengan **pip + venv**. Pindah ke alat lain saat kebutuhan bertambah.

## Alur Kerja Sehari-hari

1. Buat venv di folder proyek: `python3 -m venv .venv`.
2. Aktifkan venv.
3. Pasang package dengan `pip install`.
4. Catat dengan `pip freeze > requirements.txt`.
5. Jalankan program: `python3 main.py`.
6. Di komputer lain: buat venv, aktifkan, lalu `pip install -r requirements.txt`.

## Kesalahan yang Sering Terjadi

* **Memasang package tanpa venv** → package bercampur dengan Python sistem. Selalu pakai venv.
* **Memakai `pip install` tanpa `python3 -m`** → pip bisa milik Python lain. Pakai `python3 -m pip`.
* **Lupa `source .venv/bin/activate`** → package terpasang ke Python sistem.
* **Memasukkan `.venv/` ke git** → repo jadi besar. Masukkan ke `.gitignore`.
* **Menulis `pip freeze` sebelum venv aktif** → daftar terisi semua package sistem.
* **Lupa commit lock file / `requirements.txt`** → komputer lain memasang versi berbeda.
* **Memakai `pip` untuk upgrade Python sistem** → bisa merusak alat sistem, terutama di Linux. Upgrade di dalam venv.
* **Mengira `pip` dan `conda` sama** → conda mengelola lingkungan lintas bahasa; jangan dicampur di satu lingkungan.

Contoh proyek minimal ada di [example/PackageManager/](./example/PackageManager/).

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
