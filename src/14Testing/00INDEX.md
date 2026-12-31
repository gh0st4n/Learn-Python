# Daftar Isi — Testing

Urutan materi di folder ini mengikuti [roadmap.sh/python](https://roadmap.sh/python). Baca dari atas ke bawah.

## 00. Pengantar

* [Testing](./Testing.md) — Pengenalan testing: jenis test, pola arrange–act–assert, `assert`, `unittest`, `pytest`, fixture, parametrize, `doctest`, `tox`, coverage, dan praktik test yang baik.
  * Contoh kode: [Testing.py](./Testing.py).

## 01. doctest

* [doctest](./doctest/doctest.md) — Menguji contoh di docstring: menulis `>>>`, menjalankan dengan `testmod`/`testfile`, direktif (`+ELLIPSIS`, `+SKIP`, dll.), integrasi dengan `unittest`, dan kesalahan umum.
  * [example/](./doctest/example) — Contoh penggunaan: modul `kalkulator.py` dengan doctest, file `contoh.txt`, dan skrip `jalankan_doctest.py`.

## 02. pytest

* [pytest](./pytest/pytest.md) — Framework test populer: instalasi, menjalankan, `assert`, fixture, parametrize, mark, conftest, monkeypatch, tmp_path, capsys, konfigurasi, dan plugin.
  * [example/](./pytest/example) — Contoh penggunaan: `kalkulator.py`, `test_kalkulator.py`, `conftest.py`, `pyproject.toml`, dan `jalankan_pytest.py`.

## 03. tox

* [tox](./tox/tox.md) — Otomatisasi test di banyak versi Python: instalasi, `tox.ini`, `pyproject.toml`, envlist, factor/matrix, variabel lingkungan, paralel, dan CI.
  * [example/](./tox/example) — Contoh penggunaan: `kalkulator.py`, `test_kalkulator.py`, `tox.ini`, `pyproject.toml`, dan `jalankan_tox.py`.

## 04. unittest-pyUnit

* [unittest-pyUnit](./unittest-pyUnit/unittest-pyUnit.md) — Framework test bawaan Python: `TestCase`, method assert, `setUp`/`tearDown`, `subTest`, skip/xfail, `unittest.mock`, discovery, dan perbandingan dengan pytest.
  * [example/](./unittest-pyUnit/example) — Contoh penggunaan: `kalkulator.py`, `test_kalkulator.py`, `test_mock.py`, dan `jalankan_unittest.py`.

## Materi Berikutnya

Semua materi Testing sudah tersedia.

## Cara Memakai Daftar Ini

1. Baca catatan dari awal sampai akhir.
2. Coba contoh kode kecil di Python atau notebook sebelum lanjut ke materi berikutnya.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
