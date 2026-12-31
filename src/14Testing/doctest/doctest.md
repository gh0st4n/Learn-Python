# doctest

**doctest** adalah modul bawaan Python untuk menguji contoh kode yang ditulis di dalam **docstring**. Contoh ditulis seperti sesi interaktif Python: baris prompt `>>>` diikuti output yang diharapkan.

doctest membaca docstring, menjalankan contoh, lalu membandingkan output-nya. Jika cocok, test lulus; jika beda, doctest melaporkan kegagalan beserta baris dan isi yang diharapkan.

Contoh penggunaan ada di folder [example/](./example). Daftar isi Testing ada di [00INDEX.md](../00INDEX.md).

## Kenapa doctest?

| Tanpa doctest | Dengan doctest |
| --- | --- |
| Docstring hanya catatan | Docstring juga test yang dijalankan |
| Contoh bisa usang | Contoh selalu teruji |
| Dokumentasi terpisah dari test | Dokumentasi dan test jadi satu |
| Harus menulis test terpisah | Test lahir dari contoh penggunaan |

doctest paling cocok untuk fungsi sederhana dan dokumentasi API. Untuk test rumit, pakai `unittest` atau `pytest`.

## Menulis Contoh di Docstring

Contoh ditulis di dalam tanda kutip tiga (`"""..."""`) dengan baris prompt `>>>` diawali indentasi. Baris berikutnya (tanpa `>>>`) adalah output yang diharapkan.

```python
def tambah(a, b):
    """
    Menjumlahkan dua angka.

    >>> tambah(2, 3)
    5
    >>> tambah(-1, 1)
    0
    """
    return a + b

import doctest
hasil = doctest.testmod()
print(hasil)
```

Aturan penting:
- Output harus persis sama, termasuk spasi dan tipe data.
- Hasil yang tidak ditampilkan (misalnya `None`) tidak boleh ditulis di baris output.
- Baris lanjutan prompt `...` dipakai untuk kode multiline.

## Contoh Multiline dan Kondisi

```python
def hitung_diskon(harga, persen):
    """
    Hitung harga setelah diskon.

    >>> hitung_diskon(100, 10)
    90
    >>> hitung_diskon(50, 0)
    50

    Contoh multiline:
    >>> for h in [100, 200]:
    ...     print(hitung_diskon(h, 10))
    90
    180
    """
    return harga - (harga * persen // 100)

import doctest
hasil = doctest.testmod()
print(hasil)
```

## Menjalankan doctest

### 1. Dari kode Python

```python
import doctest

def tambah(a, b):
    """
    >>> tambah(2, 3)
    5
    """
    return a + b

hasil = doctest.testmod()
print(hasil)
```

`testmod()` menguji modul saat ini (`__main__`). Hasilnya `TestResults(failed=0, attempted=1)`.

### 2. Dari modul lain

```python
import doctest
import importlib.util
import os
import tempfile

# Buat modul sementara yang berisi doctest
with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "kalkulator.py")
    with open(path, "w", encoding="utf-8") as f:
        f.write('''def tambah(a, b):\n    """\n    >>> tambah(2, 3)\n    5\n    """\n    return a + b\n''')

    spec = importlib.util.spec_from_file_location("kalkulator", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    hasil = doctest.testmod(mod)
    print(hasil)
```

`doctest.testmod(modul)` menguji modul yang diberikan. Ini berguna saat test dijalankan dari file lain, misalnya skrip runner.

### 3. Dari terminal

```bash
# uji satu modul
python3 -m doctest kalkulator.py -v

# uji file docstring terpisah (file .txt)
python3 -m doctest contoh.txt -v
```

Opsi `-v` menampilkan detail setiap test yang lulus dan gagal.

## doctest.testfile

`testfile()` menguji file teks yang berisi contoh interaktif. Ini berguna untuk dokumentasi di luar kode.

```python
import doctest
import os
import tempfile

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "contoh.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(">>> 2 + 3\n5\n>>> \"halo\".upper()\n'HALO'\n")

    hasil = doctest.testfile(path, module_relative=False)
    print(hasil)
```

Contoh isi `contoh.txt`:

```text
>>> 2 + 3
5
>>> "halo".upper()
'HALO'
>>> [x * 2 for x in range(3)]
[0, 2, 4]
```

## Opsi dan Direktif

doctest punya **direktif** yang ditulis di akhir baris output dengan `# doctest: ...`. Direktif mengubah cara perbandingan.

| Direktif | Fungsi |
| --- | --- |
| `# doctest: +ELLIPSIS` | Izinkan `...` sebagai wildcard |
| `# doctest: +NORMALIZE_WHITESPACE` | Abaikan perbedaan spasi |
| `# doctest: +IGNORE_EXCEPTION_DETAIL` | Abaikan detail exception |
| `# doctest: +SKIP` | Lewati contoh ini |
| `# doctest: +DONT_ACCEPT_BLANKLINE` | Jangan terima baris kosong sebagai output |

