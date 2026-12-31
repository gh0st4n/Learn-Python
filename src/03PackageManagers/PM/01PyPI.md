# PyPI

**PyPI** (*Python Package Index*) adalah gudang paket Python di internet. Paket di PyPI ditulis oleh komunitas dan perusahaan, lalu bisa dipasang siapa saja dengan alat seperti `pip`, `uv`, atau `Poetry`.

Nama PyPI biasa diucapkan "pie-pee-eye". Situsnya ada di <https://pypi.org>.

Isi PyPI ratusan ribu package: dari contoh `hello world` sederhana sampai library machine learning.

## PyPI vs. pip

| Hal | PyPI | pip |
| --- | --- | --- |
| Bentuk | Situs gudang paket | Alat di komputer |
| Tugas | Menyimpan dan menampilkan paket | Mengunduh dan memasang dari PyPI |
| Perintah | — (pakai browser) | `pip install nama` |

Analogi: PyPI adalah toko, pip adalah kurir yang mengambil barang dari toko lalu memasangnya di komputer.

## Mencari Package di PyPI

1. Buka <https://pypi.org>.
2. Ketik nama package di kolom pencarian.
3. Buka halaman package, lalu periksa:

| Bagian halaman | Isi |
| --- | --- |
| Nama dan versi | Versi terbaru yang tersedia |
| Deskripsi | Kegunaan package |
| Project links | Dokumentasi, source code (GitHub), changelog |
| Versi rilis | Riwayat versi dan tanggal rilis |
| File | Paket `.whl` (wheel) dan `.tar.gz` (source) |
| Requires | Dependensi package |
| Lisensi | Aturan pemakaian |

Periksa juga jumlah unduhan dan tanggal rilis terakhir. Package yang lama tidak dirilis ulang bisa saja sudah tidak dirawat.

## Memasang dari PyPI

```bash
# pasang versi terbaru
python3 -m pip install requests

# pasang versi tertentu
python3 -m pip install requests==2.32.0

# pasang versi minimal
python3 -m pip install "requests>=2.30"

# pasang di dalam rentang
python3 -m pip install "requests>=2.30,<3"

# upgrade ke versi terbaru
python3 -m pip install --upgrade requests
```

Saat `pip install nama` dijalankan, pip:

1. Mencari package di PyPI.
2. Mengunduh file `.whl` (atau source `.tar.gz`).
3. Memasang package beserta dependensinya.
4. Mencatat nama dan versi agar bisa dilacak.

## Versi Package

PyPI memakai **Semantic Versioning** (SemVer): `MAJOR.MINOR.PATCH`.

| Bagian | Arti | Contoh perubahan |
| --- | --- | --- |
| `MAJOR` | Perubahan besar, bisa merusak kode lama | `1.4.0` → `2.0.0` |
| `MINOR` | Fitur baru, tetap kompatibel | `1.4.0` → `1.5.0` |
| `PATCH` | Perbaikan bug | `1.4.0` → `1.4.1` |

Menulis `requests==2.32.0` mengunci versi persis. Menulis `requests>=2.30,<3` mengizinkan versi 2.x saja dan menolak 3.x yang mungkin merusak kode.

## Wheel dan Source Distribution

| Jenis file | Akhiran | Isi |
| --- | --- | --- |
| Wheel | `.whl` | Paket siap pasang, tidak perlu kompilasi |
| Source distribution (*sdist*) | `.tar.gz` | Kode sumber, kadang perlu kompilasi saat dipasang |

Bila tersedia, pip memilih wheel karena lebih cepat. Source dipakai jika wheel untuk sistemmu tidak ada.

## Mengunggah Package ke PyPI

Siapa saja bisa mempublikasikan package ke PyPI. Langkah garis besarnya:

1. Siapkan `pyproject.toml` berisi nama, versi, deskripsi, dan dependensi.
2. Buat akun di PyPI dan aktifkan 2FA.
3. Buat token API di PyPI.
4. Build package:

   ```bash
   python3 -m pip install build twine
   python3 -m build
   ```

