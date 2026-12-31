# tox

**tox** adalah alat untuk mengotomatiskan pengujian di banyak versi Python dan banyak konfigurasi. tox membuat lingkungan virtual terpisah untuk setiap kombinasi, memasang dependensi, lalu menjalankan perintah test. Hasilnya: satu perintah (`tox`) mengecek apakah kode bekerja di semua versi Python yang didukung.

tox juga dipakai untuk menjalankan tugas lain seperti lint, build dokumen, atau coverage, dengan satu konfigurasi.

Contoh penggunaan ada di folder [example/](./example). Daftar isi Testing ada di [00INDEX.md](../00INDEX.md).

## Kenapa tox?

| Tanpa tox | Dengan tox |
| --- | --- |
| Test hanya di satu versi Python | Test di banyak versi sekaligus |
| Setup virtualenv manual | Lingkungan dibuat otomatis |
| Perintah berbeda di tiap mesin | Satu perintah untuk semua |
| Lupa menguji versi lama | Versi lama ikut diuji |
| CI konfigurasi panjang | Konfigurasi terpusat di `tox.ini` |

tox berguna terutama untuk pustaka (library) yang harus mendukung beberapa versi Python. Untuk aplikasi dengan satu versi Python, tox bisa dipakai untuk memisahkan tugas (test, lint, docs).

## Instalasi

```bash
pip install tox

# cek versi
tox --version
```

Disarankan memasang tox sebagai paket dev atau di lingkungan global/CI, bukan di dalam virtualenv proyek.

## Konsep Dasar

| Istilah | Arti |
| --- | --- |
| **env** / **environment** | Satu lingkungan virtual dengan satu versi Python |
| **envlist** | Daftar env yang akan dibuat dan dijalankan |
| **testenv** | Bagian konfigurasi untuk menjalankan test |
| **deps** | Dependensi yang dipasang di env |
| **commands** | Perintah yang dijalankan di env |
| **factor** | Bagian nama env, misalnya `py310` atau `lint` |

Nama env seperti `py310` berarti "Python 3.10". tox akan mencari interpreter Python 3.10 di sistem.

## Konfigurasi Minimal (tox.ini)

```ini
[tox]
envlist = py310, py311, py312

[testenv]
deps = pytest
commands = pytest
```

Arti:
- `envlist`: jalankan di Python 3.10, 3.11, dan 3.12.
- `deps`: pasang `pytest` di setiap env.
- `commands`: jalankan `pytest` di setiap env.

Menjalankan:

```bash
tox
```

tox akan membuat `.tox/py310`, `.tox/py311`, `.tox/py312`, lalu menjalankan pytest di masing-masing.

## Menjalankan tox

```bash
# jalankan semua env di envlist
tox

# jalankan satu env
tox -e py311

# jalankan beberapa env
tox -e py310,py312

# jalankan env dengan nama factor (misalnya lint)
tox -e lint

# paksa buat ulang env (hapus dan buat baru)
tox -r

# jalankan paralel (butuh tox 4+)
tox -p auto

# tampilkan perintah tanpa menjalankan
tox --showconfig
```

## Konfigurasi di pyproject.toml

tox juga bisa dikonfigurasi di `pyproject.toml` (tox 4+):

```toml
[tool.tox]
envlist = ["py310", "py311", "py312"]

[tool.tox.env_run_base]
deps = ["pytest"]
commands = [["pytest"]]
```

Blok TOML di atas valid dan bisa dibaca oleh `tomllib`.

## Contoh Lengkap tox.ini

```ini
[tox]
envlist = py310, py311, py312, lint, docs
isolated_build = true

[testenv]
deps =
    pytest
    pytest-cov
commands =
    pytest --cov=app

[testenv:lint]
deps = ruff
commands =
    ruff check .
    ruff format --check .

[testenv:docs]
deps = sphinx
commands =
    sphinx-build -b html docs docs/_build
```

Di sini ada env khusus `lint` dan `docs` yang tidak menjalankan test, melainkan tugas lain.

## Matrix dan Factor

tox mendukung **matrix** (kombinasi) dengan tanda koma atau tanda hubung:

```ini
[tox]
envlist = py310, py311, py312-django42, py312-django50

[testenv]
deps =
    pytest
    django42: Django>=4.2,<5.0
    django50: Django>=5.0,<5.1
commands = pytest
```

Env `py312-django42` berarti Python 3.12 dengan Django 4.2. Factor `django42`/`django50` menambah dependensi sesuai versi.

## Variabel Lingkungan

tox bisa meneruskan atau mengatur variabel lingkungan:

```ini
[testenv]
setenv =
    APP_ENV = test
    PYTHONPATH = {toxinidir}/src
passenv =
    CI
    GITHUB_*
commands = pytest
```

