# Ruff

**Ruff** adalah **linter** dan **code formatter** Python yang ditulis dalam bahasa **Rust**. Ruff sangat cepat dan bisa menggantikan banyak alat sekaligus: Flake8, isort, pyupgrade, dan sebagian aturan Pylint, ditambah formatter yang kompatibel dengan Black.

Materi ini bagian dari [Code Formatting](./00INDEX.md). Daftar materi lain ada di [README.md](../../README.md).

## Kenapa Ruff?

| Aspek | Ruff |
| --- | --- |
| Kecepatan | Sangat cepat (Rust) |
| Fungsi | Linter + formatter + import sorter |
| Konfigurasi | Satu bagian `[tool.ruff]` di `pyproject.toml` |
| Pengganti | Flake8, isort, pyupgrade, Black (format) |
| Aturan | Ratusan aturan dengan kode (mis. `F401`, `E711`) |

## Instalasi

```bash
# disarankan lewat pipx agar tidak mengotori Python global
pipx install ruff

# atau lewat pip di virtualenv proyek
pip install ruff

# atau lewat paket lain
brew install ruff
```

Cek versi:

```bash
ruff --version
```

## Perintah Dasar

| Perintah | Fungsi |
| --- | --- |
| `ruff check .` | Jalankan linter |
| `ruff check --fix .` | Perbaiki error yang bisa diperbaiki otomatis |
| `ruff check --unsafe-fixes .` | Termasuk perbaikan yang bisa mengubah perilaku |
| `ruff check --watch .` | Jalankan ulang saat file berubah |
| `ruff format .` | Format kode (gaya mirip Black) |
| `ruff format --check .` | Cek format tanpa mengubah file |
| `ruff format --diff .` | Tampilkan perubahan format |
| `ruff rule F401` | Lihat penjelasan satu aturan |
| `ruff rule --all` | Daftar semua aturan |
| `ruff check --select F401 .` | Jalankan aturan tertentu saja |
| `ruff clean` | Hapus cache Ruff |

## Contoh Lint

File `contoh.py`:

```python
import os


def hitung(a, b):
    x = 10
    if a == b:
        return a + b
    return a - b


print(hitung(5, 5))
```

Jalankan `ruff check contoh.py`. Keluaran kira-kira:

```text
F401 [*] `os` imported but unused
 --> contoh.py:1:8
  |
1 | import os
  |        ^^
  |
help: Remove unused import: `os`

F841 Local variable `x` is assigned to but never used
 --> contoh.py:5:5
  |
5 |     x = 10
  |     ^
  |
help: Remove assignment to unused variable `x`

Found 2 errors.
[*] 2 fixable with `--fix` (1 hidden fix can be enabled with the `--unsafe-fixes` option).
```

Kode `[*]` berarti error bisa diperbaiki dengan `ruff check --fix .`. Kode `F841` ditandai sebagai *unsafe fix* karena menghapus variabel bisa mengubah perilaku.

## Format Kode

`ruff format` memformat kode dengan gaya yang kompatibel dengan Black.

```python
def hitung(a,b):
  if a>b:
        return a+b
  return a-b
print( hitung( 5,3 ) )
```

Sesudah `ruff format`:

```python
def hitung(a, b):
    if a > b:
        return a + b
    return a - b


print(hitung(5, 3))
```

Kedua versi tetap berjalan sama:

```python
def hitung(a, b):
    if a > b:
        return a + b
    return a - b


print(hitung(5, 3))       # 8
```

## Kode Aturan

Ruff memakai kode aturan seperti Flake8. Awalan menunjukkan sumber aturan.

| Awalan | Arti | Contoh |
| --- | --- | --- |
| `E`, `W` | pycodestyle (error/gaya) | `E711` (`== None`) |
| `F` | Pyflakes (error logika) | `F401` (impor tak terpakai) |
| `I` | isort (urutan impor) | `I001` |
| `UP` | pyupgrade (sintaks modern) | `UP035` |
| `B` | flake8-bugbear (bug umum) | `B006` |
| `SIM` | flake8-simplify | `SIM108` |
| `C4` | flake8-comprehensions | `C401` |
| `N` | pep8-naming | `N802` |
| `ANN` | anotasi tipe | `ANN201` |
| `S` | bandit (keamanan) | `S105` |
| `PL` | Pylint | `PLR0913` |
| `RUF` | aturan spesifik Ruff | `RUF001` |

Bawaan Ruff hanya mengaktifkan `E4`, `E7`, `E9`, dan `F`.

```bash
ruff rule E711          # lihat penjelasan aturan
ruff check --select E,F,B,UP .
```

## Konfigurasi di pyproject.toml

```toml
[tool.ruff]
line-length = 88
target-version = "py312"
extend-exclude = ["build", "dist", "migrations"]

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B", "SIM"]
ignore = ["E501"]

[tool.ruff.lint.per-file-ignores]
"tests/*" = ["S101"]

[tool.ruff.lint.isort]
known-first-party = ["app"]

[tool.ruff.format]
quote-style = "double"
indent-style = "space"
```

