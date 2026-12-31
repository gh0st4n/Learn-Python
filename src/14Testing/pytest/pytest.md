# pytest

**pytest** adalah framework test paling populer di Python. Test ditulis sebagai fungsi biasa dengan nama berawalan `test_`, lalu memakai `assert` biasa. Saat assert gagal, pytest menampilkan nilai yang dibandingkan secara detail.

pytest juga bisa menjalankan test bergaya `unittest`, dan memiliki ekosistem plugin yang besar (coverage, parallel, dsb.).

Contoh penggunaan ada di folder [example/](./example). Daftar isi Testing ada di [00INDEX.md](../00INDEX.md).

## Kenapa pytest?

| unittest | pytest |
| --- | --- |
| Test dalam class, method `test_*` | Test berupa fungsi `test_*` |
| Harus pakai `self.assertEqual(...)` | Cukup `assert a == b` |
| Setup/teardown manual | Fixture yang fleksibel |
| Parametrize manual | `@pytest.mark.parametrize` bawaan |
| Output gagal ringkas | Output gagal menampilkan nilai |

pytest tidak menggantikan `unittest`; ia bisa menjalankan keduanya.

## Instalasi

```bash
pip install pytest

# cek versi
pytest --version
python3 -m pytest --version
```

Disarankan memasang pytest sebagai paket dev (`pip install --dev pytest` atau `pipenv install --dev pytest`).

## Test Pertama

```python
def tambah(a, b):
    return a + b

def test_tambah_positif():
    assert tambah(2, 3) == 5

def test_tambah_negatif():
    assert tambah(-1, -2) == -3

test_tambah_positif()
test_tambah_negatif()
print("semua test lulus")
```

Aturan penamaan agar pytest menemukan test:
- File: `test_*.py` atau `*_test.py`.
- Fungsi: berawalan `test_`.
- Class: berawalan `Test` (tanpa `__init__`).

## Menjalankan pytest

```bash
# jalankan semua test di folder saat ini
pytest

# output ringkas
pytest -q

# detail per test
pytest -v

# satu file
pytest test_kalkulator.py

# satu folder
pytest tests/

# filter berdasarkan nama
pytest -k "tambah"

# berhenti di kegagalan pertama
pytest -x

# jalankan test terakhir yang gagal
pytest --lf
```

pytest mencari file test secara rekursif dari folder saat ini (atau dari `testpaths` di konfigurasi).

## Output Saat Gagal

```text
FAILED test_kalkulator.py::test_tambah_negatif - assert -3 == 3
E       assert -3 == 3
E        +  where -3 = tambah(-1, -2)
```

pytest menampilkan nilai aktual dan ekspresi yang diuji, sehingga penyebab gagal mudah dicari. Untuk perbandingan list/dict panjang, pytest menampilkan diff yang rapi.

## assert yang Jelas

```python
def bagi(a, b):
    if b == 0:
        raise ValueError("pembagi tidak boleh 0")
    return a / b

assert bagi(10, 2) == 5

try:
    bagi(1, 0)
except ValueError as e:
    print("error tertangkap:", e)

print("assert lulus")
```

pytest menulis ulang `assert` saat test berjalan (assertion rewriting), sehingga pesan error otomatis menampilkan nilai. Tambahkan pesan manual jika perlu: `assert hasil == 90, f"harus 90, dapat {hasil}"`.

## Fixture

**Fixture** menyiapkan data atau resource sebelum test dan membersihkannya setelah test. Fixture adalah fungsi berdekorasi `@pytest.fixture` yang dipakai dengan menyebut namanya di parameter test.

Karena `pytest` adalah paket pihak ketiga, contoh di bawah memeriksa apakah paket itu terpasang:

```python
try:
    import pytest
except ImportError:
    print("pytest belum terpasang. Jalankan: pip install pytest")
else:
    @pytest.fixture
    def daftar_angka():
        return [1, 2, 3]

    def test_jumlah(daftar_angka):
        assert sum(daftar_angka) == 6

    def test_panjang(daftar_angka):
        assert len(daftar_angka) == 3

    print("contoh fixture siap dijalankan dengan pytest")
```

