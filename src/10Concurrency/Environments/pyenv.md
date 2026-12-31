# pyenv

**pyenv** adalah alat untuk memasang dan mengganti **beberapa versi Python** di satu komputer (Linux dan macOS). pyenv tidak mengubah Python sistem. Ia mengatur `PATH` supaya perintah `python` mengarah ke versi yang dipilih.

Dengan pyenv, proyek lama yang butuh Python 3.8 dan proyek baru yang butuh Python 3.12 bisa jalan berdampingan.

Materi ini bagian dari [Concurrency](../00INDEX.md). Daftar isi utama ada di [00INDEX.md](../00INDEX.md).

## Kenapa pyenv?

| Tanpa pyenv | Dengan pyenv |
| --- | --- |
| Satu versi Python dari OS | Banyak versi berdampingan |
| Upgrade Python bisa merusak sistem | Versi sistem tidak disentuh |
| Ganti versi manual | `pyenv local 3.12` per folder |
| Instalasi manual dari source | `pyenv install 3.12` |

pyenv hanya mengatur **versi Python**. Untuk paket, gunakan `pip`, `venv`, `Pipenv`, `uv`, atau `Poetry`.

## Instalasi

### Linux / macOS (disarankan)

```bash
# pasang dependensi build (contoh Ubuntu/Debian)
sudo apt update
sudo apt install -y make build-essential libssl-dev zlib1g-dev \
  libbz2-dev libreadline-dev libsqlite3-dev curl git \
  libncursesw5-dev xz-utils tk-dev libxml2-dev libxmlsec1-dev \
  libffi-dev liblzma-dev

# pasang pyenv
curl https://pyenv.run | bash
```

Tambahkan ke `~/.bashrc` (atau `~/.zshrc`):

```bash
export PYENV_ROOT="$HOME/.pyenv"
export PATH="$PYENV_ROOT/bin:$PATH"
eval "$(pyenv init -)"
```

Muat ulang shell: `exec "$SHELL"`.

### macOS dengan Homebrew

```bash
brew install pyenv
```

Lalu tambahkan baris `eval "$(pyenv init -)"` ke `~/.zshrc`.

> pyenv tidak mendukung Windows native. Di Windows, pakai **pyenv-win** atau `uv python`.

## Perintah Dasar

| Perintah | Fungsi |
| --- | --- |
| `pyenv --version` | Cek versi pyenv |
| `pyenv versions` | Daftar versi yang sudah terpasang |
| `pyenv install --list` | Daftar versi yang bisa dipasang |
| `pyenv install 3.12.7` | Pasang versi tertentu |
| `pyenv uninstall 3.12.7` | Hapus versi |
| `pyenv global 3.12.7` | Versi default untuk semua folder |
| `pyenv local 3.12.7` | Versi untuk folder ini (buat `.python-version`) |
| `pyenv shell 3.11.9` | Versi untuk shell ini saja |
| `pyenv version` | Versi yang sedang aktif |
| `pyenv which python` | Lokasi `python` yang dipakai |
| `pyenv rehash` | Perbarui shim setelah memasang paket |
| `pyenv doctor` | Cek kesehatan instalasi (lewat plugin) |

## Alur Kerja

```bash
# lihat versi yang tersedia
pyenv install --list | grep -E "^  3\."

# pasang dua versi
pyenv install 3.11.9
pyenv install 3.12.7

# atur default global
pyenv global 3.12.7

# cek
pyenv versions
python --version
```

### Per proyek dengan `local`

```bash
mkdir proyek-lama
cd proyek-lama
pyenv local 3.11.9       # menulis "3.11.9" ke .python-version
python --version         # Python 3.11.9

cd ..
python --version         # kembali ke versi global
```

File `.python-version` sebaiknya di-commit ke git agar anggota tim memakai versi yang sama.

### Urutan prioritas versi

pyenv memilih versi dari yang paling spesifik:

1. `PYENV_VERSION` (variabel lingkungan) atau `pyenv shell`
2. `.python-version` di folder saat ini atau folder induknya (`pyenv local`)
3. file `.python-version` global di `~/.pyenv/version` (`pyenv global`)
4. versi sistem

## Shims

pyenv bekerja dengan **shim**: file kecil di `$(pyenv root)/shims` yang meneruskan perintah ke versi Python yang aktif.

```bash
pyenv which python        # mis. /home/user/.pyenv/versions/3.12.7/bin/python
pyenv rehash              # perbarui daftar shim
```

Jika setelah `pip install` muncul peringatan "shims", jalankan `pyenv rehash`.

## pyenv dan Virtualenv

Setiap versi Python hasil `pyenv install` sudah punya `venv` sendiri:

```bash
pyenv local 3.12.7
python -m venv .venv
source .venv/bin/activate
pip install requests
deactivate
```

Anda juga bisa memasang plugin **pyenv-virtualenv** untuk membuat dan mengelola virtualenv lewat pyenv:

```bash
git clone https://github.com/pyenv/pyenv-virtualenv.git \
  "$(pyenv root)/plugins/pyenv-virtualenv"
echo 'eval "$(pyenv virtualenv-init -)"' >> ~/.bashrc

pyenv virtualenv 3.12.7 proyek-saya
pyenv local proyek-saya
```

## pyenv vs. Alat Lain

| Alat | Mengatur apa | Catatan |
| --- | --- | --- |
| **pyenv** | Versi Python | Tidak mengatur paket |
| `venv` / `virtualenv` | Isolasi paket | Memakai Python yang sudah ada |
| `Pipenv` | Venv + dependensi | Bisa dikombinasikan dengan pyenv |
| `conda` | Versi Python + paket | Cocok untuk data science |
| `uv` | Versi Python + paket + venv | Cepat, satu alat |

Kombinasi umum: **pyenv** untuk versi Python, lalu **venv** atau **Pipenv** untuk paket di tiap proyek.

## Kapan Pakai pyenv?

| Kebutuhan | Pilihan |
| --- | --- |
| Butuh beberapa versi Python di Linux/macOS | pyenv |
| Menguji kode di Python 3.10, 3.11, 3.12 | pyenv |
| Proyek dengan versi Python berbeda | pyenv + `.python-version` |
| Hanya butuh isolasi paket | `venv` |
| Windows | pyenv-win atau `uv python` |

## Kesalahan yang Sering Terjadi

* **`pyenv: command not found`** → baris `PYENV_ROOT`, `PATH`, dan `eval "$(pyenv init -)"` belum ada di file profil shell, atau shell belum dimuat ulang.
* **Shim tidak tahu perintah baru** → jalankan `pyenv rehash`.
* **`python` tetap memakai versi sistem** → cek `pyenv version` dan `pyenv which python`; pastikan shim pyenv ada di depan `PATH`.
* **Instalasi versi gagal saat build** → dependensi build belum lengkap (lihat bagian Instalasi).
* **Lupa `eval "$(pyenv init -)"`** → shim tidak aktif walau pyenv sudah terpasang.
* **Mengira pyenv mengatur paket** → pyenv hanya mengatur versi Python. Paket tetap perlu venv/pip.
* **Tidak commit `.python-version`** → tim memakai versi Python berbeda.
* **Memakai pyenv di Windows** → tidak didukung. Pakai pyenv-win.
* **`pyenv uninstall` versi yang sedang dipakai** → ganti dulu `global`/`local` ke versi lain.
* **Menjalankan `pyenv` lewat `sudo`** → jangan. pyenv harus berjalan sebagai user biasa agar file di `~/.pyenv` tetap milik Anda.

Contoh `.python-version` ada di [example/pyenv/](./example/pyenv/).

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
