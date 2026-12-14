# Daftar Project — Basic Python

Dokumen ini berisi daftar latihan project untuk kamu yang sudah menyelesaikan 16 modul di `src/00Basic`.

Semua project di sini **hanya memakai materi 00–16**:

| Modul | Materi yang dipakai |
| --- | --- |
| 01 | sintaks, `print`, `input` |
| 02 | variabel, penamaan, f-string |
| 03 | operator aritmetika, perbandingan, logika |
| 05 | string, `split`, `join`, `strip`, `upper`, `lower`, `replace` |
| 06 | `if`/`elif`/`else`, `match`/`case` |
| 07 | `for`, `while`, `range`, `break`, `continue` |
| 08 | list, indeks, slicing, `append`, `sort` |
| 09 | tuple, unpacking |
| 10 | set, `in`, operasi himpunan |
| 11 | dict, `get`, `items`, dict bersarang |
| 12 | `int()`, `float()`, `str()`, `bool()` |
| 13 | fungsi, parameter, `return`, `*args`, lambda |
| 14 | `try`/`except`, `raise`, exception sendiri |
| 15 | komentar dan docstring |
| 16 | type annotation |

Belum perlu: OOP lanjutan, file, database, modul pihak ketiga.

## Aturan Pengerjaan

1. Satu project = satu folder di `src/00Basic/Project/`.
2. Nama folder memakai nomor dan huruf kecil: `01_kalkulator/`.
3. File utama bernama `main.py` dan bisa dijalankan dengan:

   ```bash
   python3 src/00Basic/Project/01_kalkulator/main.py
   ```

4. Semua input dibaca dengan `input()`, semua hasil dicetak dengan `print()`.
5. Input pengguna harus divalidasi. Program tidak boleh berhenti karena `ValueError`.
6. Setiap fungsi wajib punya docstring singkat.
7. Program harus lulus `python3 main.py` tanpa error untuk input normal.

## Tingkat Kesulitan

| Simbol | Arti | Perkiraan waktu |
| --- | --- | --- |
| ⭐ | mudah | 30–60 menit |
| ⭐⭐ | sedang | 1–3 jam |
| ⭐⭐⭐ | tantangan | 3–6 jam |

---

## 01. Kalkulator CLI ⭐

**Folder:** `01_kalkulator/`

**Materi:** fungsi, `if`/`elif`, operator, exception, type annotation.

**Fitur wajib:**

* Menu: tambah, kurang, kali, bagi, pangkat, akar.
* Minta dua angka, lalu tampilkan hasil.
* Tolak pembagian dengan nol memakai `try`/`except`.
* Program berulang sampai pengguna memilih keluar.

**Tantangan:**

* Buat fungsi `hitung(a: float, b: float, op: str) -> float`.
* Tangani input bukan angka.
* Cetak hasil dengan dua angka di belakang koma.

**Contoh output:**

```text
Pilih operasi: 1) +  2) -  3) *  4) /  0) keluar
> 1
Angka pertama: 12
Angka kedua: 5
Hasil: 17.00
```

---

## 02. Konversi Satuan ⭐

**Folder:** `02_konversi/`

**Materi:** dict, fungsi, typecasting, `match`/`case`.

**Fitur wajib:**

* Konversi suhu: Celsius, Fahrenheit, Kelvin.
* Konversi panjang: meter, kilometer, sentimeter.
* Pilih jenis konversi lewat menu.
* Tampilkan rumus yang dipakai.

**Tantangan:**

* Simpan faktor konversi di dalam dict, bukan di banyak `if`.
* Tolak suhu di bawah nol mutlak.
* Tambahkan konversi berat.

**Contoh output:**

```text
Jenis: 1) suhu  2) panjang
> 1
Dari (C/F/K): C
Ke (C/F/K): F
Nilai: 30
30 C = 86.00 F
```

---

## 03. Program Nilai Siswa ⭐

**Folder:** `03_nilai_siswa/`

**Materi:** list, dict, fungsi, loop, `sum`, `max`, `min`.

**Fitur wajib:**

* Input beberapa nilai (0–100) sampai pengguna mengetik `selesai`.
* Hitung rata-rata, nilai tertinggi, dan nilai terendah.
* Tentukan grade A/B/C/D/E.
* Tolak nilai di luar 0–100.

**Tantangan:**

* Buat fungsi `rata_rata(nilai: list[float]) -> float`.
* Tampilkan nilai yang di bawah rata-rata.
* Urutkan nilai dari besar ke kecil.

