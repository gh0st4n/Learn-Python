# Black

**Black** adalah **code formatter** untuk Python. Black merapikan kode secara otomatis mengikuti gaya PEP 8 dengan aturan yang sangat sedikit pilihan. Tujuannya menghilangkan debat gaya di *code review*.

Slogan Black: *"The uncompromising code formatter"*. Artinya, Black punya satu gaya bawaan dan hampir tidak bisa diubah.

Materi ini bagian dari [Code Formatting](./00INDEX.md). Daftar materi lain ada di [README.md](../../README.md).

## Kenapa Black?

| Tanpa formatter | Dengan Black |
| --- | --- |
| Setiap orang menulis gaya berbeda | Semua kode seragam |
| Review membahas spasi dan kutip | Review fokus logika |
| Format manual dan lupa | Otomatis saat simpan/commit |
| Diff git berisik | Diff hanya perubahan nyata |

## Instalasi

```bash
# di virtualenv proyek (disarankan)
pip install black

# cek versi
black --version
```

Black juga tersedia sebagai ekstensi editor (VS Code, PyCharm) dan pre-commit hook.

## Perintah Dasar

| Perintah | Fungsi |
| --- | --- |
| `black .` | Format semua file Python di folder ini |
| `black app.py` | Format satu file |
| `black --check .` | Cek tanpa mengubah; exit 1 jika ada yang perlu diformat |
| `black --diff .` | Tampilkan perubahan tanpa menulis file |
| `black --fast .` | Lewati pengecekan sintaks (lebih cepat) |
| `black --line-length 100 app.py` | Pakai panjang baris 100 |
| `black --target-version py312 .` | Target sintaks Python 3.12 |

Contoh:

```bash
black .
# reformatted app.py
# All done! ✨ 🍰 ✨
# 1 file reformatted.
```

```bash
black --check .
# would reformat app.py
# Oh no! 💥 💔 💥
# 1 file would be reformatted.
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

Sesudah `black`:

```python
def hitung(a, b):
    if a > b:
        return a + b
    return a - b


print(hitung(5, 3))
```

Kedua versi berjalan sama:

```python
def hitung(a, b):
    if a > b:
        return a + b
    return a - b


print(hitung(5, 3))       # 8
```

## Aturan Gaya Black

Black memilih gaya berikut secara bawaan:

| Aturan | Nilai Black |
| --- | --- |
| Panjang baris | 88 karakter |
| Indentasi | 4 spasi |
| Tanda kutip | Kutip ganda `"` |
| Baris kosong antar fungsi | 2 baris |
| Baris kosong antar method | 1 baris |
| Koma di akhir koleksi multi-baris | Ditambahkan otomatis |
| Spasi di dalam kurung | Dihapus |

Black memakai **magic trailing comma**: jika koleksi Python ditulis multi-baris dengan koma di akhir, Black mempertahankan bentuk multi-baris itu.

```python
angka = [
    1,
    2,
    3,
]
```

## Menonaktifkan di Baris Tertentu

Ada kalanya Black merusak tampilan yang disengaja, misalnya tabel atau matriks. Pakai komentar `# fmt: off` dan `# fmt: on`.

```python
# fmt: off
matriks = [
    1, 0, 0,
    0, 1, 0,
    0, 0, 1,
]
# fmt: on


def tambah(a, b):
    return a + b  # fmt: skip


print(len(matriks), tambah(1, 2))
```

| Komentar | Fungsi |
| --- | --- |
| `# fmt: off` | Matikan Black sampai `# fmt: on` |
| `# fmt: on` | Aktifkan lagi |
| `# fmt: skip` | Lewati baris/statement itu saja |

Gunakan seperlunya. Kode yang terlalu banyak `# fmt: off` sulit dirawat.

## Konfigurasi di pyproject.toml

```toml
[tool.black]
line-length = 88
target-version = ["py312"]
extend-exclude = '''
/(
  \.git
  | \.venv
  | build
  | dist
)/
'''
```

