# Code Formatting

**Code formatting** adalah praktik menyeragamkan bentuk kode: spasi, indentasi, panjang baris, urutan impor, dan tanda kutip. Tujuannya membuat kode mudah dibaca dan mengurangi perbedaan gaya yang tidak penting saat *code review*.

Di Python, acuan gaya yang paling umum adalah **PEP 8** (*Style Guide for Python Code*). Alat seperti **Black**, **Ruff**, dan **YAPF** memformat kode agar sesuai aturan itu secara otomatis.

Materi ini bagian dari [Code Formatting](./00INDEX.md). Daftar materi lain ada di [README.md](../../README.md).

## Kenapa Formatting Penting?

| Tanpa formatting | Dengan formatting |
| --- | --- |
| Gaya berbeda di tiap file | Semua file seragam |
| Review sibuk membahas spasi | Review fokus ke logika |
| Diff git penuh perubahan gaya | Diff hanya perubahan kode |
| Mudah salah indentasi | Indentasi konsisten |

## Aturan PEP 8 yang Sering Dipakai

| Aturan | Contoh benar |
| --- | --- |
| Indentasi 4 spasi | 1 tingkat = 4 spasi |
| Panjang baris maksimal 79–88 | Pecah baris panjang |
| Spasi setelah koma | `f(a, b)` bukan `f(a,b)` |
| Spasi di sekitar operator | `a + b`, `x == 1` |
| Dua baris kosong antar fungsi | di level modul |
| Satu baris kosong antar method | di dalam class |
| `snake_case` untuk fungsi/variabel | `hitung_total()` |
| `PascalCase` untuk class | `DataPelanggan` |
| `KONSTANTA_HURUF_BESAR` | `BATAS_MAKS = 10` |

## Formatter vs. Linter

Keduanya sering dipakai bersama, tetapi tugasnya berbeda.

| Jenis | Tugas | Contoh alat |
| --- | --- | --- |
| **Formatter** | Merapikan bentuk kode (spasi, baris) | Black, Ruff format, YAPF |
| **Linter** | Mencari kode bermasalah (variabel tak terpakai, bug) | Ruff, Flake8, Pylint |
| **Import sorter** | Mengurutkan dan merapikan impor | isort, Ruff (`I`) |

Ruff bisa melakukan keduanya: *linter* sekaligus *formatter*.

## Alat Populer

| Alat | Jenis | Catatan |
| --- | --- | --- |
| **Black** | Formatter | Paling dikenal, hampir tanpa pilihan gaya |
| **Ruff** | Linter + formatter | Sangat cepat (Rust), pengganti banyak alat |
| **YAPF** | Formatter | Dari Google, banyak opsi konfigurasi |
| `isort` | Import sorter | Urutkan impor |

Contoh pemakaian:

```bash
# Black
pip install black
black app.py
black --check app.py          # hanya cek, tidak mengubah

# Ruff
pip install ruff
ruff format app.py
ruff check app.py
ruff check --fix app.py       # perbaiki otomatis yang bisa

# YAPF
pip install yapf
yapf -i app.py
```

## Contoh Sebelum dan Sesudah

Sebelum diformat:

```python
def hitung(a,b):
  if a>b:
        return a+b
  return a-b
print( hitung( 5,3 ) )
```

Sesudah `ruff format` (hasilnya sama dengan `black`):

```python
def hitung(a, b):
    if a > b:
        return a + b
    return a - b


print(hitung(5, 3))
```

Yang berubah:

* Spasi setelah koma dan di sekitar operator.
* Indentasi menjadi 4 spasi.
* Dua baris kosong sebelum `print` di level modul.
* Spasi di dalam tanda kurung dihapus.

Kedua versi tetap berjalan sama dan mencetak `8`:

```python
def hitung(a, b):
    if a > b:
        return a + b
    return a - b


print(hitung(5, 3))       # 8
```

## Konfigurasi di pyproject.toml