| Kunci | Fungsi |
| --- | --- |
| `line-length` | Panjang baris maksimal |
| `target-version` | Versi Python tujuan (`py312`) |
| `extend-exclude` | Folder yang dilewati |
| `select` | Aturan yang diaktifkan |
| `ignore` | Aturan yang dimatikan |
| `per-file-ignores` | Aturan yang diabaikan untuk file tertentu |
| `known-first-party` | Nama package milik proyek untuk isort |
| `quote-style` | Gaya tanda kutip formatter |

Aturan bisa juga diatur lewat komentar di kode:

```python
import os            # noqa: F401
x = 1                # noqa: F841


def fungsi():        # noqa: ANN201
    return 1
```

| Komentar | Fungsi |
| --- | --- |
| `# noqa` | Abaikan semua error di baris itu |
| `# noqa: F401` | Abaikan aturan tertentu |
| `# ruff: noqa` | Abaikan semua error di file |
| `# ruff: disable[E501]` / `# ruff: enable[E501]` | Matikan/aktifkan aturan di bagian file |
| `# fmt: off` / `# fmt: on` | Matikan formatter untuk blok |

Gunakan `# noqa` seperlunya. Lebih baik perbaiki kodenya daripada menutupi error.

## Integrasi Editor

**VS Code**: pasang ekstensi **Ruff** (`charliermarsh.ruff`), lalu set sebagai formatter:

```json
{
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.fixAll.ruff": "explicit",
    "source.organizeImports.ruff": "explicit"
  },
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff"
  }
}
```

**PyCharm**: pasang plugin Ruff dari marketplace.

## Pre-commit Hook

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.6.0
    hooks:
      - id: ruff
        args: [--fix]
      - id: ruff-format
```

```bash
pip install pre-commit
pre-commit install
```

## Ruff di CI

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
      - run: ruff check .
      - run: ruff format --check .
```

`ruff check` gagal jika ada error lint, `ruff format --check` gagal jika ada file yang belum diformat.

## Ruff vs. Alat Lain

| Alat | Jenis | Bahasa | Catatan |
| --- | --- | --- | --- |
| Flake8 | Linter | Python | Lambat untuk repo besar |
| Black | Formatter | Python | Tidak lint |
| isort | Import sorter | Python | Ruff sudah mencakup `I` |
| YAPF | Formatter | Python | Gaya bisa diatur banyak |
| **Ruff** | Linter + formatter | Rust | Cepat, satu alat |

## Kesalahan yang Sering Terjadi

* **Mengira `ruff check` otomatis memformat kode** → `ruff check` hanya lint. Untuk format, pakai `ruff format`.
* **Menjalankan `ruff check --fix` tanpa membaca diff** → perbaikan otomatis bisa mengubah kode. Cek `git diff` setelahnya.
* **Perbaikan `--unsafe-fixes` tidak aktif** → beberapa error (mis. `F841`) perlu `--unsafe-fixes` dan mungkin mengubah perilaku. Baca sarannya dulu.
* **Mengira Ruff memeriksa tipe** → Ruff adalah linter, bukan type checker. Untuk tipe, pakai `mypy`/`pyright`.
* **Konfigurasi ditaruh di `.flake8` atau `setup.cfg`** → Ruff membaca `ruff.toml` atau `[tool.ruff]` di `pyproject.toml`. Pindahkan konfigurasi.
* **Terlalu banyak aturan langsung diaktifkan** → ratusan error di repo lama. Mulai dari `E,F` lalu tambah bertahap.
* **Lupa `per-file-ignores` untuk test** → aturan keamanan (`S101` untuk `assert`) muncul di folder test.
* **Menggabungkan Black dan `ruff format`** → hasil format bisa berbeda tipis. Pilih salah satu.
* **`# noqa` tanpa kode aturan** → error lain di baris yang sama ikut tersembunyi.
* **`ruff` tidak ditemukan** → `pipx install ruff` atau `pip install ruff` belum dijalankan, atau `~/.local/bin` belum ada di `PATH`.
* **Versi Ruff tim berbeda** → kunci versi di `requirements-dev.txt`/pre-commit agar hasil sama.
* **Mengira formatter memperbaiki bug logika** → formatter hanya bentuk. Bug perlu review dan test.

## Ringkasan

| Perintah | Fungsi |
| --- | --- |
| `ruff check .` | Lint semua file |
| `ruff check --fix .` | Lint + perbaiki otomatis |
| `ruff format .` | Format kode |
| `ruff format --check .` | Cek format di CI |
| `ruff rule F401` | Lihat detail aturan |
| `[tool.ruff]` | Konfigurasi di `pyproject.toml` |
| `# noqa: KODE` | Abaikan aturan tertentu |

Contoh konfigurasi ada di [example/ruff/](./example/ruff/).

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