| Kunci | Fungsi |
| --- | --- |
| `line-length` | Panjang baris maksimal (default 88) |
| `target-version` | Daftar versi Python (`py38`, `py39`, ..., `py313`) |
| `include` / `exclude` | Regex file yang diformat/dilewati |
| `extend-exclude` | Tambahan pengecualian |
| `skip-string-normalization` | Jangan ubah kutip tunggal jadi ganda |

Black membaca konfigurasi dari `pyproject.toml`. Jika tidak ada, Black juga mengenali `.black` atau `setup.cfg`.

## Integrasi Editor

Di **VS Code**, set Black sebagai formatter:

```json
{
  "editor.formatOnSave": true,
  "[python]": {
    "editor.defaultFormatter": "ms-python.black-formatter"
  }
}
```

Di **PyCharm**, aktifkan *Reformat code* di Actions on Save lalu pilih Black di bagian Tools → Black.

## Pre-commit Hook

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/psf/black
    rev: 24.8.0
    hooks:
      - id: black
```

```bash
pip install pre-commit
pre-commit install
pre-commit run --all-files
```

Setiap commit, Black memformat file Python yang berubah.

## Black di CI

```yaml
# .github/workflows/format.yml
name: format
on: [push, pull_request]
jobs:
  black:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install black
      - run: black --check .
```

Pakai `--check` agar CI tidak mengubah file. Job gagal jika ada file yang belum diformat.

## Black vs. Ruff vs. YAPF

| Aspek | Black | Ruff format | YAPF |
| --- | --- | --- | --- |
| Kecepatan | Cepat | Sangat cepat (Rust) | Sedang |
| Gaya | Sangat konsisten | Kompatibel Black | Bisa diatur |
| Konfigurasi | Sedikit | Sedikit | Banyak |
| Sekaligus linter | Tidak | Ya | Tidak |

**Ruff format** kompatibel dengan gaya Black. Jika proyek sudah memakai Black, tidak perlu mengganti; Ruff bisa dipakai untuk lint saja.

## Kesalahan yang Sering Terjadi

* **Menjalankan `black .` tanpa `--check` di CI** → CI mengubah file kerja, bukan gagal. Pakai `black --check .`.
* **Black dan Ruff format dipakai bersamaan** → hasil bisa berbeda tipis. Pilih salah satu formatter.
* **Mengira Black memperbaiki bug** → Black hanya mengubah bentuk. Bug perlu linter dan test.
* **Konfigurasi tidak terbaca** → jalankan dari root proyek yang berisi `pyproject.toml`.
* **Black terlalu banyak menambah baris kosong di folder `migrations`** → tambahkan ke `extend-exclude`.
* **`# fmt: off` tanpa `# fmt: on`** → sisa file tidak diformat. Selalu pasangkan.
* **Black mengubah kutip tunggal jadi ganda, padahal proyek pakai kutip tunggal** → set `skip-string-normalization = true`.
* **Mengubah string multiline** → Black bisa mengubah indentasi string. Cek hasilnya sebelum commit.
* **Black dan isort berebut urutan impor atau format** → atur konfigurasi isort dengan profil black (`profile = "black"`), atau pakai Ruff.
* **File tidak diformat karena ekstensi aneh** → Black hanya memproses `.py` dan `.pyi` secara bawaan.
* **Memasang Black global** → lebih baik di virtualenv proyek atau dev dependency agar versi tim sama.
* **Lupa memberi `target-version`** → Black menebak dari kode, lalu bisa gagal memformat sintaks baru. Set `target-version` sesuai proyek.

## Ringkasan

| Perintah | Fungsi |
| --- | --- |
| `pip install black` | Pasang Black |
| `black .` | Format semua file |
| `black --check .` | Cek tanpa mengubah |
| `black --diff .` | Lihat perubahan |
| `# fmt: off` / `# fmt: on` | Matikan sementara |
| `[tool.black]` | Konfigurasi di `pyproject.toml` |

Contoh konfigurasi ada di [example/black/](./example/black/).

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
