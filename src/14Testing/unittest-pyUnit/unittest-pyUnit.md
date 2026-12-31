# unittest (PyUnit)

**unittest** adalah framework test bawaan Python, juga dikenal sebagai **PyUnit**. unittest terinspirasi dari JUnit (Java) dan memakai gaya berorientasi objek: test ditulis sebagai method di dalam class turunan `unittest.TestCase`.

Karena bawaan Python, unittest tidak perlu dipasang. unittest cocok untuk proyek yang ingin meminimalkan dependensi pihak ketiga.

Contoh penggunaan ada di folder [example/](./example). Daftar isi Testing ada di [00INDEX.md](../00INDEX.md).

## Kenapa unittest?

| Kelebihan | Kekurangan |
| --- | --- |
| Bawaan Python, tanpa instalasi | Lebih bertele-tele daripada pytest |
| Stabil dan terdokumentasi baik | Test dalam class, bukan fungsi bebas |
| Terintegrasi dengan `doctest` | Assertion memakai method, bukan `assert` biasa |
| Cocok untuk proyek tanpa dependensi ekstra | Fixture/setup kurang fleksibel |
| Dikenal luas di ekosistem Python | Parametrize manual |

unittest dan pytest bisa dipakai bersama: pytest bisa menjalankan test unittest.

## Struktur Dasar

```python
import unittest

def tambah(a, b):
    return a + b

class TestTambah(unittest.TestCase):
    def test_positif(self):
        self.assertEqual(tambah(2, 3), 5)

    def test_negatif(self):
        self.assertEqual(tambah(-1, -2), -3)

if __name__ == "__main__":
    unittest.main(argv=[""], exit=False, verbosity=0)
```

Aturan penamaan:
- Class test berawalan `Test` (misalnya `TestTambah`).
- Method test berawalan `test_` (misalnya `test_positif`).
- File test biasanya `test_*.py`.

## Menjalankan unittest

```bash
# jalankan semua test di folder saat ini
python3 -m unittest

# satu file
python3 -m unittest test_kalkulator.py

# satu class
python3 -m unittest test_kalkulator.TestTambah

# satu method
python3 -m unittest test_kalkulator.TestTambah.test_positif

# verbose
python3 -m unittest -v

# discover (cari test_*.py)
python3 -m unittest discover
python3 -m unittest discover -s tests -p "test_*.py"
```

## Method Assert yang Sering Dipakai

| Method | Memeriksa |
| --- | --- |
| `assertEqual(a, b)` | `a == b` |
| `assertNotEqual(a, b)` | `a != b` |
| `assertTrue(x)` | `x` benar |
| `assertFalse(x)` | `x` salah |
| `assertIs(a, b)` | `a is b` |
| `assertIsNone(x)` | `x is None` |
| `assertIn(a, b)` | `a` ada di `b` |
| `assertNotIn(a, b)` | `a` tidak ada di `b` |
| `assertIsInstance(a, b)` | `isinstance(a, b)` |
| `assertRaises(Error)` | kode melempar error |
| `assertAlmostEqual(a, b)` | hampir sama (float) |
| `assertGreater(a, b)` | `a > b` |
| `assertLess(a, b)` | `a < b` |

Contoh:

```python
import unittest

class TestAssert(unittest.TestCase):
    def test_equal(self):
        self.assertEqual(2 + 3, 5)

    def test_in(self):
        self.assertIn(3, [1, 2, 3])

    def test_is_none(self):
        self.assertIsNone(None)

    def test_raises(self):
        with self.assertRaises(ZeroDivisionError):
            1 / 0

    def test_almost_equal(self):
        self.assertAlmostEqual(0.1 + 0.2, 0.3, places=5)

if __name__ == "__main__":
    unittest.main(argv=[""], exit=False, verbosity=0)
```

## setUp dan tearDown

`setUp()` dijalankan sebelum setiap test; `tearDown()` dijalankan setelah setiap test. Berguna untuk menyiapkan dan membersihkan data.

```python
import unittest

class TestDaftar(unittest.TestCase):
    def setUp(self):
        self.angka = [1, 2, 3]

    def tearDown(self):
        self.angka = None

    def test_jumlah(self):
        self.assertEqual(sum(self.angka), 6)

    def test_panjang(self):
        self.assertEqual(len(self.angka), 3)

if __name__ == "__main__":
    unittest.main(argv=[""], exit=False, verbosity=0)
```

Untuk setup sekali per class, pakai `setUpClass()` dan `tearDownClass()` dengan dekorator `@classmethod`.

```python
import unittest

class TestKelas(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = [1, 2, 3]

    @classmethod
    def tearDownClass(cls):
        cls.data = None

    def test_jumlah(self):
        self.assertEqual(sum(self.data), 6)

if __name__ == "__main__":
    unittest.main(argv=[""], exit=False, verbosity=0)
```

## Parametrize Manual

unittest tidak punya parametrize bawaan. Pola umum: loop di dalam test atau buat method secara dinamis.

```python
import unittest

def kali(a, b):
    return a * b

class TestKali(unittest.TestCase):
    def test_kali_berbagai(self):
        kasus = [(2, 3, 6), (0, 5, 0), (-1, 4, -4)]
        for a, b, hasil in kasus:
            with self.subTest(a=a, b=b):
                self.assertEqual(kali(a, b), hasil)

if __name__ == "__main__":
    unittest.main(argv=[""], exit=False, verbosity=0)
```

`subTest` membuat setiap iterasi menjadi test terpisah dalam laporan, sehingga kegagalan menunjuk kasus mana yang salah.

## skip dan xfail