**Contoh output:**

```text
Nilai (0-100, 'selesai' untuk berhenti): 80
Nilai (0-100, 'selesai' untuk berhenti): 95
Nilai (0-100, 'selesai' untuk berhenti): 70
Nilai (0-100, 'selesai' untuk berhenti): selesai

Rata-rata : 81.67
Tertinggi : 95
Terendah  : 70
Grade     : B (Baik)
```

---

## 04. Analisis Teks ⭐⭐

**Folder:** `04_analisis_teks/`

**Materi:** string, list, dict, set, loop, fungsi.

**Fitur wajib:**

* Minta satu paragraf dari pengguna.
* Hitung jumlah karakter, kata, dan kalimat.
* Hitung frekuensi setiap kata.
* Tampilkan 5 kata yang paling sering.
* Tampilkan huruf vokal yang dipakai (pakai set).

**Tantangan:**

* Abaikan tanda baca dan huruf besar/kecil.
* Hitung rata-rata panjang kata.
* Tampilkan kata yang hanya muncul sekali.

**Contoh output:**

```text
Teks: Python itu mudah. Python itu cepat.

Karakter : 32
Kata     : 5
Kalimat  : 2
Vokal    : {'a', 'e', 'i', 'o', 'u'}

Kata terbanyak:
  python : 2
  itu    : 2
  mudah  : 1
  cepat  : 1
```

---

## 05. To-Do List ⭐⭐

**Folder:** `05_todo_list/`

**Materi:** list, dict, fungsi, loop menu, exception.

**Fitur wajib:**

* Menu: tambah, lihat, tandai selesai, hapus, keluar.
* Setiap tugas punya id, judul, dan status selesai.
* Simpan semua tugas di satu list berisi dict.
* Tampilkan daftar dengan nomor urut.

**Tantangan:**

* Tolak id yang tidak ada dengan pesan jelas.
* Tampilkan berapa tugas yang belum selesai.
* Urutkan tugas yang belum selesai lebih dulu.

**Contoh output:**

```text
1) Tambah  2) Lihat  3) Selesai  4) Hapus  0) Keluar
> 1
Judul tugas: Belajar dict
Tugas ditambahkan dengan id 1.

> 3
Id tugas: 1
Tugas "Belajar dict" selesai.
```

---

## 06. Manajemen Kontak ⭐⭐

**Folder:** `06_kontak/`

**Materi:** dict bersarang, `dict.get`, loop, fungsi, validasi.

**Fitur wajib:**

* Data kontak disimpan dalam `dict[str, dict[str, str]]`.
* Fitur: tambah, cari, ubah, hapus, tampilkan semua.
* Cari berdasarkan nama sebagian (case-insensitive).
* Tolak nama yang sudah ada saat menambah.

**Tantangan:**

* Validasi nomor telepon hanya berisi angka, panjang 10–13.
* Tampilkan kontak urut abjad.
* Buat fungsi terpisah untuk setiap menu.

**Contoh output:**

```text
Cari nama: and
andi  | 081234567890 | andi@mail.com
```

---

## 07. Gunting Batu Kertas ⭐⭐

**Folder:** `07_gunting_batu_kertas/`

**Materi:** `while`, `if`, dict, fungsi, `random` (modul tambahan).

**Fitur wajib:**

* Pengguna memilih gunting, batu, atau kertas.
* Komputer memilih acak.
* Tentukan pemenang setiap ronde.
* Simpan skor kedua pihak.
* Main sampai ada yang menang 3 ronde.

**Tantangan:**

* Buat fungsi `pemenang(pemain: str, komputer: str) -> str`.
* Simpan aturan menang dalam dict agar tidak banyak `if`.
* Tampilkan rekap akhir pertandingan.

**Contoh output:**

```text
Pilih (gunting/batu/kertas): batu
Komputer: gunting
Kamu menang ronde ini!
Skor: kamu 1 - 0 komputer
```

---

## 08. Tebak Angka ⭐⭐

**Folder:** `08_tebak_angka/`

**Materi:** `random`, `while`, `if`, exception, validasi input.

**Fitur wajib:**

* Komputer memilih angka 1–100.
* Pengguna menebak, program menjawab "terlalu besar" atau "terlalu kecil".
* Hitung jumlah percobaan.
* Batasi 7 percobaan.

**Tantangan:**

