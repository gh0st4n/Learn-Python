# Testing

**Testing** adalah proses memeriksa apakah kode bekerja sesuai harapan. Test dijalankan otomatis untuk menemukan bug, mencegah **regresi** (fitur lama rusak saat kode diubah), dan menjadi dokumentasi hidup tentang cara kode dipakai.

Di Python, alat bawaannya adalah `unittest` dan `doctest`. Alat paling populer di komunitas adalah `pytest`. Untuk menjalankan test di banyak versi Python, ada `tox`.

Materi ini bagian dari [Testing](./00INDEX.md). Daftar materi lain ada di [README.md](../../README.md).

## Kenapa Testing Penting?

| Tanpa test | Dengan test |
| --- | --- |
| Bug ketahuan setelah rilis | Bug ketahuan saat pengembangan |
| Takut mengubah kode | Berani refactor karena ada pengaman |
| Perbaikan manual berulang | Cek otomatis dalam hitungan detik |
| Aturan bisnis hanya di kepala | Aturan tertulis di test |

## Jenis Test

| Jenis | Menguji apa | Contoh |
| --- | --- | --- |
| **Unit test** | Satu fungsi atau class kecil | `hitung_diskon(100, 10) == 90` |
| **Integration test** | Beberapa komponen bersama | API + database |
| **End-to-end test** | Alur pengguna lengkap | Login → beli → bayar |
| **Regression test** | Bug lama tidak muncul lagi | Test untuk bug yang pernah terjadi |

Mulai dari unit test. Unit test paling cepat, paling murah, dan paling mudah dicari penyebabnya saat gagal.

## Pola Arrange–Act–Assert

Hampir semua test mengikuti tiga langkah:

```python
def hitung_diskon(harga, diskon_persen):
    return harga - (harga * diskon_persen // 100)

def test_hitung_diskon():
    # Arrange: siapkan data
    harga = 100
    diskon_persen = 10

    # Act: jalankan kode yang diuji
    hasil = hitung_diskon(harga, diskon_persen)

    # Assert: cek hasil
    assert hasil == 90

test_hitung_diskon()
print("test_hitung_diskon lulus")
```

Satu test sebaiknya menguji satu perilaku. Nama test menjelaskan apa yang diharapkan, misalnya `test_diskon_100_ribu_menjadi_90_ribu`.

## `assert` Dasar

```python
def bagi(a, b):
    if b == 0:
        raise ValueError("pembagi tidak boleh 0")
    return a / b

assert bagi(10, 2) == 5
assert bagi(-4, 2) == -2

try:
    bagi(1, 0)
except ValueError as e:
    print("error tertangkap:", e)

print("semua assert lulus")
```

`assert` memeriksa kondisi. Jika salah, Python menghentikan program dengan `AssertionError`. Untuk pesan yang jelas, tambahkan keterangan: `assert hasil == 90, f"harus 90, dapat {hasil}"`.

## `unittest` (Bawaan Python)

`unittest` sudah ada di Python tanpa instalasi. Test ditulis sebagai method di class turunan `unittest.TestCase`.

```python
import unittest

def kali(a, b):
    return a * b

class TestKali(unittest.TestCase):
    def test_positif(self):
        self.assertEqual(kali(2, 3), 6)

    def test_nol(self):
        self.assertEqual(kali(5, 0), 0)

    def test_tipe_salah(self):
        with self.assertRaises(TypeError):
            kali("a", "b")

if __name__ == "__main__":
    unittest.main(argv=[""], exit=False, verbosity=0)
```

Method assert yang sering dipakai:

| Method | Memeriksa |
| --- | --- |
| `assertEqual(a, b)` | `a == b` |
| `assertNotEqual(a, b)` | `a != b` |
| `assertTrue(x)` | `x` benar |
| `assertFalse(x)` | `x` salah |
| `assertIn(a, b)` | `a` ada di `b` |
| `assertIsNone(x)` | `x is None` |
| `assertRaises(Error)` | kode melempar error |

Menjalankan lewat terminal:

```bash
python3 -m unittest
python3 -m unittest test_math.py
python3 -m unittest -v
```

