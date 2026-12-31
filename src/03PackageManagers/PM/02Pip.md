# Pip

**pip** adalah package manager standar Python. Pip dipakai untuk memasang, membarui, dan menghapus package yang bukan bagian dari standard library.

Pip mengambil package dari gudang seperti [PyPI](./01PyPI.md), lalu memasangnya ke lingkungan Python yang dipakai.

## Memastikan pip Ada

Pip biasanya sudah ikut terpasang bersama Python. Cara memeriksa:

```bash
python3 -m pip --version
```

Jika belum ada, pasang lewat modul `ensurepip`:

```bash
python3 -m ensurepip --upgrade
```

Selalu jalankan pip dengan `python3 -m pip`, bukan langsung `pip`. Bentuk itu memastikan pip yang dipakai adalah milik Python yang sama.

| Perintah | Arti |
| --- | --- |
| `pip install requests` | Pakai pip pertama di `PATH` (bisa salah Python) |
| `python3 -m pip install requests` | Pakai pip milik `python3` (lebih aman) |

## Virtual Environment Dulu

Sebelum memasang package, buat **virtual environment** (venv) agar package proyek tidak bercampur dengan Python sistem.

```bash
# buat venv di folder proyek
python3 -m venv .venv

# aktifkan (Linux/macOS)
source .venv/bin/activate

# aktifkan (Windows PowerShell)
.venv\Scripts\Activate.ps1

# setelah aktif, prompt berubah jadi (.venv)
```

Setelah aktif, `python3 -m pip install ...` memasang ke dalam `.venv`.

## Perintah pip yang Sering Dipakai

| Perintah | Fungsi |
| --- | --- |
| `python3 -m pip install nama` | Pasang package |
| `python3 -m pip install nama==1.2.3` | Pasang versi persis |
| `python3 -m pip install --upgrade nama` | Perbarui package |
| `python3 -m pip uninstall nama` | Hapus package |
| `python3 -m pip list` | Lihat package terpasang |
| `python3 -m pip show nama` | Lihat detail satu package |
| `python3 -m pip freeze` | Cetak daftar package dan versinya |
| `python3 -m pip install -r requirements.txt` | Pasang semua dari file |
| `python3 -m pip check` | Periksa bentrok dependensi |

### install

```bash
# versi terbaru
python3 -m pip install requests

# versi tertentu
python3 -m pip install requests==2.32.0

# versi minimal
python3 -m pip install "requests>=2.30"

# rentang versi
python3 -m pip install "requests>=2.30,<3"

# lebih dari satu package
python3 -m pip install requests rich

# upgrade
python3 -m pip install --upgrade requests
```

Tanda kutip diperlukan di shell agar `<`, `>`, dan `>=` tidak dianggap pengalihan file.

### list dan show

```bash
python3 -m pip list
python3 -m pip list --outdated      # cek versi lebih baru
python3 -m pip show requests        # versi, lokasi, dependensi
```

### uninstall

```bash
python3 -m pip uninstall requests
```

Pip akan meminta konfirmasi. Tambahkan `-y` untuk langsung hapus.

## requirements.txt

`requirements.txt` adalah file teks berisi daftar dependensi proyek. Satu baris satu package.

```text
requests==2.32.0
rich==13.9.4
beautifulsoup4>=4.12,<5
```

Perintah penting:

```bash
# buat file dari package yang terpasang
python3 -m pip freeze > requirements.txt

# pasang semua isi file
python3 -m pip install -r requirements.txt

# pasang tanpa melihat daftar versi (tidak disarankan)
# python3 -m pip install --no-deps -r requirements.txt
```

| Cara menulis | Arti |
| --- | --- |
| `requests` | Versi terbaru apa saja |
| `requests==2.32.0` | Harus persis versi ini |
| `requests>=2.30` | Minimal versi ini |
| `requests>=2.30,<3` | Dari 2.30 sampai sebelum 3 |
| `requests~=2.32` | 2.32 atau versi patch yang lebih baru |

Untuk proyek nyata, kunci versi persis hasil `pip freeze` atau pakai lock file dari alat seperti uv/Poetry.

## Memasang dari Sumber Lain

Pip tidak hanya mengambil dari PyPI.

```bash
# dari file wheel lokal
python3 -m pip install ./package-1.0.0-py3-none-any.whl

# dari source lokal
python3 -m pip install ./folder-package

# mode editable: perubahan kode langsung terpakai
python3 -m pip install -e .

# dari git
python3 -m pip install git+https://github.com/user/repo.git
```

Mode editable (`-e .`) berguna saat mengembangkan package sendiri.

## Cache pip

Pip menyimpan file yang sudah diunduh di cache agar pemasangan berikutnya lebih cepat.

```bash
python3 -m pip cache dir        # lokasi cache
python3 -m pip cache list       # isi cache
python3 -m pip cache purge      # kosongkan cache
```

## pip dan venv

| Situasi | Perilaku pip |
| --- | --- |
| Venv aktif | Memasang ke `.venv` proyek |
| Venv tidak aktif | Memasang ke Python sistem |
| Di Linux dengan Python sistem | Bisa gagal karena "externally-managed-environment" |
| Tanpa izin admin | Bisa pakai `--user` untuk memasang ke folder pengguna |

Daftar package terpasang juga bisa dilihat dari pip di lingkungan yang sedang aktif. Pastikan venv aktif sebelum `pip freeze`.

## Alat Terkait

| Alat | Fungsi |
| --- | --- |
| `pip list` | Lihat package |
| `pip-audit` | Cek celah keamanan |
| `pipx` | Pasang aplikasi Python sebagai perintah CLI di lingkungan terpisah |
| uv | Pengganti pip yang lebih cepat |

## Kesalahan yang Sering Terjadi

* **Memasang tanpa venv** → package bercampur dengan Python sistem. Aktifkan venv dulu.
* **Memakai `pip` langsung padahal ada beberapa Python** → package masuk ke Python lain. Pakai `python3 -m pip`.
* **Lupa tanda kutip di versi (`pip install "requests>=2.30"`)** → shell membaca `>` sebagai pengalihan file. Selalu pakai tanda kutip.
* **Menjalankan `pip freeze` di luar venv** → daftar terisi semua package sistem.
* **`externally-managed-environment` di Linux** → jangan paksa dengan `--break-system-packages`. Pakai venv.
* **Memakai `pip search`** → perintah itu sudah tidak berfungsi di PyPI. Cari lewat situs PyPI.
* **Mengira `pip install --upgrade` memperbarui semua package** → hanya package yang disebut. Untuk semua, pakai `pip list --outdated` lalu upgrade satu per satu.
* **Memasang package dengan `sudo pip`** → merusak Python sistem. Pasang di venv.
* **Tidak mencatat dependensi** → proyek gagal di komputer lain. Simpan ke `requirements.txt`.

Contoh requirements.txt ada di [example/02Pip/](./example/02Pip/).

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
