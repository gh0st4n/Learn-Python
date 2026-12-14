# Comments

**Komentar** adalah teks di dalam kode yang diabaikan Python. Komentar dipakai untuk menjelaskan **mengapa** kode ditulis begitu, bukan mengulang **apa** yang sudah jelas dari kodenya.

**Docstring** adalah string khusus di awal fungsi, kelas, atau modul. Docstring menjadi dokumentasi yang bisa dibaca lewat `help()` dan `__doc__`.

Contoh lengkap yang bisa langsung dijalankan ada di [15comments.py](./15comments.py).

## Komentar Satu Baris

Komentar dimulai dengan tanda pagar `#`. Semua teks setelahnya diabaikan.

```python
# Komentar dimulai dengan tanda pagar.
print("baris ini tercetak")  # komentar di sini tidak mengubah output
```

Tanda `#` di dalam string **bukan** komentar.

```python
panjang = len("# bukan komentar")   # 16
```

## Komentar Inline

Komentar di ujung baris kode. Beri dua spasi sebelum `#` agar mudah dibaca.

```python
sisi = 4        # satuan: cm
harga = 50000   # rupiah
pajak = 0.11    # PPN 11%
```

Pakai komentar inline hanya untuk hal singkat. Jika penjelasannya panjang, taruh di baris sendiri di atas kode.

## Komentar Blok

Python tidak punya komentar blok khusus. Tulis beberapa baris `#`.

```python
# Alur perhitungan di bawah:
# 1. ambil harga dasar
# 2. kurangi diskon
# 3. tambahkan pajak
harga_dasar = 100000
harga_akhir = harga_dasar * 0.9 * 1.11
```

## Menonaktifkan Kode

Tambahkan `#` untuk mematikan baris sementara.

```python
nilai = 10
# nilai = 20        # versi lama, disimpan sementara
```

Jangan biarkan kode mati terlalu lama. Git sudah menyimpan riwayat, jadi kode lama bisa dihapus.

## String Tiga Kutip Bukan Komentar

```python
"""
Teks ini string biasa, bukan komentar.
Python tetap membuat string ini, lalu membuangnya.
"""
```

Ini berjalan tanpa error, tetapi boros dan menyesatkan. Untuk komentar, pakai `#`. String tiga kutip hanya untuk **docstring**.

## Docstring Fungsi

Docstring adalah string pertama di dalam `def`. Tulis dengan tiga kutip ganda.

```python
def hitung_diskon(harga, persen):
    """Hitung harga setelah diskon.

    Parameter:
        harga (int | float): harga awal.
        persen (int | float): besar diskon dalam persen.

    Return:
        float: harga setelah diskon.
    """
    return harga * (1 - persen / 100)
```

Docstring satu baris cukup untuk fungsi sederhana.

```python
def kuadrat(n):
    """Kembalikan n pangkat dua."""
    return n * n
```

Aturan penulisan:

* Baris pertama: ringkasan satu kalimat, diakhiri titik.
* Baris kedua: kosong.
* Lalu detail parameter dan return.
* Gunakan kata perintah: "Kembalikan", bukan "Mengembalikan".

## Docstring Kelas dan Modul

Docstring modul ditulis di baris paling atas file. Docstring kelas ditulis di bawah `class`.

```python
"""Modul contoh untuk latihan komentar."""


class Rekening:
    """Rekening bank sederhana.

    Atribut:
        pemilik (str): nama pemilik rekening.
        saldo (int): saldo saat ini.
    """

    def __init__(self, pemilik, saldo=0):
        """Buat rekening baru dengan saldo awal."""
        self.pemilik = pemilik
        self.saldo = saldo
```

## Membaca Docstring

| Cara | Hasil |
| --- | --- |
| `fungsi.__doc__` | docstring mentah, termasuk indentasi |
| `help(fungsi)` | docstring yang sudah dirapikan |
| `inspect.getdoc(fungsi)` | docstring bersih sebagai string |
| `inspect.getcomments(fungsi)` | komentar `#` tepat di atas `def` |

```python
print(kuadrat.__doc__)          # Kembalikan n pangkat dua.
help(kuadrat)
```