Konvensi nama: file `test_*.py`, class `Test...`, method `test_...`.

## `pytest` (Populer)

`pytest` adalah framework test paling populer. Test hanya berupa fungsi biasa dengan nama berawalan `test_` dan memakai `assert`. Instal dulu dengan `pip install pytest`.

Karena `pytest` adalah paket pihak ketiga, contoh di bawah memeriksa apakah paket itu terpasang:

```python
try:
    import pytest
except ImportError:
    print("pytest belum terpasang. Jalankan: pip install pytest")
else:
    def test_tambah():
        assert 2 + 2 == 4

    def test_string():
        assert "halo".upper() == "HALO"

    print("pytest siap. Simpan test di file test_*.py lalu jalankan: pytest")
```

Contoh isi file `test_kalkulator.py`:

```python
def tambah(a, b):
    return a + b

def test_tambah_positif():
    assert tambah(2, 3) == 5

def test_tambah_negatif():
    assert tambah(-1, -2) == -3
```

Menjalankan:

```bash
pip install pytest
pytest                    # cari dan jalankan semua test
pytest -q                 # output ringkas
pytest test_kalkulator.py # satu file
pytest -k "tambah"        # hanya test yang namanya cocok
pytest -x                 # berhenti di kegagalan pertama
pytest -v                 # detail per test
```

Contoh output saat gagal:

```text
FAILED test_kalkulator.py::test_tambah_negatif - assert -3 == 3
E       assert -3 == 3
```

`pytest` menunjukkan nilai yang dibandingkan, sehingga penyebab gagal mudah dicari.

### Fixture

**Fixture** menyiapkan data atau resource sebelum test dan membersihkannya setelah test. Di `pytest`, fixture adalah fungsi berdekorasi `@pytest.fixture` yang dipakai dengan menyebut namanya di parameter test.

```python
try:
    import pytest
except ImportError:
    print("pytest belum terpasang. Pelajari contoh ini setelah pip install pytest.")
else:
    # isi file conftest.py atau test_*.py
    @pytest.fixture
    def daftar_angka():
        return [1, 2, 3]

    def test_jumlah(daftar_angka):
        assert sum(daftar_angka) == 6

    def test_panjang(daftar_angka):
        assert len(daftar_angka) == 3

    print("contoh fixture siap dijalankan dengan pytest")
```

Untuk pembersihan setelah test, gunakan `yield` di dalam fixture; kode setelah `yield` dijalankan sebagai *teardown*.

### Parametrize

`@pytest.mark.parametrize` menjalankan test yang sama dengan banyak input.

```python
try:
    import pytest
except ImportError:
    print("pytest belum terpasang. Pelajari contoh ini setelah pip install pytest.")
else:
    @pytest.mark.parametrize("a, b, hasil", [
        (2, 3, 5),
        (-1, 1, 0),
        (0, 0, 0),
        (10, -5, 5),
    ])
    def test_tambah(a, b, hasil):
        assert a + b == hasil

    print("contoh parametrize siap dijalankan dengan pytest")
```

Satu fungsi test menghasilkan empat test terpisah, sehingga kegagalan menunjuk input mana yang salah.

### Konfigurasi `pyproject.toml`

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-q"
```

Dengan konfigurasi ini, `pytest` hanya mencari di folder `tests` dan memakai output ringkas.

## `doctest` (Bawaan Python)

`doctest` menguji contoh interaktif di dalam docstring. Contoh ditulis dengan prompt `>>>`, lalu diikuti output yang diharapkan.

```python
import doctest

def tambah(a, b):
    """
    Menjumlahkan dua angka.

    >>> tambah(2, 3)
    5
    >>> tambah(-1, 1)
    0
    """
    return a + b

hasil = doctest.testmod()
print(hasil)
```

Jika output contoh berbeda dari kenyataan, `doctest` melaporkan kegagalan beserta barisnya. `doctest` cocok untuk dokumentasi kecil dan fungsi sederhana.

Menjalankan lewat terminal:

```bash
python3 -m doctest modul.py -v
```

## `tox`: Uji di Banyak Versi Python

`tox` membuat lingkungan virtual terpisah untuk setiap konfigurasi Python, memasang paket, lalu menjalankan test. Ini berguna jika proyek harus mendukung beberapa versi Python.

Contoh file `tox.ini`:

```ini
[tox]
envlist = py310, py311, py312