Black dan Ruff membaca konfigurasi dari `pyproject.toml`.

```toml
[tool.black]
line-length = 88
target-version = ["py312"]

[tool.ruff]
line-length = 88
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]

[tool.ruff.format]
quote-style = "double"
```

| Kunci | Arti |
| --- | --- |
| `line-length` | Panjang baris maksimal |
| `target-version` | Versi Python tujuan |
| `select` | Aturan lint yang aktif (`E` gaya, `F` pyflakes/error, `I` import, `UP` upgrade) |
| `quote-style` | Gaya tanda kutip (`double`/`single`) |

## Integrasi Editor

Sebagian besar editor bisa menjalankan formatter saat file disimpan.

* **VS Code**: pasang ekstensi Python atau Ruff, lalu set formatter default di `settings.json`:

```json
{
  "editor.formatOnSave": true,
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff"
  }
}
```

* **PyCharm**: Settings → Tools → Actions on Save → aktifkan *Reformat code*.
* **Neovim/Vim**: pakai plugin seperti `conform.nvim` atau `none-ls`.

Dengan format saat simpan, kode selalu rapi tanpa perlu mengingat perintah.

## Pre-commit Hook

**pre-commit** menjalankan formatter/linter otomatis sebelum `git commit`.

```bash
pip install pre-commit
```

Buat file `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.6.0
    hooks:
      - id: ruff
        args: [--fix]
      - id: ruff-format
```

Lalu aktifkan:

```bash
pre-commit install
pre-commit run --all-files
```

Jika ada kode yang belum rapi, commit ditahan sampai kode diperbaiki.

## Formatting di CI

```yaml
# .github/workflows/lint.yml
name: lint
on: [push, pull_request]
jobs:
  ruff:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install ruff
      - run: ruff format --check .
      - run: ruff check .
```

`--check` tidak mengubah file. CI gagal jika ada file yang belum diformat.

## Memilih Alat

| Kebutuhan | Pilihan |
| --- | --- |
| Formatter paling umum | Black |
| Satu alat untuk lint + format | Ruff |
| Ingin banyak opsi gaya | YAPF |
| Proyek baru | Ruff (cepat, lengkap) |
| Proyek lama yang sudah pakai Black | Black + Ruff lint |

Tidak perlu memakai semuanya. Pilih satu formatter dan satu linter, lalu pakai konsisten di seluruh tim.

## Kesalahan yang Sering Terjadi

* **Formatter dan linter saling bertentangan** → atur `line-length` sama di keduanya, atau pakai Ruff untuk keduanya.
* **Menjalankan `black` tanpa `--check` di CI** → CI malah mengubah file. Pakai `--check` agar hanya memeriksa.
* **Format hanya file yang baru diubah** → file lama tetap tidak rapi. Jalankan sekali untuk seluruh repo: `ruff format .`.
* **Mencampur Black dan Ruff format bersamaan** → hasilnya bisa berbeda. Pilih salah satu.
* **Konfigurasi tidak terbaca** → pastikan `pyproject.toml` ada di root proyek dan dijalankan dari root.
* **Pre-commit hook bentrok dengan editor** → samakan formatter di keduanya (misalnya Ruff di editor dan Ruff di pre-commit).
* **Formatter dianggap memperbaiki bug** → formatter hanya mengubah bentuk, bukan logika. Untuk bug, pakai linter dan test.
* **Mengubah file `.py` yang dihasilkan generator** → tambahkan folder hasil generate ke `extend-exclude` agar tidak diformat.
* **Mengira formatting menggantikan review** → kode rapi tetap perlu dibaca dan diuji.

## Materi Berikutnya

Materi di folder ini:

* `black.md` — Formatter Black.
* `ruff.md` — Linter dan formatter Ruff.
* `yapf.md` — Formatter YAPF.
* `Documentation/Sphinx.md` — Dokumentasi dengan Sphinx.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
