# Pipenv

**Pipenv** adalah alat untuk mengelola **virtual environment** dan dependensi Python sekaligus. Pipenv dibuat oleh Kenneth Reitz dan sekarang dikelola komunitas PyPA.

Pipenv menggabungkan `pip` dan `virtualenv` menjadi satu alur kerja. Dependensi dicatat di `Pipfile`, lalu dikunci di `Pipfile.lock` agar instalasi bisa diulang sama persis di komputer lain.

Materi ini bagian dari [Concurrency](../00INDEX.md). Daftar isi utama ada di [00INDEX.md](../00INDEX.md).

## Kenapa Pipenv?

Tanpa Pipenv, alur biasanya: buat venv, aktifkan, `pip install`, lalu `pip freeze > requirements.txt`. Pipenv menyederhanakannya:

| Tanpa Pipenv | Dengan Pipenv |
| --- | --- |
| `python -m venv .venv` | `pipenv install` (otomatis) |
| `source .venv/bin/activate` | `pipenv shell` atau `pipenv run` |
| `pip install requests` | `pipenv install requests` |
| `pip freeze > requirements.txt` | `Pipfile.lock` otomatis |
| Pisah dev dan prod manual | `[dev-packages]` di `Pipfile` |

## Instalasi

```bash
# disarankan lewat pipx agar tidak mengotori Python global
pipx install pipenv

# atau lewat pip
pip install --user pipenv

# cek versi
pipenv --version
```

Jika `pipenv` tidak ditemukan setelah `pip install --user`, tambahkan `~/.local/bin` (Linux/macOS) atau `%APPDATA%\Python\Scripts` (Windows) ke `PATH`.

## Perintah Dasar

| Perintah | Fungsi |
| --- | --- |
| `pipenv install` | Buat virtualenv dan pasang paket dari `Pipfile` |
| `pipenv install requests` | Pasang paket dan catat di `Pipfile` |
| `pipenv install --dev pytest` | Pasang paket khusus pengembangan |
| `pipenv uninstall requests` | Hapus paket |
| `pipenv shell` | Masuk ke shell dalam virtualenv |
| `pipenv run python app.py` | Jalankan perintah di dalam virtualenv |
| `pipenv graph` | Lihat pohon dependensi |
| `pipenv lock` | Perbarui `Pipfile.lock` |
| `pipenv sync` | Pasang persis sesuai `Pipfile.lock` |
| `pipenv check` | Cek kerentanan keamanan (butuh layanan eksternal) |
| `pipenv --venv` | Lihat lokasi virtualenv proyek |
| `pipenv --rm` | Hapus virtualenv proyek |
| `pipenv clean` | Hapus paket yang tidak ada di lock |

## Alur Kerja Proyek Baru

```bash
mkdir proyek-saya
cd proyek-saya

# buat virtualenv + Pipfile, pasang paket
pipenv install requests

# pasang paket pengembangan
pipenv install --dev pytest

# jalankan skrip
pipenv run python -c "import requests; print(requests.__version__)"

# atau masuk ke shell
pipenv shell
python -c "import sys; print(sys.executable)"
exit
```

Pipenv menyimpan virtualenv di folder khusus (misalnya `~/.local/share/virtualenvs/`), bukan di dalam folder proyek. Jika ingin di dalam proyek, set `PIPENV_VENV_IN_PROJECT=1`:

```bash
PIPENV_VENV_IN_PROJECT=1 pipenv install
# hasil: folder .venv/ di dalam proyek
```

## Pipfile

`Pipfile` adalah file TOML berisi daftar paket. Contoh:

```toml
[[source]]
url = "https://pypi.org/simple"
verify_ssl = true
name = "pypi"

[packages]
requests = "*"

[dev-packages]
pytest = "*"

[requires]
python_version = "3.12"

[scripts]
mulai = "python app.py"
tes = "pytest -q"
```

| Bagian | Fungsi |
| --- | --- |
| `[[source]]` | Sumber paket (default PyPI) |
| `[packages]` | Paket utama |
| `[dev-packages]` | Paket pengembangan |
| `[requires]` | Versi Python yang diinginkan |
| `[scripts]` | Alias perintah pendek |

Skrip di bagian `[scripts]` dijalankan dengan:

```bash
pipenv run mulai
pipenv run tes
```

## Pipfile.lock