5. Uji di TestPyPI dulu (<https://test.pypi.org>).
6. Unggah ke PyPI:

   ```bash
   python3 -m twine upload dist/*
   ```

7. Pasang dari PyPI untuk memastikan: `python3 -m pip install nama-package`.

Aturan penting saat memilih nama:

* Nama package di PyPI harus unik secara global, tidak peka huruf besar-kecil.
* Jangan memakai nama yang mirip package populer.
* Untuk nama yang sudah dipakai, pilih nama lain.

## Merilis Versi Baru

1. Perbarui nomor versi di `pyproject.toml`.
2. Build ulang.
3. Unggah versi baru.

Versi yang sudah diunggah **tidak bisa ditimpa** di PyPI. Untuk memperbaiki, unggah versi baru (misal `1.0.1`).

## Keamanan Saat Memakai PyPI

PyPI adalah gudang publik. Tidak semua package aman.

| Risiko | Penjelasan | Cara menghindari |
| --- | --- | --- |
| Typosquatting | Nama mirip package populer, isinya berbahaya | Periksa ejaan nama sebelum memasang |
| Supply chain | Package terpercaya diretas, versi baru disisipi kode berbahaya | Kunci versi di `requirements.txt` atau lock file |
| Package tidak dirawat | Tidak ada pembaruan, celah keamanan dibiarkan | Cek tanggal rilis dan issue |
| Dependensi berlebihan | Package kecil menarik banyak dependensi | Periksa daftar `Requires` |

Tip aman:

* Pasang package yang populer dan punya tautan source code jelas.
* Kunci versi di proyek nyata.
* Jalankan `pip audit` untuk memeriksa celah keamanan yang diketahui.
* Jangan asal `pip install` package yang direkomendasikan orang asing.

## TestPyPI

**TestPyPI** adalah salinan uji PyPI di <https://test.pypi.org>. Dipakai untuk mencoba unggah package tanpa mengotori PyPI asli.

```bash
# unggah ke TestPyPI
python3 -m twine upload --repository testpypi dist/*

# pasang dari TestPyPI
python3 -m pip install --index-url https://test.pypi.org/simple/ nama-package
```

Package di TestPyPI kadang dihapus, jadi jangan dijadikan sumber dependensi utama.

## Alternatif PyPI

| Gudang | Kegunaan |
| --- | --- |
| PyPI | Gudang publik utama |
| TestPyPI | Uji coba unggah package |
| Gudang privat perusahaan | Package internal, tidak untuk publik |
| GitHub releases | Unduh langsung file `.whl` atau source |

## Alur Kerja Sehari-hari

1. Cari package di <https://pypi.org>.
2. Buat dan aktifkan venv proyek.
3. Pasang dengan `python3 -m pip install nama`.
4. Catat dengan `python3 -m pip freeze > requirements.txt`.
5. Di komputer lain, pasang ulang dengan `python3 -m pip install -r requirements.txt`.

## Kesalahan yang Sering Terjadi

* **Salah ketik nama package** → package lain yang mirip terpasang. Selalu periksa nama dan penulis.
* **Mengira PyPI sama dengan pip** → PyPI gudangnya, pip alat pemasangnya.
* **Mencoba menimpa versi yang sudah dirilis** → PyPI menolak unggahan versi sama. Naikkan nomornya.
* **Mengunggah langsung ke PyPI tanpa uji** → package rusak terlanjur publik. Coba di TestPyPI dulu.
* **Tidak mengunci versi** → proyek bisa tiba-tiba error setelah dependency merilis versi terbaru.
* **Memasang package tanpa venv** → versi bercampur dengan Python sistem.
* **Mengira package populer pasti aman** → package bisa terkena supply chain attack. Kunci versi dan periksa sebelum upgrade.
* **Mengira nama package di PyPI bisa dihapus lalu dipakai orang lain** → nama yang pernah dipakai bisa diambil alih. Pilih nama yang jelas.

Contoh paket minimal ada di [example/01PyPI/](./example/01PyPI/).

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