### +ELLIPSIS

```python
def ambil_id():
    """
    >>> ambil_id()  # doctest: +ELLIPSIS
    'id-...'
    """
    return "id-12345-abc"

import doctest
hasil = doctest.testmod()
print(hasil)
```

### +NORMALIZE_WHITESPACE

```python
def daftar():
    """
    >>> daftar()  # doctest: +NORMALIZE_WHITESPACE
    [1, 2, 3]
    """
    return [1, 2, 3]

import doctest
hasil = doctest.testmod()
print(hasil)
```

### +IGNORE_EXCEPTION_DETAIL

```python
def bagi(a, b):
    """
    >>> bagi(1, 0)  # doctest: +IGNORE_EXCEPTION_DETAIL
    Traceback (most recent call last):
    ...
    ZeroDivisionError: division by zero
    """
    return a / b

import doctest
hasil = doctest.testmod()
print(hasil)
```

### +SKIP

```python
def fungsi_lambat():
    """
    >>> fungsi_lambat()  # doctest: +SKIP
    42
    """
    import time
    time.sleep(10)
    return 42

import doctest
hasil = doctest.testmod()
print(hasil)
```

## Opsi Global

Opsi bisa diberikan ke `testmod()` atau `testfile()`:

```python
import doctest

def tambah(a, b):
    """
    >>> tambah(2, 3)
    5
    """
    return a + b

hasil = doctest.testmod(verbose=False)
print(hasil)
```

Opsi yang sering dipakai:

| Opsi | Arti |
| --- | --- |
| `verbose=True` | Tampilkan detail setiap test |
| `optionflags=doctest.ELLIPSIS` | Aktifkan ELLIPSIS global |
| `report=True` | Cetak ringkasan di akhir |

## doctest vs. unittest dan pytest

| Aspek | doctest | unittest / pytest |
| --- | --- | --- |
| Lokasi test | Di docstring | Di file terpisah |
| Contoh penggunaan | Ya, langsung di doc | Tidak |
| Test rumit | Sulit | Mudah |
| Fixture / setup | Tidak ada | Ada |
| Parametrize | Tidak ada | Ada (pytest) |
| Cocok untuk | Dokumentasi, fungsi sederhana | Logika bisnis, integrasi |

doctest dan unittest/pytest bisa dipakai bersama: doctest untuk dokumentasi, unittest/pytest untuk test detail.

## Menjalankan doctest di unittest

doctest bisa diintegrasikan ke `unittest` dengan `DocTestSuite`:

```python
import doctest
import unittest

def tambah(a, b):
    """
    >>> tambah(2, 3)
    5
    """
    return a + b

suite = doctest.DocTestSuite(__name__)
runner = unittest.TextTestRunner(verbosity=0)
runner.run(suite)
```

## Kesalahan yang Sering Terjadi

* **Output tidak persis sama** → spasi tambahan atau tipe data berbeda menyebabkan gagal. Pakai `+NORMALIZE_WHITESPACE` atau `+ELLIPSIS`.
* **Lupa menulis output** → jika fungsi mengembalikan nilai dan tidak ditulis, doctest mengira output yang diharapkan kosong.
* **Menulis `None` sebagai output** → fungsi yang mengembalikan `None` tidak mencetak apa-apa; jangan tulis `None` kecuali fungsi benar-benar mencetaknya.
* **Memakai `print` di contoh tapi mengharapkan nilai balik** → `print()` menghasilkan output teks, bukan nilai balik.
* **Prompt `>>>` tidak diindentasi** → doctest tidak mengenali contoh.
* **Output multiline tanpa `...`** → kode lanjutan harus pakai `...`.
* **Menguji hal acak atau waktu** → output berubah setiap kali. Pakai `+ELLIPSIS` atau `+SKIP`.
* **Tidak menjalankan doctest di CI** → contoh bisa usang. Jalankan `python -m doctest` di pipeline.
* **Mencampur doctest dengan test rumit** → doctest sulit dibaca jika terlalu panjang. Pecah ke unittest/pytest.
* **Lupa `import doctest`** → `testmod()` tidak tersedia.

## Ringkasan

| Fungsi / Perintah | Kegunaan |
| --- | --- |
| `doctest.testmod()` | Uji modul saat ini |
| `doctest.testmod(modul)` | Uji modul tertentu |
| `doctest.testfile("x.txt")` | Uji file teks |
| `python -m doctest file.py -v` | Uji dari terminal |
| `# doctest: +ELLIPSIS` | Wildcard `...` |
| `# doctest: +NORMALIZE_WHITESPACE` | Abaikan spasi |
| `# doctest: +SKIP` | Lewati contoh |
| `doctest.DocTestSuite` | Integrasikan ke unittest |

doctest membuat dokumentasi tetap hidup: contoh yang ditulis di docstring selalu diuji, sehingga pengguna mendapat contoh yang benar-benar bekerja.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
