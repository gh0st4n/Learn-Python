# virtualenv

**virtualenv** adalah alat untuk membuat **virtual environment** (lingkungan Python terisolasi). Satu folder berisi Python beserta paket-paketnya sendiri, terpisah dari Python sistem dan proyek lain.

Dengan virtualenv, proyek A bisa memakai `requests 2.25` dan proyek B memakai `requests 2.32` tanpa saling mengganggu.

Materi ini bagian dari [Concurrency](../00INDEX.md). Daftar isi utama ada di [00INDEX.md](../00INDEX.md).

## virtualenv vs. venv

Sejak Python 3.3, modul `venv` sudah ada di standard library. Untuk sebagian besar kasus, `venv` sudah cukup. virtualenv tetap berguna karena lebih cepat, mendukung Python lama, dan punya fitur tambahan.

| Aspek | `venv` | `virtualenv` |
| --- | --- | --- |
| Bagian dari Python | Ya (bawaan) | Tidak, perlu dipasang |
| Kecepatan membuat | Cukup cepat | Lebih cepat |
| Python 2 / 3.3 ke bawah | Tidak | Ya |
| Fitur | Dasar | Lebih banyak (seed, prompt, dll.) |
| Perintah | `python -m venv .venv` | `virtualenv .venv` |

## Instalasi

```bash
# disarankan lewat pipx agar tidak mengotori Python global
pipx install virtualenv

# atau lewat pip
pip install --user virtualenv

# cek versi
virtualenv --version
```

Jika `venv` sudah ada, Anda tidak wajib memasang virtualenv.

## Perintah Dasar

| Perintah | Fungsi |
| --- | --- |
| `virtualenv .venv` | Buat virtualenv di folder `.venv` |
| `virtualenv -p python3.12 .venv` | Pilih interpreter tertentu |
| `source .venv/bin/activate` | Aktifkan (Linux/macOS) |
| `.venv\Scripts\activate` | Aktifkan (Windows CMD) |
| `.venv\Scripts\Activate.ps1` | Aktifkan (Windows PowerShell) |
| `deactivate` | Keluar dari virtualenv |
| `pip install requests` | Pasang paket ke virtualenv aktif |
| `pip freeze > requirements.txt` | Simpan daftar paket |
| `pip install -r requirements.txt` | Pasang ulang dari daftar |
| `virtualenv --clear .venv` | Kosongkan lalu buat ulang |
| `rm -rf .venv` | Hapus virtualenv (cukup hapus foldernya) |

## Alur Kerja Proyek

```bash
mkdir proyek-saya
cd proyek-saya

# buat virtualenv
virtualenv .venv

# aktifkan
source .venv/bin/activate        # Linux/macOS
# .venv\Scripts\activate         # Windows CMD

# cek python yang dipakai
which python                     # Linux/macOS
# where python                   # Windows

# pasang paket
pip install requests

# simpan daftar paket
pip freeze > requirements.txt

# keluar
deactivate
```

Saat virtualenv aktif, prompt shell biasanya menampilkan nama folder, misalnya `(.venv)`.

## Memakai Python Bawaan (`venv`)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install requests
pip freeze > requirements.txt
deactivate
```

Cara ini tidak perlu memasang apa pun dan cukup untuk proyek biasa.

## Menggunakan virtualenv di Proyek

```text
proyek-saya/
├── .venv/              # virtualenv (jangan di-commit)
├── requirements.txt    # daftar paket
└── app.py
```

Tambahkan ke `.gitignore`:

```text
.venv/
__pycache__/
*.pyc
```

Virtualenv berisi file biner dan path yang bergantung pada komputer. Jadi **jangan commit foldernya**. Cukup commit `requirements.txt` (atau `pyproject.toml`/`Pipfile`).

## Tanpa Aktivasi

Anda bisa memakai Python di virtualenv tanpa mengaktifkannya:

```bash
.venv/bin/python app.py
.venv/bin/pip install requests
```

Di Windows:

```text
.venv\Scripts\python.exe app.py
```

Cara ini berguna untuk skrip, cron, dan CI.

## Memilih Versi Python

```bash
virtualenv -p python3.12 .venv
# atau
virtualenv --python=/usr/bin/python3.11 .venv
```

Versi Python yang dipilih harus sudah terpasang di komputer. Untuk memasang banyak versi Python, gunakan [pyenv](./pyenv.md).

## virtualenv dan Alat Lain

| Alat | Mengatur apa | Catatan |
| --- | --- | --- |
| **virtualenv** | Isolasi paket | Perlu dipasang |
| `venv` | Isolasi paket | Bawaan Python |
| [pyenv](./pyenv.md) | Versi Python | Bisa dikombinasikan |
| [Pipenv](./Pipenv.md) | Venv + dependensi | Membuat venv otomatis |
| `conda` | Versi Python + paket | Cocok untuk data science |
| `uv` | Versi Python + paket + venv | Cepat, satu alat |

Kombinasi umum: `pyenv` untuk versi Python, `virtualenv`/`venv` untuk isolasi paket per proyek.

## Kapan Pakai virtualenv?

| Kebutuhan | Pilihan |
| --- | --- |
| Isolasi paket per proyek | `venv` (bawaan) atau `virtualenv` |
| Butuh Python lama (2.7/3.5) | `virtualenv` |
| Ingin membuat venv lebih cepat | `virtualenv` |
| Butuh lock file dan dev/prod | `Pipenv` atau `uv` |
| Ganti versi Python | `pyenv` |

## Kesalahan yang Sering Terjadi

* **Lupa mengaktifkan virtualenv** → `pip install` masuk ke Python global. Cek dengan `which python` / `where python`.
* **Mengaktifkan virtualenv yang salah folder** → prompt menunjukkan nama venv. Cek path sebelum memasang paket.
* **Commit folder `.venv/` ke git** → repo membengkak dan path rusak di komputer lain. Tambahkan ke `.gitignore`.
* **Memindahkan folder proyek setelah membuat virtualenv** → skrip di `.venv/bin` menyimpan path absolut. Buat ulang venv di lokasi baru.
* **Menjalankan `deactivate` sebelum venv aktif** → muncul error "not found". Tidak berbahaya.
* **Memasang paket dengan `sudo pip`** → merusak Python sistem. Jangan pakai `sudo` di dalam virtualenv.
* **Mengira virtualenv mengganti versi Python** → virtualenv hanya mengisolasi paket. Untuk ganti versi, pakai `pyenv` atau `-p`.
* **Lupa `pip freeze > requirements.txt`** → orang lain tidak tahu paket apa yang dibutuhkan.
* **Menjalankan `requirements.txt` berisi path lokal** → baris seperti `-e .` atau path absolut bisa gagal di komputer lain.

Contoh pembuatan venv ada di [example/virtualenv/](./example/virtualenv/).

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
