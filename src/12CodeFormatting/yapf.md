# YAPF

**YAPF** (*Yet Another Python Formatter*) adalah code formatter Python buatan **Google**. YAPF memformat ulang kode mengikuti gaya pilihan Anda: **PEP 8**, **Google**, **YAPF**, atau **Facebook**.

Berbeda dengan Black yang hampir tidak bisa diatur, YAPF punya **banyak opsi konfigurasi**. Cocok untuk proyek yang sudah punya panduan gaya sendiri.

Materi ini bagian dari [Code Formatting](./00INDEX.md). Daftar materi lain ada di [README.md](../../README.md).

## Kenapa YAPF?

| Aspek | YAPF |
| --- | --- |
| Gaya bawaan | Bisa memilih `pep8`, `google`, `yapf`, `facebook` |
| Konfigurasi | Banyak opsi (`column_limit`, `indent_width`, dll.) |
| Asal | Google, terinspirasi `clang-format` |
| Cara kerja | Mencari bentuk terbaik dengan biaya perubahan paling kecil |
| Kekurangan | Hasil bisa berbeda antar versi, lebih lambat dari Ruff |

## Instalasi

```bash
# di virtualenv proyek (disarankan)
pip install yapf

# cek versi
yapf --version
```

## Perintah Dasar

| Perintah | Fungsi |
| --- | --- |
| `yapf app.py` | Tampilkan hasil format ke terminal |
| `yapf -i app.py` | Format file langsung di tempat (*in-place*) |
| `yapf -d app.py` | Tampilkan diff tanpa mengubah file |
| `yapf -i -r .` | Format semua file Python secara rekursif |
| `yapf --style google app.py` | Pakai gaya Google |
| `yapf --style pep8 app.py` | Pakai gaya PEP 8 |
| `yapf --diff -r .` | Lihat semua perubahan |

Contoh:

```bash
# lihat dulu tanpa mengubah
yapf -d app.py

# format satu file
yapf -i app.py

# format semua file di folder
yapf -i -r .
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

Dengan gaya PEP 8 (`--style pep8`), hasilnya kira-kira:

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

> Hasil persis bisa berbeda tergantung versi YAPF dan gaya yang dipilih. Selalu cek dengan `yapf -d` sebelum memformat.

## Gaya Bawaan

| Gaya | Ciri |
| --- | --- |
| `pep8` | Mengikuti PEP 8 |
| `google` | Panduan gaya Google (indentasi 2 spasi untuk lanjutan) |
| `yapf` | Gaya khusus YAPF, indentasi 2 spasi untuk lanjutan |
| `facebook` | Gaya internal Facebook |

```bash
yapf --style google app.py
yapf --style pep8 app.py
```

## Konfigurasi di pyproject.toml

YAPF membaca konfigurasi dari `pyproject.toml` (sejak versi tertentu), `.style.yapf`, `setup.cfg`, atau `tox.ini`.

```toml
[tool.yapf]
based_on_style = "pep8"
column_limit = 88
indent_width = 4
spaces_before_comment = 2
split_before_logical_operator = true
```

| Kunci | Fungsi |
| --- | --- |
| `based_on_style` | Gaya dasar (`pep8`, `google`, `yapf`, `facebook`) |
| `column_limit` | Panjang baris maksimal |
| `indent_width` | Lebar indentasi |
| `spaces_before_comment` | Jumlah spasi sebelum komentar |
| `split_before_logical_operator` | Operator logika (`and`/`or`) di awal baris saat pecah baris |
| `use_tabs` | Pakai tab, bukan spasi |

Jika memakai file `.style.yapf`:

```ini
[style]
based_on_style = pep8
column_limit = 100
```

## Menonaktifkan di Blok Tertentu

YAPF membaca komentar `# yapf: disable` dan `# yapf: enable`.

```python
# yapf: disable
matriks = [
    1, 0, 0,
    0, 1, 0,
    0, 0, 1,
]
# yapf: enable
print(len(matriks))
```

Ada juga bentuk per baris: `# yapf: disable` di baris yang ingin dilewati, atau `# fmt: off`/`# fmt: on` pada versi baru.

```python
x = [1, 0, 0,   0, 1, 0,   0, 0, 1]   # yapf: disable
print(len(x))
```

