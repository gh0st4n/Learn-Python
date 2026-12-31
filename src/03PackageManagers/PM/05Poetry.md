# Poetry

**Poetry** adalah alat manajemen dependensi dan packaging untuk Python. Poetry menyatukan pengaturan dependensi, virtual environment, dan build package dalam satu file konfigurasi: `pyproject.toml`.

Dengan Poetry, semua orang di proyek memakai versi dependensi yang sama, tercatat di `poetry.lock`.

## Kenapa Poetry?

| Hal | pip + venv | Poetry |
| --- | --- | --- |
| Catat dependensi | `requirements.txt` (manual) | `pyproject.toml` |
| Kunci versi persis | `pip freeze` | `poetry.lock` (otomatis) |
| Virtual environment | Buat dan aktifkan manual | Diurus otomatis |
| Jalankan program di venv | Aktivasi dulu | `poetry run` |
| Build package | Manual | `poetry build` |
| Publikasi ke PyPI | `twine` | `poetry publish` |

## Memasang Poetry

```bash
# cara resmi (Linux/macOS)
curl -sSL https://install.python-poetry.org | python3 -

# alternatif dengan pipx
pipx install poetry

# cek
poetry --version
```

Jika `poetry` tidak langsung ditemukan setelah memasang, pastikan folder bin Poetry masuk ke `PATH` (biasanya `~/.local/bin`).

## Membuat Proyek Baru

```bash
# proyek baru lengkap dengan struktur folder
poetry new proyek-saya
cd proyek-saya

# atau tambahkan Poetry ke folder yang sudah ada
poetry init
```

`poetry new` membuat struktur:

```text
proyek-saya/
├── pyproject.toml
├── poetry.lock
├── README.md
└── proyek_saya/
    └── __init__.py
```

## pyproject.toml

Isi utama file konfigurasi:

```toml
[project]
name = "proyek-saya"
version = "0.1.0"
description = "Contoh proyek"
authors = ["Gh0sT4n"]
readme = "README.md"
requires-python = ">=3.11"
dependencies = [
    "requests (>=2.32.0,<3.0.0)",
]

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
```

Dependensi khusus pengembangan (testing, linter) ditulis di grup terpisah:

```toml
[tool.poetry.group.dev.dependencies]
pytest = "^8.0"
ruff = "^0.6"
```

## Perintah Dasar Poetry

| Perintah | Fungsi |
| --- | --- |
| `poetry new nama` | Buat proyek baru |
| `poetry init` | Tambahkan Poetry ke proyek yang ada |
| `poetry add paket` | Tambah dependensi dan pasang |
| `poetry add --group dev paket` | Tambah dependensi khusus pengembangan |
| `poetry remove paket` | Hapus dependensi |
| `poetry install` | Pasang semua dependensi dari lock file |
| `poetry run perintah` | Jalankan perintah di venv proyek |
| `poetry shell` | Buka shell dengan venv aktif |
| `poetry lock` | Kunci versi dependensi |
| `poetry update paket` | Perbarui dependensi |
| `poetry show` | Lihat dependensi terpasang |
| `poetry env info` | Info virtual environment proyek |
| `poetry build` | Buat file distribusi |
| `poetry publish` | Unggah ke PyPI |

### add dan remove

```bash
# tambah dependensi
poetry add requests

# versi tertentu
poetry add requests@2.32.0

# dependensi pengembangan
poetry add --group dev pytest

# hapus
poetry remove requests
```

Saat `poetry add` dijalankan, Poetry memperbarui `pyproject.toml`, mengunci versi, dan memasang package ke venv proyek.

### install

```bash
# pasang semua dependensi sesuai poetry.lock
poetry install

# hanya dependensi utama (tanpa grup dev)
poetry install --only main
```

### run

```bash
poetry run python main.py
poetry run pytest
```

`poetry run` menjalankan perintah memakai venv proyek, tanpa perlu aktivasi manual.

### Menjalankan di Shell

```bash
poetry shell
python main.py
exit
```

Atau aktifkan venv secara manual dengan `source .venv/bin/activate` jika venv dibuat di dalam proyek.

## Virtual Environment

