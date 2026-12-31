# pyproject.toml

**pyproject.toml** adalah file konfigurasi proyek Python. File ini menyimpan identitas proyek (nama, versi, penulis), daftar dependensi, cara build, dan pengaturan alat (linter, formatter, test).

File ini memakai format **TOML** (*Tom's Obvious Minimal Language*): `[bagian]` untuk section dan `kunci = nilai` untuk isi.

Contoh lengkap ada di [example/pyproject.toml](./example/pyproject.toml). Materi ini menjelaskan tiap bagiannya.

## Kenapa pyproject.toml?

| Tanpa pyproject.toml | Dengan pyproject.toml |
| --- | --- |
| Pengaturan tersebar di `setup.py`, `setup.cfg`, `tox.ini`, `.flake8` | Satu file untuk semua |
| Dependensi di `requirements.txt` terpisah | Dependensi tercatat di `[project]` |
| Alat berbeda baca file berbeda | Banyak alat memakai standar yang sama |

Standar yang mendasarinya:

| Standar | Isi |
| --- | --- |
| PEP 518 | `[build-system]` untuk alat build |
| PEP 621 | `[project]` untuk metadata proyek |
| PEP 735 | `[dependency-groups]` untuk grup dependensi |

## Struktur Umum

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "contoh-paket"
version = "0.1.0"
description = "Contoh paket Python"
readme = "README.md"
requires-python = ">=3.11"
dependencies = [
    "requests>=2.32.0",
]

[project.optional-dependencies]
dev = ["pytest>=8.0"]
web = ["flask>=3.0"]

[project.scripts]
contoh-cli = "contoh_paket.cli:main"

[tool.ruff]
line-length = 100
```

## [build-system]

Menentukan alat yang membangun package (membuat `.whl` dan `.tar.gz`).

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"
```

| Alat build | `requires` | `build-backend` |
| --- | --- | --- |
| setuptools | `["setuptools>=68"]` | `"setuptools.build_meta"` |
| Hatch | `["hatchling"]` | `"hatchling.build"` |
| Poetry | `["poetry-core"]` | `"poetry.core.masonry.api"` |
| PDM | `["pdm-backend"]` | `"pdm.backend"` |
| Flit | `["flit_core>=3.2"]` | `"flit_core.buildapi"` |

Pilih satu sesuai alat yang kamu pakai. Untuk proyek yang hanya dijalankan (tidak dipublikasikan), bagian ini kadang bisa diisi default setuptools.

## [project]

Metadata proyek sesuai PEP 621.

| Kunci | Wajib | Arti | Contoh |
| --- | --- | --- | --- |
| `name` | Ya | Nama paket | `"contoh-paket"` |
| `version` | Ya* | Versi SemVer | `"0.1.0"` |
| `description` | Tidak | Deskripsi singkat | `"Contoh paket"` |
| `readme` | Tidak | Path README | `"README.md"` |
| `requires-python` | Tidak | Versi Python minimal | `">=3.11"` |
| `authors` | Tidak | Daftar penulis | `[{name = "Ani"}]` |
| `license` | Tidak | Lisensi | `{text = "MIT"}` |
| `dependencies` | Tidak | Dependensi utama | `["requests>=2.32"]` |
| `keywords` | Tidak | Kata kunci pencarian | `["cli", "tool"]` |
| `classifiers` | Tidak | Kategori PyPI | `["Programming Language :: Python :: 3"]` |

\* `version` boleh diganti `dynamic = ["version"]` jika versi diambil dari tempat lain (misal dari git tag).

Contoh `[project]` lengkap:

```toml
[project]
name = "alat-nilai"
version = "1.0.0"
description = "Alat hitung nilai siswa"
readme = "README.md"
requires-python = ">=3.11"
authors = [
    {name = "Gh0sT4n"},
]
keywords = ["nilai", "sekolah", "cli"]
dependencies = [
    "rich>=13.0",
]
```

### Aturan Versi Dependensi

| Penulisan | Arti |
| --- | --- |
| `"requests>=2.32.0"` | Minimal versi ini |
| `"requests==2.32.0"` | Persis versi ini |
| `"requests>=2.30,<3"` | Rentang |
| `"requests~=2.32"` | 2.32 atau patch lebih baru |
| `"requests"` | Versi apa saja |

Untuk alat seperti Poetry, penulisan caret (`"requests = "^2.32"`) dipakai di `[tool.poetry.dependencies]`. Di `[project].dependencies` standar PEP 621, pakai operator PIP (`>=`, `<`, `==`, `~=`).

## [project.optional-dependencies]

Dependensi tambahan yang dipasang hanya saat dibutuhkan.

```toml
[project.optional-dependencies]
dev = [
    "pytest>=8.0",
    "ruff>=0.6",
]
web = [
    "flask>=3.0",
]
docs = [
    "sphinx>=7.0",
]
```

Cara memasang:

```bash
pip install -e ".[dev]"
pip install -e ".[dev,web]"
```

## [project.scripts]

Membuat perintah CLI dari fungsi Python. Setelah package dipasang, perintah `nama-perintah` bisa dijalankan di terminal.

```toml
[project.scripts]
alat-nilai = "alat_nilai.cli:main"
```

| Bagian | Arti |
| --- | --- |
| `alat-nilai` | Nama perintah di terminal |
| `alat_nilai.cli` | Modul `alat_nilai/cli.py` |
| `main` | Fungsi yang dipanggil |

```python
# alat_nilai/cli.py
def main():
    print("Halo dari CLI")
```

```bash
pip install -e .
alat-nilai        # mencetak: Halo dari CLI
```

## [dependency-groups]

PEP 735 memperkenalkan grup dependensi untuk kebutuhan pengembangan. Dipakai oleh uv, pip (versi baru), dan PDM.

```toml
[dependency-groups]
dev = [
    "pytest>=8.0",
    "ruff>=0.6",
]
test = [
    "coverage>=7.0",
]
```

Beda dengan `optional-dependencies`: grup ini tidak ikut saat package di-`pip install` oleh pengguna lain; hanya untuk pengembangan.

## [tool.*]: Pengaturan Alat

Setiap alat menaruh konfigurasinya di bawah `[tool.nama_alat]`.

### ruff (linter dan formatter)

```toml
[tool.ruff]
line-length = 100
target-version = "py311"
exclude = [".venv", "build", "dist"]

[tool.ruff.lint]
select = ["E", "F", "I", "UP"]      # style, error, import, upgrade
ignore = ["E501"]                    # abaikan panjang baris
```

### pytest

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-q"
```

### mypy (type checker)

```toml
[tool.mypy]
python_version = "3.11"
strict = true
warn_unused_ignores = true
```

### coverage

```toml
[tool.coverage.run]
source = ["src"]
branch = true

[tool.coverage.report]
show_missing = true
```

## [tool.poetry] dan [tool.uv]

Alat seperti Poetry dan uv menaruh pengaturan tambahan di bawah namanya sendiri.

```toml
[tool.poetry]
packages = [{include = "alat_nilai", from = "src"}]

[tool.uv]
default-groups = ["dev"]
```

Jika memakai Poetry lama (sebelum dukungan penuh PEP 621), metadata bisa berada di `[tool.poetry]` alih-alih `[project]`. Ikuti dokumentasi alat yang kamu pakai.

## Membaca pyproject.toml dari Kode

Python 3.11+ punya modul `tomllib` di standard library.

```python
import tomllib
from pathlib import Path

data = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))