Fixture bisa memakai `yield` untuk teardown: kode setelah `yield` dijalankan setelah test selesai.

```python
try:
    import pytest
except ImportError:
    print("pytest belum terpasang. Jalankan: pip install pytest")
else:
    @pytest.fixture
    def koneksi():
        print("buka koneksi")
        yield "koneksi-simulasi"
        print("tutup koneksi")

    def test_pakai(koneksi):
        assert koneksi == "koneksi-simulasi"

    print("contoh fixture dengan yield siap")
```

## Parametrize

`@pytest.mark.parametrize` menjalankan test yang sama dengan banyak input. Setiap kombinasi menjadi satu test terpisah.

```python
try:
    import pytest
except ImportError:
    print("pytest belum terpasang. Jalankan: pip install pytest")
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

Saat gagal, pytest menampilkan input mana yang salah: `test_tambah[10--5-5]`.

## Mark

Mark menandai test dengan label. Beberapa mark bawaan:

```python
try:
    import pytest
except ImportError:
    print("pytest belum terpasang. Jalankan: pip install pytest")
else:
    @pytest.mark.skip(reason="belum diimplementasi")
    def test_belum():
        assert False

    @pytest.mark.skipif(True, reason="kondisi tidak terpenuhi")
    def test_kondisi():
        assert True

    @pytest.mark.xfail(reason="bug belum diperbaiki")
    def test_xfail():
        assert 1 == 2

    print("contoh mark siap dijalankan dengan pytest")
```

Menjalankan berdasarkan mark:

```bash
pytest -m "not slow"
pytest -m "smoke"
```

Mark kustom didaftarkan di `pyproject.toml` agar tidak muncul peringatan.

## conftest.py

File `conftest.py` berisi fixture dan konfigurasi yang dipakai oleh semua test di folder itu (dan subfolder). Tidak perlu diimpor manual.

```python
# isi conftest.py
try:
    import pytest
except ImportError:
    print("pytest belum terpasang. Jalankan: pip install pytest")
else:
    @pytest.fixture
    def basis_data():
        # siapkan data palsu
        return {"pengguna": ["andi", "budi"]}

    print("contoh fixture conftest siap")
```

Fixture di `conftest.py` otomatis tersedia untuk semua test di folder yang sama.

## Scope Fixture

Fixture punya **scope** yang menentukan kapan fixture dibuat dan dihancurkan:

| Scope | Dibuat | Cocok untuk |
| --- | --- | --- |
| `function` (default) | Tiap test | Data kecil |
| `class` | Tiap class test | Setup class |
| `module` | Tiap file test | Resource berat per file |
| `session` | Sekali per sesi | Koneksi database, server |

```python
try:
    import pytest
except ImportError:
    print("pytest belum terpasang. Jalankan: pip install pytest")
else:
    @pytest.fixture(scope="session")
    def konfigurasi():
        return {"env": "test"}

    def test_env(konfigurasi):
        assert konfigurasi["env"] == "test"

    print("contoh scope session siap")
```

## Monkeypatch

`monkeypatch` adalah fixture bawaan untuk mengubah fungsi, variabel, atau environment sementara selama test.

```python
try:
    import pytest
except ImportError:
    print("pytest belum terpasang. Jalankan: pip install pytest")
else:
    def ambil_versi():
        import os
        return os.getenv("APP_VERSION", "0.0.0")

    def test_versi(monkeypatch):
        monkeypatch.setenv("APP_VERSION", "1.2.3")
        assert ambil_versi() == "1.2.3"

    print("contoh monkeypatch siap")
```

Setelah test selesai, perubahan otomatis dikembalikan.

## tmp_path

`tmp_path` adalah fixture bawaan yang memberikan folder sementara (objek `Path`) untuk test yang butuh file.

```python
try:
    import pytest