[testenv]
deps = pytest
commands = pytest
```

Menjalankan:

```bash
pip install tox
tox
```

Setiap versi Python yang tercantum di `envlist` harus terpasang di komputer atau CI.

## Struktur Folder yang Umum

```text
proyek/
├── app/
│   ├── __init__.py
│   └── kalkulator.py
├── tests/
│   ├── __init__.py
│   └── test_kalkulator.py
└── pyproject.toml
```

Pisahkan kode aplikasi dan test. Folder `tests` mengikuti struktur folder aplikasi agar mudah dicari.

## Coverage: Seberapa Banyak Kode Teruji

Coverage mengukur persen baris kode yang dijalankan oleh test.

```bash
pip install pytest-cov
pytest --cov=app
```

Coverage tinggi bukan jaminan kode bebas bug, tetapi coverage rendah menandakan banyak kode belum diuji.

## Test yang Baik

| Sifat | Arti |
| --- | --- |
| **Cepat** | Unit test selesai dalam milidetik |
| **Terisolasi** | Tidak bergantung test lain atau urutan |
| **Deterministik** | Hasil sama setiap kali dijalankan |
| **Jelas penyebabnya** | Nama test dan assert menunjukkan apa yang salah |
| **Satu perilaku per test** | Mudah dibaca dan diperbaiki |
| **Tidak bergantung data asli** | Pakai data palsu atau fixture |

## Kesalahan yang Sering Terjadi

* **Tidak menulis test sama sekali** → perubahan kecil bisa merusak fitur lain tanpa ketahuan.
* **Test bergantung urutan** → lulus saat dijalankan semua, gagal saat dijalankan satu per satu. Setiap test harus siap sendiri.
* **Test bergantung waktu atau acak** → hasil berubah-ubah. Pakai `random.seed` atau data tetap.
* **Menguji terlalu banyak hal dalam satu test** → gagal satu, tidak jelas bagian mana yang salah.
* **Hanya menguji kasus normal** → lupakan input kosong, nol, negatif, dan error. Uji juga batasnya.
* **`assert` untuk kode produksi** → `assert` bisa dinonaktifkan dengan `python -O`. Untuk validasi produksi, pakai `if ...: raise ValueError(...)`.
* **Nama file test salah** → `pytest` hanya mencari `test_*.py` atau `*_test.py`. `unittest` mencari `test*.py`.
* **Lupa `if __name__ == "__main__":` pada skrip `unittest`** → `unittest.main()` bisa ikut berjalan saat file diimpor.
* **Mengandalkan database atau internet di unit test** → test lambat dan rapuh. Pakai data palsu atau mock.
* **Fixture `pytest` tidak di-`yield`** → resource tidak dibersihkan dan test lain terpengaruh.
* **Test langsung diubah agar lulus** → perbaiki kode, bukan test, kecuali test memang salah.
* **Tidak menjalankan test di CI** → test hanya dijalankan saat ingat. Otomatiskan di setiap push.

## Ringkasan

| Alat | Sifat | Kegunaan |
| --- | --- | --- |
| `assert` | Bawaan | Pemeriksaan sederhana |
| `unittest` | Bawaan | Framework test berbasis class |
| `doctest` | Bawaan | Menguji contoh di docstring |
| `pytest` | Pihak ketiga | Framework test populer, fixture, parametrize |
| `tox` | Pihak ketiga | Test di banyak versi Python |
| `pytest-cov` | Pihak ketiga | Laporan coverage |

Langkah awal yang baik: tulis fungsi kecil, buat test `assert`, lalu jalankan. Tambah kasus batas dan kasus error. Setelah terbiasa, lanjut ke `pytest`, fixture, dan otomatisasi di CI.

Contoh kode pendamping ada di [Testing.py](./Testing.py).

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