* Tolak input bukan angka tanpa keluar dari program.
* Beri petunjuk "hampir benar" jika selisih ≤ 5.
* Tampilkan rekor percobaan terbaik dalam satu sesi.

**Contoh output:**

```text
Percobaan 1/7 - tebakanmu: 50
Terlalu kecil.
Percobaan 2/7 - tebakanmu: 75
Terlalu besar.
```

---

## 09. Buku Kas Harian ⭐⭐

**Folder:** `09_buku_kas/`

**Materi:** list of dict, loop, fungsi, `sum`, format angka.

**Fitur wajib:**

* Catat pemasukan dan pengeluaran.
* Setiap catatan: tanggal, keterangan, jenis, jumlah.
* Hitung total pemasukan, pengeluaran, dan saldo.
* Tampilkan semua catatan dalam tabel sederhana.

**Tantangan:**

* Tolak jumlah negatif atau nol.
* Kelompokkan total per jenis dengan dict.
* Tampilkan 3 pengeluaran terbesar.

**Contoh output:**

```text
Tanggal     Keterangan        Jenis        Jumlah
2026-12-01  Gaji              masuk      5000000
2026-12-02  Makan             keluar      35000

Pemasukan  : 5000000
Pengeluaran:    35000
Saldo      : 4965000
```

---

## 10. Kuis Pilihan Ganda ⭐⭐

**Folder:** `10_kuis/`

**Materi:** list of dict, loop, `enumerate`, fungsi, skor.

**Fitur wajib:**

* Minimal 5 soal, tiap soal punya pertanyaan, 4 pilihan, dan kunci.
* Tampilkan soal satu per satu.
* Hitung jawaban benar.
* Tampilkan nilai akhir dan pembahasan singkat.

**Tantangan:**

* Acak urutan soal dengan `random.shuffle`.
* Tolak jawaban selain `a`, `b`, `c`, `d`.
* Simpan jawaban salah untuk ditampilkan di akhir.

**Contoh output:**

```text
Soal 1/5: Ibukota Indonesia?
  a) Bandung
  b) Jakarta
  c) Surabaya
  d) Medan
Jawaban: b
Benar!

Nilai akhir: 80 (4/5 benar)
```

---

## 11. Validasi Form Pendaftaran ⭐⭐

**Folder:** `11_validasi_form/`

**Materi:** string, fungsi, exception, `raise`, docstring.

**Fitur wajib:**

* Minta nama, email, umur, dan password.
* Validasi nama minimal 3 huruf.
* Validasi email mengandung `@` dan `.`.
* Validasi umur 17–100.
* Validasi password minimal 8 karakter, ada angka dan huruf besar.
* Kumpulkan **semua** kesalahan, bukan berhenti di yang pertama.

**Tantangan:**

* Buat exception sendiri: `ValidasiError`.
* Buat satu fungsi per aturan validasi.
* Kembalikan hasil sebagai dict berisi status dan daftar error.

**Contoh output:**

```text
Nama: Al
Email: andi
Umur: 15
Password: abc

Pendaftaran gagal:
- nama minimal 3 huruf
- email tidak valid
- umur minimal 17
- password minimal 8 karakter
```

---

## 12. Pencarian dan Pengurutan Data ⭐⭐

**Folder:** `12_cari_urut/`

**Materi:** list, tuple, `sorted` dengan `key=lambda`, set, fungsi.

**Fitur wajib:**

* Data awal berisi tuple `(nama, umur, kota)`.
* Urutkan berdasarkan nama, umur, atau kota lewat menu.
* Cari berdasarkan nama.
* Tampilkan daftar kota unik dengan set.

**Tantangan:**

* Urutkan naik dan turun.
* Cari nama sebagian tanpa membedakan huruf besar/kecil.
* Tampilkan jumlah orang per kota memakai dict.

**Contoh output:**

```text
Urut berdasarkan: 1) nama  2) umur  3) kota
> 2

Budi   | 19 | Bandung
Andi   | 22 | Jakarta
Citra  | 25 | Surabaya

Kota unik: {'Bandung', 'Jakarta', 'Surabaya'}
```

---

## 13. Rekap Penjualan ⭐⭐⭐

**Folder:** `13_rekap_penjualan/`

**Materi:** dict bersarang, list, loop, fungsi, type annotation.

**Fitur wajib:**

* Data: daftar transaksi (`produk`, `jumlah`, `harga`).
* Hitung total pendapatan.
* Hitung total per produk.
* Tampilkan produk terlaris.
* Tampilkan urutan produk berdasarkan pendapatan.