except ImportError:
    print("pytest belum terpasang. Jalankan: pip install pytest")
else:
    def test_tulis_file(tmp_path):
        file = tmp_path / "catatan.txt"
        file.write_text("halo", encoding="utf-8")
        assert file.read_text(encoding="utf-8") == "halo"

    print("contoh tmp_path siap")
```

Folder sementara otomatis dihapus setelah test selesai.

## capsys

`capsys` menangkap output `print` dan `stderr` selama test.

```python
try:
    import pytest
except ImportError:
    print("pytest belum terpasang. Jalankan: pip install pytest")
else:
    def sapa(nama):
        print(f"Halo, {nama}!")

    def test_sapa(capsys):
        sapa("Andi")
        captured = capsys.readouterr()
        assert captured.out == "Halo, Andi!\n"

    print("contoh capsys siap")
```

## Konfigurasi pyproject.toml

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-q"
markers = [
    "slow: test yang lambat",
    "smoke: test asap",
]
```

Dengan konfigurasi ini, `pytest` hanya mencari di folder `tests`, memakai output ringkas, dan mendaftarkan mark kustom.

## Plugin Populer

```bash
# coverage
pip install pytest-cov
pytest --cov=app

# parallel
pip install pytest-xdist
pytest -n auto

# random order
pip install pytest-randomly
pytest
```

Plugin dipasang dengan `pip` dan otomatis aktif.

## Struktur Folder yang Umum

```text
proyek/
├── app/
│   ├── __init__.py
│   └── kalkulator.py
├── tests/
│   ├── conftest.py
│   ├── test_kalkulator.py
│   └── test_string.py
└── pyproject.toml
```

Pisahkan kode aplikasi dan test. `conftest.py` di folder `tests` menyediakan fixture bersama.

## Kesalahan yang Sering Terjadi

* **Nama file/test tidak sesuai konvensi** → pytest tidak menemukan test. Pakai `test_*.py` dan fungsi `test_*`.
* **Lupa `assert`** → test tanpa assert selalu lulus, memberi rasa aman palsu.
* **Test bergantung urutan** → lulus saat dijalankan semua, gagal saat satu per satu. Setiap test harus siap sendiri.
* **Fixture tidak di-yield** → resource tidak dibersihkan dan test lain terpengaruh.
* **Parametrize dengan input yang salah tipe** → test gagal dengan error yang membingungkan. Cek data parametrize.
* **Menggunakan `print` untuk debugging tanpa `capsys`** → output bercampur. Pakai `capsys` atau `-s`.
* **Menjalankan pytest dari folder yang salah** → import gagal. Jalankan dari root proyek.
* **Tidak mendaftarkan mark kustom** → muncul `PytestUnknownMarkWarning`. Daftarkan di `pyproject.toml`.
* **Fixture scope terlalu luas** → data bocor antar test. Mulai dari `function`.
* **Mengabaikan test yang lambat** → suite test jadi lambat. Tandai dengan `@pytest.mark.slow` dan filter saat pengembangan.
* **Tidak menjalankan pytest di CI** → test hanya dijalankan saat ingat. Otomatiskan di setiap push.

## Ringkasan

| Konsep | Contoh |
| --- | --- |
| Test sederhana | `def test_x(): assert ...` |
| Menjalankan | `pytest`, `pytest -q`, `pytest -v` |
| Filter | `pytest -k "nama"` |
| Fixture | `@pytest.fixture` |
| Parametrize | `@pytest.mark.parametrize(...)` |
| Mark | `@pytest.mark.skip`, `@pytest.mark.xfail` |
| Konfigurasi | `[tool.pytest.ini_options]` |
| Plugin | `pytest-cov`, `pytest-xdist` |

pytest membuat test mudah ditulis dan dibaca: cukup fungsi dan `assert`. Mulai dari test sederhana, lalu tambah fixture, parametrize, dan otomatisasi di CI.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