```python
import unittest

class TestLompat(unittest.TestCase):
    @unittest.skip("belum diimplementasi")
    def test_belum(self):
        self.assertTrue(False)

    @unittest.skipIf(True, "kondisi tidak terpenuhi")
    def test_kondisi(self):
        self.assertTrue(True)

    @unittest.expectedFailure
    def test_xfail(self):
        self.assertEqual(1, 2)

if __name__ == "__main__":
    unittest.main(argv=[""], exit=False, verbosity=0)
```

Output menandai test yang dilewati (`s`) dan yang gagal tapi diharapkan (`x`).

## Mocking dengan unittest.mock

`unittest.mock` menyediakan objek palsu untuk mengganti dependensi (database, API, waktu).

```python
import unittest
from unittest.mock import patch, MagicMock

def ambil_waktu():
    import datetime
    return datetime.datetime.now().year

class TestMock(unittest.TestCase):
    @patch("datetime.datetime")
    def test_tahun(self, mock_dt):
        mock_dt.now.return_value.year = 2025
        self.assertEqual(ambil_waktu(), 2025)

    def test_magic(self):
        m = MagicMock()
        m.hitung.return_value = 42
        self.assertEqual(m.hitung(1, 2), 42)
        m.hitung.assert_called_once_with(1, 2)

if __name__ == "__main__":
    unittest.main(argv=[""], exit=False, verbosity=0)
```

`patch` mengganti objek selama test dan mengembalikannya setelah test selesai. `MagicMock` membuat objek palsu yang menerima panggilan apa pun.

## Test Discovery

unittest bisa menemukan test otomatis:

```bash
# cari test_*.py di folder saat ini dan subfolder
python3 -m unittest discover

# tentukan folder dan pola
python3 -m unittest discover -s tests -p "test_*.py"

# verbose
python3 -m unittest discover -v
```

Syarat: file berawalan `test_`, class berawalan `Test`, method berawalan `test_`.

## Menjalankan doctest dari unittest

```python
import doctest
import unittest

def tambah(a, b):
    """
    >>> tambah(2, 3)
    5
    """
    return a + b

class TestDoctest(unittest.TestCase):
    def test_doctest(self):
        hasil = doctest.testmod(__import__(__name__))
        self.assertEqual(hasil.failed, 0)

if __name__ == "__main__":
    unittest.main(argv=[""], exit=False, verbosity=0)
```

## Struktur Folder yang Umum

```text
proyek/
├── app/
│   ├── __init__.py
│   └── kalkulator.py
├── tests/
│   ├── __init__.py
│   └── test_kalkulator.py
└── ...
```

File test mengimpor modul dari `app` dan menjalankan `unittest.main()` atau `python -m unittest`.

## unittest vs. pytest

| Aspek | unittest | pytest |
| --- | --- | --- |
| Instalasi | Bawaan | Pihak ketiga |
| Gaya test | Class + method | Fungsi bebas |
| Assertion | `self.assertEqual(...)` | `assert a == b` |
| Parametrize | Manual (subTest) | `@pytest.mark.parametrize` |
| Fixture | setUp/tearDown | Fixture fleksibel |
| Output gagal | Ringkas | Detail (nilai dibandingkan) |
| Plugin | Terbatas | Ekosistem besar |
| Kecepatan | Cepat | Cepat |

unittest cocok untuk proyek tanpa dependensi ekstra. pytest cocok untuk proyek yang butuh fixture dan parametrize canggih. pytest bisa menjalankan test unittest, sehingga migrasi bertahap mudah.

## Kesalahan yang Sering Terjadi

* **Lupa `self` di method test** → `TypeError: test_x() takes 0 positional arguments but 1 was given`.
* **Nama class/method tidak sesuai konvensi** → test tidak ditemukan. Pakai `Test...` dan `test_...`.
* **Lupa memanggil `super().setUp()`** saat override di subclass → setup induk tidak jalan.
* **Menggunakan `assert` biasa di test** → `assert` bisa dinonaktifkan dengan `python -O`. Pakai method assert unittest.
* **Test bergantung urutan** → lulus saat semua dijalankan, gagal saat satu per satu. Setiap test harus siap sendiri.
* **Lupa `if __name__ == "__main__":`** → `unittest.main()` ikut berjalan saat file diimpor.
* **Mock tidak dikembalikan** → patch tanpa context manager/context bisa bocor. Pakai `with patch(...)` atau dekorator.
* **Menjalankan `unittest.main()` tanpa `exit=False`** di notebook/REPL → program berhenti. Pakai `exit=False`.
* **Tidak memakai `subTest` untuk kasus banyak** → satu kegagalan menghentikan seluruh loop.
* **Menganggap unittest lambat** → unittest cepat; yang lambat biasanya setup (database, network).
* **Tidak menjalankan test di CI** → test hanya dijalankan saat ingat. Otomatiskan di setiap push.

## Ringkasan

| Konsep | Contoh |
| --- | --- |
| Test class | `class TestX(unittest.TestCase)` |
| Test method | `def test_y(self):` |
| Assert | `self.assertEqual(a, b)` |
| Setup | `def setUp(self):` |
| Teardown | `def tearDown(self):` |
| Setup class | `@classmethod def setUpClass(cls):` |
| Parametrize manual | `with self.subTest(...):` |
| Skip | `@unittest.skip("alasan")` |
| Mock | `@patch("modul.fungsi")` |
| Menjalankan | `python -m unittest` |
| Discover | `python -m unittest discover` |

unittest adalah fondasi testing di Python. Mulai dari test sederhana dengan `TestCase` dan method assert, lalu tambah setUp/tearDown, subTest, dan mock. Jika butuh fitur lebih canggih, pytest bisa menjalankan test unittest yang sudah ada.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
