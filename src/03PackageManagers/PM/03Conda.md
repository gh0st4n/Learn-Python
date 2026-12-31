# Conda

**Conda** adalah package manager sekaligus environment manager. Conda tidak hanya mengurus package Python, tetapi juga program lain dan library C/C++ yang dibutuhkan package Python (seperti NumPy atau PyTorch).

Conda berjalan di Linux, macOS, dan Windows. Ia bisa membuat lingkungan terpisah dengan versi Python berbeda dalam satu komputer.

## Conda vs. pip vs. venv

| Hal | Conda | pip | venv |
| --- | --- | --- | --- |
| Mengelola package Python | Ya | Ya | Tidak |
| Mengelola library non-Python (C/C++, CUDA) | Ya | Tidak | Tidak |
| Membuat lingkungan terpisah | Ya | Tidak | Ya |
| Versi Python berbeda per lingkungan | Ya | Tidak | Tidak |
| Gudang package | Anaconda, conda-forge | [PyPI](./01PyPI.md) | — |

venv hanya membuat lingkungan. pip hanya memasang package Python. Conda melakukan keduanya, termasuk menyiapkan versi Python dan library sistem.

## Anaconda vs. Miniconda

| Produk | Isi | Cocok untuk |
| --- | --- | --- |
| Anaconda | Conda + ratusan package siap pakai (besar, beberapa GB) | Langsung dipakai untuk data science |
| Miniconda | Hanya Conda + Python dasar (kecil) | Pasang package sendiri sesuai kebutuhan |

Untuk belajar dan proyek yang tidak butuh banyak package sekaligus, **Miniconda** lebih ringan. Unduh dari <https://docs.conda.io/projects/miniconda/en/latest/>.

Setelah terpasang, periksa:

```bash
conda --version
```

## Perintah Dasar Conda

| Perintah | Fungsi |
| --- | --- |
| `conda create -n nama python=3.12` | Buat lingkungan baru |
| `conda activate nama` | Aktifkan lingkungan |
| `conda deactivate` | Keluar dari lingkungan |
| `conda install paket` | Pasang package di lingkungan aktif |
| `conda list` | Lihat package terpasang |
| `conda remove paket` | Hapus package |
| `conda update paket` | Perbarui package |
| `conda env list` | Lihat semua lingkungan |
| `conda env remove -n nama` | Hapus lingkungan |

### Membuat Lingkungan

```bash
# lingkungan baru dengan Python 3.12
conda create -n belajar python=3.12

# aktifkan
conda activate belajar

# cek Python yang dipakai
python --version

# pasang package
conda install numpy pandas

# keluar
conda deactivate
```

Lingkungan disimpan di folder conda (biasanya `~/miniconda3/envs/nama`), bukan di folder proyek.

### Melihat Lingkungan

```bash
conda env list
```

Tanda `*` menandai lingkungan yang sedang aktif. Lingkungan `base` adalah lingkungan bawaan yang dibuat saat conda dipasang.

### Menghapus Lingkungan

```bash
conda env remove -n belajar
```

Hapus juga jika lingkungan sudah tidak dipakai agar ruang disk tidak penuh.

## Channel: Asal Package

**Channel** adalah gudang tempat conda mengambil package.

| Channel | Isi |
| --- | --- |
| `defaults` | Gudang utama Anaconda |
| `conda-forge` | Komunitas, package lebih banyak dan lebih baru |
| `bioconda` | Package bioinformatika |

```bash
# pasang dari conda-forge
conda install -c conda-forge numpy

# menambahkan conda-forge ke daftar channel
conda config --add channels conda-forge
```

Sebagian besar package ilmiah tersedia di `conda-forge`. Perhatikan dari channel mana package diambil karena versi antar channel bisa berbeda.

## environment.yml

Agar proyek bisa dibuat ulang di komputer lain, simpan daftar package ke `environment.yml`.

```bash
# ekspor lingkungan aktif
conda env export > environment.yml

# versi tanpa build string (lebih portabel)
conda env export --from-history > environment.yml
```

Contoh isi `environment.yml`:

```yaml
name: belajar
channels:
  - conda-forge
  - defaults
dependencies:
  - python=3.12
  - numpy=2.1
  - pandas=2.2
  - pip
  - pip:
      - requests==2.32.0
```

Membuat lingkungan dari file:

```bash
conda env create -f environment.yml
conda activate belajar
```

## pip di Dalam Conda

Conda boleh memakai pip, tetapi urutannya penting:

1. Pasang package dengan conda sebanyak mungkin.
2. Jika package tidak ada di conda, baru pakai pip.
3. Jalankan pip **setelah** semua package conda terpasang.

```bash
conda install numpy pandas
python -m pip install requests
```

Mengapa urutan ini penting? Conda mengelola dependensi berdasarkan catatannya sendiri. Jika pip memasang package lalu conda mengubah library yang dipakai package itu, package pip bisa rusak.

Hindari mencampur pip dan conda untuk package yang sama.

## Alur Kerja Harian

1. `conda create -n proyek python=3.12`
2. `conda activate proyek`
3. `conda install numpy pandas`
4. `conda env export --from-history > environment.yml`
5. Jalankan program: `python main.py`
6. Di komputer lain: `conda env create -f environment.yml`

Jika conda tidak dipakai lagi, `conda deactivate` atau hapus lingkungannya.

## Kapan Pakai Conda?

| Kebutuhan | Pilihan |
| --- | --- |
| Data science, ML, banyak library C/C++ | Conda |
| Butuh versi Python berbeda untuk proyek berbeda | Conda |
| Proyek web Python biasa | pip + venv atau uv |
| Aplikasi biasa tanpa library ilmiah | pip + venv atau uv |
| Ingin alat tunggal lintas OS | Conda atau uv |

## Kesalahan yang Sering Terjadi

* **Memasang package ke `base`** → lingkungan bawaan jadi kacau. Selalu buat lingkungan proyek sendiri.
* **Lupa `conda activate`** → package terpasang ke `base`, bukan proyek.
* **Mencampur pip dan conda untuk package yang sama** → dependensi bentrok. Pilih satu sumber per package.
* **Mengira `conda` sama dengan `pip`** → conda mengelola library non-Python juga; perintahnya berbeda.
* **Memakai `environment.yml` hasil `conda env export` biasa di OS lain** → build string bisa tidak cocok. Pakai `--from-history`.
* **Mengira Anaconda wajib** → Miniconda cukup dan jauh lebih kecil.
* **Lupa menjalankan `conda init` setelah memasang** → `conda activate` tidak berfungsi di shell. Ikuti petunjuk installer.
* **Menghapus isi folder `envs/` secara manual** → catatan conda jadi tidak cocok. Pakai `conda env remove`.

Contoh environment.yml ada di [example/03Conda/](./example/03Conda/).

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
