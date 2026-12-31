# PDM

**PDM** (*Python Development Master*) adalah package manager Python modern. PDM mengikuti standar **PEP 582**, yaitu gagasan menyimpan package proyek di folder `__pypackages__` di dalam proyek, bukan di `site-packages` global.

Selain itu, PDM mendukung `pyproject.toml`, lock file (`pdm.lock`), manajemen virtual environment, dan build package.

## Kenapa PDM?

| Hal | pip + venv | PDM |
| --- | --- | --- |
| Catat dependensi | `requirements.txt` | `pyproject.toml` |
| Kunci versi | Manual | `pdm.lock` (otomatis) |
| Virtual environment | Manual | Otomatis, bisa juga `__pypackages__` |
| Standar proyek | Bebas | PEP 517, PEP 518, PEP 621, PEP 582 |
| Build dan publish | Manual | `pdm build`, `pdm publish` |

PDM mirip Poetry, tetapi lebih dekat ke standar PEP dan mendukung PEP 582.

## Memasang PDM

```bash
# cara yang disarankan: pipx
pipx install pdm

# atau lewat pip di venv terpisah
pip install --user pdm

# cek
pdm --version
```

Jika `pdm` tidak ditemukan, pastikan folder bin pengguna masuk ke `PATH`.

## Membuat Proyek Baru

```bash
# buat folder proyek
mkdir proyek-saya
cd proyek-saya

# inisialisasi PDM
pdm init
```

`pdm init` bertanya nama proyek, versi Python minimal, dan lainnya. Hasilnya:

```text
proyek-saya/
├── pyproject.toml
├── pdm.lock
├── README.md
└── src/
    └── proyek_saya/
        └── __init__.py
```

Jika ingin struktur flat (tanpa `src/`), jawab pilihan struktur saat `pdm init`.

## Perintah Dasar PDM

| Perintah | Fungsi |
| --- | --- |
| `pdm init` | Mulai proyek |
| `pdm add paket` | Tambah dependensi |
| `pdm add -d paket` | Tambah dependensi pengembangan |
| `pdm remove paket` | Hapus dependensi |
| `pdm install` | Pasang semua dependensi |
| `pdm run perintah` | Jalankan perintah di lingkungan proyek |
| `pdm lock` | Buat/perbarui `pdm.lock` |
| `pdm update paket` | Perbarui dependensi |
| `pdm list` | Lihat package terpasang |
| `pdm show paket` | Detail satu package |
| `pdm venv list` | Lihat virtual environment |
| `pdm venv create` | Buat virtual environment manual |
| `pdm build` | Buat file distribusi |
| `pdm publish` | Unggah ke PyPI |
| `pdm export` | Ekspor ke `requirements.txt` |
| `pdm config` | Lihat/ubah konfigurasi |

### add dan remove

```bash
# tambah dependensi
pdm add requests

# versi tertentu
pdm add "requests==2.32.0"

# dependensi pengembangan
pdm add -d pytest

# hapus
pdm remove requests
```

### install dan run

```bash
pdm install
pdm run python main.py
pdm run pytest
```

`pdm run` menjalankan perintah dengan lingkungan proyek, sama seperti `poetry run` atau `uv run`.

## Virtual Environment dan `__pypackages__`

PDM punya dua cara menyimpan package proyek:

| Mode | Lokasi package | Cara mengaktifkan |
| --- | --- | --- |
| Virtual environment | `.venv` di proyek atau folder cache | Otomatis saat `pdm run` |
| PEP 582 | `__pypackages__/` di proyek | Pakai `pdm run` atau set `PYTHONPATH` |

Default PDM modern memakai **virtual environment**. Gagasan PEP 582 masih berupa proposal, jadi banyak alat masih mengandalkan venv.

Membuat venv di dalam proyek:

```bash
pdm venv create --with-pip
pdm config venv.in_project true
```

Melihat lokasi venv:

```bash
pdm venv list
pdm info
```

## pyproject.toml

Dependensi PDM dicatat di `pyproject.toml` sesuai PEP 621:

```toml
[project]
name = "proyek-saya"
version = "0.1.0"
description = "Contoh proyek"
requires-python = ">=3.11"
dependencies = [
    "requests>=2.32.0",
]

[dependency-groups]
dev = [
    "pytest>=8.0",
]
```

Bagian khusus PDM ditulis di `[tool.pdm]`, misalnya pengaturan build atau skrip:

```toml
[tool.pdm.scripts]
start = "python -m proyek_saya"
test = "pytest -q"
```

Skrip dijalankan dengan:

```bash
pdm run start
pdm run test
```

## pdm.lock

Seperti Poetry dan uv, PDM mencatat versi persis di `pdm.lock`.

| Aturan | Alasan |
| --- | --- |
| Commit `pdm.lock` ke git | Versi dependensi sama di semua komputer |
| Jangan edit manual | Diurus PDM |
| Jalankan `pdm lock` setelah mengubah `pyproject.toml` | Supaya sinkron |

## Ekspor ke requirements.txt

Jika ada alat lain yang butuh `requirements.txt`:

```bash
pdm export -o requirements.txt
pdm export --without-hashes -o requirements.txt
```

## Build dan Publikasi

```bash
pdm build
pdm publish
```

Alurnya sama dengan alat lain: perbarui versi di `pyproject.toml`, build, lalu publish ke [PyPI](./01PyPI.md).

## PDM vs. Poetry vs. uv

| Aspek | PDM | Poetry | uv |
| --- | --- | --- | --- |
| Sumber konfigurasi | `pyproject.toml` (PEP 621) | `pyproject.toml` | `pyproject.toml` |
| Lock file | `pdm.lock` | `poetry.lock` | `uv.lock` |
| Mendukung PEP 582 | Ya | Tidak | Tidak |
| Kecepatan | Cepat | Sedang | Sangat cepat |
| Mode pengganti pip | Tidak | Tidak | Ya (`uv pip`) |
| Cocok untuk | Proyek yang ikut standar PEP | Proyek publikasi | Proyek baru, ingin cepat |

Keduanya sama-sama memakai `pyproject.toml`, tetapi pilih satu alat per proyek agar file lock tidak bertabrakan.

## Alur Kerja Sehari-hari

1. `pdm init`
2. `pdm add requests`
3. `pdm add -d pytest`
4. Tulis program di `src/proyek_saya/main.py`.
5. `pdm run python src/proyek_saya/main.py`
6. Commit `pyproject.toml` dan `pdm.lock`.

Di komputer lain:

```bash
git clone ...
cd proyek-saya
pdm install
pdm run python src/proyek_saya/main.py
```

## Kesalahan yang Sering Terjadi

* **Tidak meng-commit `pdm.lock`** → versi dependensi berbeda di tiap komputer. Commit file itu.
* **Mengedit `pdm.lock` manual** → lock rusak. Jalankan `pdm lock`.
* **Mencampur `pip install` dan `pdm add`** → package dari pip tidak tercatat dan bisa hilang saat `pdm install`.
* **Lupa `pdm run`** → program memakai Python sistem, package proyek tidak ditemukan.
* **Mengira PEP 582 sudah didukung semua alat** → venv tetap lebih umum untuk kompatibilitas. Pakai venv bila ragu.
* **Mengira `pdm export` wajib** → tidak; itu hanya untuk alat lain yang belum mengenal `pyproject.toml`.
* **Memakai PDM dan Poetry di proyek yang sama** → dua lock file saling bertentangan.
* **Lupa `pdm lock` setelah mengubah `pyproject.toml`** → `pdm install` memberi peringatan lock tidak sinkron.

Contoh proyek PDM ada di [example/06PDM/](./example/06PDM/).

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