print(data["project"]["name"])            # alat-nilai
print(data["project"]["version"])         # 1.0.0
print(data["project"]["dependencies"])     # ['rich>=13.0']
```

Dengan `tomllib`, kode tidak perlu package tambahan untuk membaca konfigurasi.

## Contoh Lengkap

Lihat [example/pyproject.toml](./example/pyproject.toml). Isinya menggabungkan:

* `[build-system]` dengan setuptools
* `[project]` dengan metadata, dependencies, optional-dependencies, scripts
* `[dependency-groups]`
* `[tool.ruff]`, `[tool.pytest.ini_options]`, `[tool.mypy]`, `[tool.coverage]`

## Kesalahan yang Sering Terjadi

* **Salah sintaks TOML** → `tomllib.TOMLDecodeError` atau pesan dari alat. Perhatikan tanda kutip dan koma di akhir list.
* **Koma setelah item terakhir di list** → di TOML, koma ganda dan koma di akhir baris akhir kadang salah. Pastikan formatnya rapi.
* **Nama `name` memakai spasi atau huruf besar** → nama package sebaiknya huruf kecil dan tanda hubung, misal `alat-nilai`. Nama modul Python di dalamnya pakai garis bawah (`alat_nilai`).
* **`readme = "README.md"` padahal file tidak ada** → build gagal. Cek path relatif terhadap root proyek.
* **Mengisi `[project]` dan `[tool.poetry]` sekaligus** → alat bisa bingung sumber metadata. Pilih satu.
* **Memakai caret `^` di `[project].dependencies`** → bukan sintaks PEP 621. Pakai `>=`/`<=`/`~=`.
* **Mencampur `optional-dependencies` dan `dependency-groups` tanpa paham bedanya** → `optional-dependencies` untuk fitur pengguna, `dependency-groups` untuk kebutuhan pengembangan.
* **Mengedit file lock manual** → `uv.lock`/`pdm.lock`/`poetry.lock` diurus alat. Ubah `pyproject.toml` lalu jalankan perintah lock.
* **Lupa `requires-python`** → paket bisa terpasang di Python yang terlalu lama dan error. Isi sesuai versi minimal yang diuji.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