**Tantangan:**

* Kelompokkan per hari jika tanggal ikut dicatat.
* Hitung rata-rata nilai transaksi.
* Tolak transaksi dengan jumlah atau harga negatif.
* Tulis anotasi tipe lengkap untuk semua fungsi.

**Contoh output:**

```text
Produk   Terjual   Pendapatan
Kopi     12        240000
Teh      8         96000

Total pendapatan : 336000
Produk terlaris  : Kopi
```

---

## 14. Sistem Login Sederhana ⭐⭐⭐

**Folder:** `14_login/`

**Materi:** dict, fungsi, exception, validasi, loop.

**Fitur wajib:**

* Data user disimpan di dict: `{username: {"password": ..., "role": ...}}`.
* Fitur: daftar, login, ganti password.
* Maksimal 3 kali percobaan login.
* Tampilkan menu berbeda untuk `admin` dan `user`.

**Tantangan:**

* Tolak username yang sudah dipakai.
* Kunci akun setelah 3 kali gagal.
* Jangan pernah menampilkan password di output.
* Simpan percobaan gagal di dict terpisah.

**Contoh output:**

```text
1) Daftar  2) Login  0) Keluar
> 2
Username: andi
Password: salah
Login gagal. Sisa percobaan: 2

> 2
Username: andi
Password: rahasia123
Selamat datang, andi (user)
```

> Catatan: ini hanya latihan logika. Untuk aplikasi nyata, password harus di-hash, dan itu di luar materi 00–16.

---

## 15. Inventaris Toko ⭐⭐⭐ (Project Akhir)

**Folder:** `15_inventaris/`

**Materi:** gabungan semua modul 00–16.

**Fitur wajib:**

* Data barang: `id`, `nama`, `kategori`, `harga`, `stok`.
* Menu: tambah, lihat, cari, ubah stok, hapus, laporan.
* Validasi semua input.
* Peringatan jika stok di bawah 5.
* Laporan: total nilai stok, jumlah barang per kategori, barang paling mahal.

**Tantangan:**

* Buat exception sendiri untuk id yang tidak ada.
* Buat satu fungsi untuk setiap perintah menu.
* Semua fungsi memakai docstring dan type annotation.
* Tampilkan tabel rapi dengan `ljust` atau f-string.
* Hitung total nilai stok dengan `sum` dan generator sederhana.

**Contoh output:**

```text
=== INVENTARIS TOKO ===
1) Tambah  2) Lihat  3) Cari  4) Ubah stok  5) Hapus  6) Laporan  0) Keluar
> 2

ID   Nama          Kategori    Harga      Stok
1    Kopi Arabika  Minuman     85000      12
2    Gula 1kg      Bahan       15000      3  (stok rendah)

Total nilai stok: 1065000
```

---

## Urutan Pengerjaan yang Disarankan

| Tahap | Project | Fokus |
| --- | --- | --- |
| 1 | 01, 02 | fungsi dan percabangan |
| 2 | 03, 04 | list, dict, string |
| 3 | 05, 06, 12 | struktur data dan menu |
| 4 | 07, 08, 09, 10 | logika dan loop |
| 5 | 11, 13, 14 | validasi dan data bersarang |
| 6 | 15 | gabungan semuanya |

## Rubrik Penilaian Sendiri

| Aspek | Bobot | Cek |
| --- | --- | --- |
| Program jalan tanpa error | 30% | `python3 main.py` selesai normal |
| Input divalidasi | 20% | coba huruf, kosong, angka negatif |
| Fungsi terpisah dan rapi | 20% | tidak ada fungsi lebih dari 40 baris |
| Docstring dan komentar | 10% | setiap fungsi punya docstring |
| Type annotation | 10% | parameter dan `return` diberi tipe |
| Tampilan output | 10% | mudah dibaca, ada satuan |

## Checklist Sebelum Selesai

* [ ] Program berjalan tanpa traceback untuk input normal.
* [ ] Input salah ditolak dengan pesan jelas, program tidak berhenti.
* [ ] Menu punya pilihan keluar.
* [ ] Tidak ada kode yang diulang-ulang tanpa fungsi.
* [ ] Semua fungsi punya docstring.
* [ ] Nama variabel jelas, bukan `x`, `y`, `data1`.
* [ ] Sudah dicoba dengan data kosong dan data banyak.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