- `setenv`: atur variabel baru.
- `passenv`: teruskan variabel dari shell (berguna untuk token/CI).
- `{toxinidir}`: folder root proyek.

## Skip dan Kondisi

```ini
[testenv:py310]
# Lewati env ini jika interpreter tidak ada
skip_missing_interpreters = true
```

Atau di `tox.ini` global:

```ini
[tox]
skip_missing_interpreters = true
```

Dengan ini, tox tidak gagal jika Python 3.10 tidak terpasang; env itu dilewati.

## Integrasi dengan pytest dan Coverage

```ini
[testenv]
deps =
    pytest
    pytest-cov
commands =
    pytest --cov=app --cov-report=term-missing
```

Coverage dijalankan di setiap env. Untuk menghindari duplikasi laporan, bisa memakai `coverage` terpisah atau `tox` dengan env `coverage`.

## tox vs. nox

| Aspek | tox | nox |
| --- | --- | --- |
| Konfigurasi | INI / TOML | Python (`noxfile.py`) |
| Fleksibilitas | Deklaratif | Logika Python penuh |
| Ekosistem | Sangat luas | Berkembang |
| Cocok untuk | Proyek standar | Alur kompleks |

Keduanya membuat virtualenv dan menjalankan perintah. Pilih sesuai selera: tox untuk konfigurasi sederhana, nox untuk logika kompleks.

## Menjalankan tox di CI

Contoh GitHub Actions:

```yaml
name: tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.10", "3.11", "3.12"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - run: pip install tox
      - run: tox -e py${{ matrix.python-version }}
```

Atau cukup `tox` jika semua interpreter tersedia di runner.

## Memeriksa Konfigurasi

tox tidak terpasang di lingkungan ini? Cek dengan Python:

```python
try:
    import tox
    print("tox terpasang:", tox.__version__)
except ImportError:
    print("tox belum terpasang. Jalankan: pip install tox")
```

Memeriksa sintaks `tox.ini` dengan `configparser`:

```python
import configparser

teks = """[tox]
envlist = py310, py311, py312

[testenv]
deps = pytest
commands = pytest
"""

parser = configparser.ConfigParser()
parser.read_string(teks)
print("envlist:", parser["tox"]["envlist"])
print("deps   :", parser["testenv"]["deps"])
```

Memeriksa konfigurasi `pyproject.toml` dengan `tomllib`:

```python
import tomllib

teks = """
[tool.tox]
envlist = ["py310", "py311", "py312"]

[tool.tox.env_run_base]
deps = ["pytest"]
commands = [["pytest"]]
"""

konfig = tomllib.loads(teks)
print(konfig["tool"]["tox"]["envlist"])
```

## Kesalahan yang Sering Terjadi

* **Interpreter tidak ditemukan** → tox gagal membuat env. Pasang Python yang dibutuhkan atau aktifkan `skip_missing_interpreters = true`.
* **Lupa `deps`** → perintah `pytest` tidak ada di env. Tambahkan `deps = pytest`.
* **Perintah salah path** → jalankan dari root proyek. Gunakan `{toxinidir}` untuk path absolut.
* **Env lama tidak diperbarui** → dependensi berubah tapi env lama dipakai. Jalankan `tox -r` untuk buat ulang.
* **Konfigurasi di file yang salah** → tox mencari `tox.ini`, `pyproject.toml`, atau `setup.cfg`. Pastikan file ada di root.
* **Lupa `isolated_build = true`** → build paket gagal di tox 4. Tambahkan jika memakai `pyproject.toml` untuk build.
* **Menjalankan tox di dalam virtualenv proyek** → bisa membingungkan interpreter. Jalankan tox dari lingkungan global/CI.
* **Envlist terlalu banyak** → waktu lama. Batasi versi yang benar-benar didukung.
* **Tidak membersihkan `.tox`** → folder besar. Tambahkan `.tox/` ke `.gitignore`.
* **Mencampur tugas berat di satu env** → satu kegagalan menghentikan semua. Pisahkan env (lint, docs, test).
* **Tidak menjalankan tox di CI** → konfigurasi tox tidak pernah diuji. Otomatiskan di setiap push.

## Ringkasan

| Konsep | Contoh |
| --- | --- |
| envlist | `envlist = py310, py311, py312` |
| testenv | `[testenv]` dengan `deps` dan `commands` |
| env khusus | `[testenv:lint]` |
| dependensi bersyarat | `django42: Django>=4.2` |
| variabel env | `setenv`, `passenv` |
| jalankan semua | `tox` |
| satu env | `tox -e py311` |
| buat ulang | `tox -r` |
| paralel | `tox -p auto` |

tox membuat pengujian di banyak versi Python menjadi satu perintah. Konfigurasi terpusat di `tox.ini` atau `pyproject.toml`, sehingga tim dan CI memakai aturan yang sama.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