`Pipfile.lock` dibuat otomatis oleh Pipenv. Isinya versi persis semua paket (termasuk dependensi turunan) dalam format JSON, lengkap dengan hash untuk verifikasi.

```json
{
    "_meta": {
        "hash": {"sha256": "..."},
        "pipfile-spec": 6,
        "requires": {"python_version": "3.12"},
        "sources": [{"name": "pypi", "url": "https://pypi.org/simple", "verify_ssl": true}]
    },
    "default": {},
    "develop": {}
}
```

Aturannya:

* **Commit `Pipfile` dan `Pipfile.lock`** ke git.
* **Jangan edit `Pipfile.lock` manual.** Ubah lewat `pipenv install` / `pipenv lock`.
* Di server produksi, pakai `pipenv sync` (atau `pipenv install --deploy`) agar versi sesuai lock.

## Dev vs. Produksi

```bash
# lokal: pasang semua termasuk dev
pipenv sync --dev

# produksi: hanya paket utama, gagal jika lock tidak cocok dengan Pipfile
pipenv install --deploy
```

`--deploy` berguna di CI/CD: build gagal jika `Pipfile.lock` tertinggal dari `Pipfile`.

## Variabel Lingkungan (.env)

Pipenv otomatis membaca file `.env` di folder proyek saat `pipenv run` atau `pipenv shell` dipakai.

```text
# .env
DATABASE_URL=postgresql://localhost:5432/app
DEBUG=true
```

```bash
pipenv run python -c "import os; print(os.environ.get('DATABASE_URL'))"
```

Jangan commit `.env` berisi rahasia. Tambahkan `.env` ke `.gitignore`.

## Menjalankan Tanpa Virtualenv Global

Virtualenv Pipenv tidak perlu diaktifkan. Cukup awali perintah dengan `pipenv run`:

```bash
pipenv run python app.py
pipenv run pytest
```

Ini cara paling aman untuk skrip dan CI karena tidak bergantung pada shell yang aktif.

## Pipenv vs. Alat Lain

| Alat | Kekuatan | Catatan |
| --- | --- | --- |
| `venv` + `pip` | Bawaan Python, sederhana | Tidak ada lock file bawaan |
| **Pipenv** | Venv + lock + dev/prod dalam satu alur | Proyek lama, development lebih lambat |
| Poetry | Manajemen dependensi + build package | Fokus pada library |
| uv | Sangat cepat, pengganti pip/venv | Lebih baru |

Pipenv tetap dipakai di banyak proyek. Untuk proyek baru, pertimbangkan `uv` atau `Poetry` jika butuh build package.

## Kapan Pakai Pipenv?

| Kebutuhan | Pilihan |
| --- | --- |
| Proyek aplikasi dengan virtualenv + lock | Pipenv |
| Proyek yang sudah punya `requirements.txt` | `pip` + `venv` |
| Library yang akan dipublikasikan | Poetry / `pyproject.toml` |
| Ingin kecepatan instalasi maksimal | `uv` |

## Kesalahan yang Sering Terjadi

* **Lupa `pipenv run`** → perintah memakai Python global, bukan virtualenv proyek.
* **Mengedit `Pipfile` manual lalu lupa lock** → `Pipfile.lock` tidak cocok. Jalankan `pipenv lock`.
* **Tidak commit `Pipfile.lock`** → versi paket berbeda di komputer lain.
* **Menjalankan `pip` langsung di dalam `pipenv shell`** → tidak tercatat di `Pipfile`. Selalu pakai `pipenv install`.
* **Memasang paket dev di produksi** → pakai `pipenv install --deploy` atau `pipenv sync` tanpa `--dev`.
* **Mencampur `.venv` manual dan Pipenv** → bingung venv mana yang dipakai. Cek dengan `pipenv --venv`.
* **`pipenv` tidak ditemukan setelah `pip install --user`** → folder `Scripts`/`bin` belum ada di `PATH`.
* **Virtualenv di folder global terasa hilang** → cek `pipenv --venv`. Set `PIPENV_VENV_IN_PROJECT=1` agar venv ada di proyek.
* **Commit `.env` berisi rahasia** → tambahkan `.env` ke `.gitignore`.
* **`pipenv check` gagal karena jaringan** → perintah ini memanggil layanan eksternal (PyUp/Safety), bukan hanya cek lokal.

Contoh Pipfile ada di [example/Pipenv/](./example/Pipenv/).

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