| Komentar | Fungsi |
| --- | --- |
| `# yapf: disable` | Matikan YAPF sampai `# yapf: enable` |
| `# yapf: enable` | Aktifkan lagi |
| `# fmt: off` / `# fmt: on` | Bentuk yang juga didukung versi baru |

## Integrasi Editor

Di **VS Code**, pasang ekstensi YAPF atau atur lewat Python extension:

```json
{
  "editor.formatOnSave": true,
  "[python]": {
    "editor.defaultFormatter": "eeyore.yapf"
  }
}
```

Di **PyCharm**: Settings → Tools → External Tools, atau pilih YAPF sebagai formatter eksternal.

## Pre-commit Hook

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/google/yapf
    rev: v0.43.0
    hooks:
      - id: yapf
        args: [-i]
```

```bash
pip install pre-commit
pre-commit install
```

Jika hook CI hanya ingin memeriksa tanpa mengubah file, pakai `args: [-d]` atau `[--diff]` dan periksa exit code-nya.

## YAPF di CI

```yaml
# .github/workflows/format.yml
name: format
on: [push, pull_request]
jobs:
  yapf:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install yapf
      - run: yapf --diff --recursive .
```

## YAPF vs. Black vs. Ruff

| Aspek | YAPF | Black | Ruff format |
| --- | --- | --- | --- |
| Gaya | Bisa diatur banyak | Sangat tetap | Mirip Black |
| Pilihan gaya dasar | `pep8`, `google`, `yapf`, `facebook` | Tidak ada | Tidak ada |
| Kecepatan | Lebih lambat | Cepat | Sangat cepat |
| Konsistensi antar versi | Bisa berubah | Stabil | Stabil |
| Sekaligus linter | Tidak | Tidak | Ya |

## Kapan Pakai YAPF?

| Kebutuhan | Pilihan |
| --- | --- |
| Proyek yang mengikuti panduan gaya khusus | YAPF |
| Gaya Google di internal | YAPF (`--style google`) |
| Ingin formatter yang hampir tanpa konfigurasi | Black |
| Ingin cepat dan sekaligus lint | Ruff |
| Proyek baru tanpa gaya khusus | Black atau Ruff |

## Kesalahan yang Sering Terjadi

* **Lupa `-i`** → `yapf app.py` hanya mencetak hasil ke terminal, file tidak berubah. Pakai `yapf -i app.py` untuk mengubah file.
* **Mengira `yapf -d` mengubah file** → `-d` hanya menampilkan diff.
* **Konfigurasi tidak terbaca** → pastikan letak file `.style.yapf` atau `[tool.yapf]` ada di folder yang dicari, atau jalankan dari root proyek.
* **Menjalankan `yapf -i -r .` tanpa exclude** → folder `.venv`, `build`, atau `migrations` ikut diformat. Tambahkan `--exclude` atau atur di konfigurasi.
* **Hasil format berubah setelah upgrade YAPF** → perilaku YAPF bisa berubah antar versi. Kunci versi di dev dependency/pre-commit.
* **Mencampur YAPF dan Black** → hasilnya bertabrakan. Pilih satu formatter.
* **Mengira YAPF mencari bug** → YAPF hanya formatter. Untuk bug, pakai linter dan test.
* **Terlalu banyak `# yapf: disable`** → kode tidak konsisten dan sulit dirawat.
* **Konfigurasi `based_on_style` salah tulis** → YAPF gagal atau memakai gaya bawaan. Cek ejaan (`pep8`, `google`, `yapf`, `facebook`).
* **YAPF terasa lambat di repo besar** → itu batasan YAPF. Pertimbangkan Black atau Ruff format.

## Ringkasan

| Perintah / kunci | Fungsi |
| --- | --- |
| `pip install yapf` | Pasang YAPF |
| `yapf -i app.py` | Format file di tempat |
| `yapf -d app.py` | Lihat diff |
| `yapf -i -r .` | Format rekursif |
| `--style google` | Pilih gaya |
| `[tool.yapf]` | Konfigurasi di `pyproject.toml` |
| `# yapf: disable` / `enable` | Matikan sementara |

Contoh konfigurasi ada di [example/yapf/](./example/yapf/).

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