`help()` juga menampilkan tanda tangan fungsi.

## Gaya Docstring

Tiga gaya yang umum. Pilih satu dan pakai konsisten.

### Google style

```python
def luas(panjang, lebar):
    """Hitung luas persegi panjang.

    Args:
        panjang (float): panjang bidang.
        lebar (float): lebar bidang.

    Returns:
        float: hasil panjang x lebar.
    """
```

### NumPy style

```python
def luas(panjang, lebar):
    """Hitung luas persegi panjang.

    Parameters
    ----------
    panjang : float
        Panjang bidang.
    lebar : float
        Lebar bidang.

    Returns
    -------
    float
        Hasil panjang x lebar.
    """
```

### reStructuredText (Sphinx)

```python
def luas(panjang, lebar):
    """Hitung luas persegi panjang.

    :param panjang: panjang bidang.
    :param lebar: lebar bidang.
    :return: hasil panjang x lebar.
    """
```

## Komentar yang Baik dan Buruk

```python
# Buruk: mengulang kode.
x = 5  # set x menjadi 5

# Baik: menjelaskan alasan.
y = 5 * 60  # ubah menit ke detik
```

Komentar yang berbahaya adalah komentar yang **salah**, karena sudah tidak sesuai kode.

```python
# hapus data lama
data = [1, 2, 3] * 2      # komentar bohong: ini menggandakan data
```

Jika kode berubah, perbarui komentarnya atau hapus.

## Penanda TODO, FIXME, NOTE

Penanda memudahkan pencarian pekerjaan yang belum selesai.

```python
def kirim_email(alamat):
    # TODO: tambahkan validasi format email
    # FIXME: belum menangani alamat kosong
    # NOTE: fungsi ini masih tiruan
    return f"email dikirim ke {alamat}"
```

| Penanda | Arti |
| --- | --- |
| `TODO` | pekerjaan yang belum dikerjakan |
| `FIXME` | kode yang salah dan harus diperbaiki |
| `NOTE` | catatan penting untuk pembaca |
| `HACK` | solusi sementara |

Cari semuanya dengan:

```bash
grep -rn "TODO" src/
```

## Komentar vs Type Hint

Cara lama menulis tipe data di komentar:

```python
def tambah(a, b):
    # type: (int, int) -> int
    return a + b
```

Cara sekarang memakai type hint:

```python
def tambah(a: int, b: int) -> int:
    return a + b
```

Pakai type hint, bukan komentar, untuk informasi tipe.

## Komentar Khusus di Awal File

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
```

| Baris | Fungsi |
| --- | --- |
| `#!/usr/bin/env python3` | *shebang*, untuk skrip yang dijalankan langsung di Linux/macOS |
| `# -*- coding: utf-8 -*-` | encoding file, walau Python 3 sudah UTF-8 secara default |

Shebang tidak perlu jika file dijalankan dengan `python3 namafile.py`.

## Panduan Praktis

1. Tulis kode yang jelas dulu. Komentar adalah tambahan, bukan pengganti nama variabel yang baik.
2. Jelaskan **mengapa**, bukan **apa**.
3. Jangan mengomentari hal yang sudah jelas.
4. Tulis docstring untuk semua fungsi, kelas, dan modul publik.
5. Pakai bahasa yang sama dengan tim.
6. Perbarui komentar saat kode berubah.
7. Jangan pakai string tiga kutip sebagai komentar.

## Kesalahan yang Sering Terjadi

* **String tiga kutip dianggap komentar** → Python tetap membuat string itu. Pakai `#`.
* **Komentar mengulang kode** → tidak menambah informasi.
* **Komentar usang** → lebih buruk daripada tidak ada komentar.
* **Docstring di bawah kode** → harus jadi pernyataan pertama di dalam fungsi, kalau tidak `__doc__` bernilai `None`.
* **Docstring bukan string** → `"""..."""` yang tertimpa variabel tidak dihitung sebagai docstring.
* **Kode mati dibiarkan** → membingungkan pembaca. Hapus dan andalkan Git.
* **Komentar inline terlalu panjang** → pindahkan ke baris sendiri di atas kode.
* **Tipe data ditulis di komentar** → pakai type hint.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