Secara default Poetry menyimpan venv di folder cache khusus (bukan di folder proyek). Agar venv ada di `.venv` dalam proyek:

```bash
poetry config virtualenvs.in-project true
```

Setelah itu, buat ulang atau pasang dependensi:

```bash
poetry install
```

Periksa lokasi venv dengan:

```bash
poetry env info
poetry env list
```

Folder `.venv` jangan masuk git; tambahkan ke `.gitignore`.

## poetry.lock

File `poetry.lock` mencatat semua package dan versi persis yang terpasang, beserta hash-nya.

| Aturan | Alasan |
| --- | --- |
| Commit `poetry.lock` ke git | Semua orang memakai versi sama |
| Jangan edit manual | Dibuat dan diurus Poetry |
| Jalankan `poetry lock` setelah mengubah `pyproject.toml` | Supaya lock sinkron |

## Versi Dependensi

| Penulisan | Arti |
| --- | --- |
| `^2.32` | `>=2.32,<3.0` — boleh naik minor/patch |
| `~2.32` | `>=2.32,<2.33` — hanya patch |
| `2.32.0` | Harus persis |
| `>=2.32,<3` | Rentang bebas |
| `*` | Versi apa saja |

Caret `^` adalah penulisan default Poetry. Ia menjaga keamanan dari perubahan besar (`MAJOR`).

## Build dan Publikasi

```bash
# buat file wheel dan source distribution di folder dist/
poetry build

# unggah ke PyPI (butuh token PyPI)
poetry publish --username __token__
```

Alur publikasi:

1. Perbarui versi di `pyproject.toml`.
2. `poetry build`.
3. `poetry publish`.

Pilih nama versi mengikuti Semantic Versioning ([PyPI](./01PyPI.md)).

## Menggunakan Poetry atau uv?

| Kebutuhan | Pilihan |
| --- | --- |
| Proyek yang dipublikasikan ke PyPI | Poetry atau uv |
| Butuh perintah `poetry build` dan `poetry publish` | Poetry |
| Ingin paling cepat dan satu alat | uv |
| Proyek lama dengan `requirements.txt` | pip atau uv (`uv pip`) |
| Data science dengan library C/C++ | Conda |

Keduanya sama-sama memakai `pyproject.toml`, tetapi file lock dan perintahnya berbeda. Pilih satu per proyek; jangan mencampur keduanya.

## Alur Kerja Sehari-hari

1. `poetry new proyek-saya` (atau `poetry init`).
2. `cd proyek-saya`.
3. `poetry add requests`.
4. Tulis program di `proyek_saya/main.py`.
5. `poetry run python proyek_saya/main.py`.
6. Commit `pyproject.toml` dan `poetry.lock`.

Di komputer lain:

```bash
git clone ...
cd proyek-saya
poetry install
poetry run python proyek_saya/main.py
```

## Kesalahan yang Sering Terjadi

* **Tidak meng-commit `poetry.lock`** → versi dependensi berbeda di tiap komputer. Commit file itu.
* **Mengedit `poetry.lock` manual** → lock rusak dan tidak cocok dengan `pyproject.toml`. Jalankan `poetry lock`.
* **Mencampur `pip install` dan `poetry add`** → package dari pip tidak tercatat di `pyproject.toml` dan bisa hilang saat `poetry install`.
* **Lupa `poetry run`** → program dijalankan dengan Python sistem dan gagal import package proyek.
* **Mencari folder venv di folder proyek** → default Poetry menyimpan venv di folder cache. Set `virtualenvs.in-project true` jika ingin di `.venv`.
* **Menjalankan `poetry update` tanpa sengaja** → semua versi bisa naik. Pakai `poetry update nama-paket` untuk yang tertentu saja.
* **Mengubah dependensi di `pyproject.toml` tanpa `poetry lock`** → lock tidak sinkron, `poetry install` memberi peringatan.
* **Memakai Poetry dan uv sekaligus di satu proyek** → dua file lock (`.lock` dan `uv.lock`) saling bertentangan. Pilih satu.

Contoh proyek Poetry ada di [example/05Poetry/](./example/05Poetry/).

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
