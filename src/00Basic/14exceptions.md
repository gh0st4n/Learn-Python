# Exceptions

**Exception** adalah error yang terjadi saat program berjalan. Tanpa penanganan, program berhenti dan menampilkan *traceback*.

Python memakai **EAFP** (*Easier to Ask Forgiveness than Permission*): coba dulu, tangani kalau gagal.

```python
try:
    angka = int("abc")
except ValueError as e:
    print("gagal:", e)
```

Contoh lengkap yang bisa langsung dijalankan ada di [14exceptions.py](./14exceptions.py).

## Error Tanpa Penanganan

```python
angka = int("abc")
```

Output:

```text
Traceback (most recent call last):
  File "contoh.py", line 1, in <module>
    angka = int("abc")
ValueError: invalid literal for int() with base 10: 'abc'
```

Baris terakhir memberi tahu **jenis** error dan **penjelasannya**. Program berhenti di baris itu.

## try / except

```python
def bagi(a, b):
    try:
        print(a / b)
    except ZeroDivisionError:
        print("tidak bisa dibagi nol")


bagi(10, 2)     # 5.0
bagi(10, 0)     # tidak bisa dibagi nol
```

Cara kerjanya:

1. Kode di `try` dijalankan.
2. Jika tidak ada error, blok `except` dilewati.
3. Jika error cocok dengan `except`, blok itu dijalankan dan program lanjut.

## Menangkap Pesan Error

```python
try:
    int("12x")
except ValueError as e:
    print(type(e).__name__)     # ValueError
    print(e)                    # invalid literal for int() with base 10: '12x'
```

| Atribut | Isi |
| --- | --- |
| `type(e).__name__` | nama jenis error |
| `str(e)` atau `e` | pesan error |
| `e.args` | argumen error dalam tuple |

## Beberapa except

Satu `try` bisa punya beberapa `except`. Urutkan dari yang paling spesifik.

```python
def parse_data(teks, indeks):
    try:
        data = teks.split(",")
        return int(data[indeks])
    except ValueError:
        print("data bukan angka")
    except IndexError:
        print("indeks di luar jangkauan")
    except Exception as e:
        print("error lain:", type(e).__name__)
```

`Exception` di akhir menangkap semua error lain. Jangan taruh di paling atas, karena akan menutupi `except` berikutnya.

## Satu except untuk Beberapa Error

Bungkus jenis error dalam tuple.

```python
try:
    int(None)
except (ValueError, TypeError) as e:
    print(type(e).__name__, "-", e)
# TypeError - int() argument must be a string, ...
```

## else

Blok `else` jalan **hanya** jika `try` tidak menghasilkan error.

```python
try:
    angka = int("42")
except ValueError:
    print("gagal")
else:
    print("berhasil:", angka)      # berhasil: 42
```

Pakai `else` agar kode yang tidak perlu dilindungi tidak ikut masuk `try`.

## finally

Blok `finally` **selalu** jalan, baik ada error maupun tidak. Ini tempat menutup file atau koneksi.

```python
try:
    print("membuka data.txt")
except FileNotFoundError as e:
    print("error:", e)
finally:
    print("selesai, sumber daya ditutup")
```

`finally` juga jalan sebelum `return`.

```python
def uji():
    try:
        return "dari try"
    finally:
        print("finally jalan dulu")


print(uji())
# finally jalan dulu
# dari try
```

## raise

`raise` memunculkan error dengan sengaja.

```python
def cek_umur(umur):
    if umur < 0:
        raise ValueError("umur tidak boleh negatif")
    return "ok"
```

`raise` tanpa argumen meneruskan error yang sedang ditangani.

```python
try:
    int("abc")
except ValueError:
    print("dicatat dulu")
    raise               # error naik ke penangan di atasnya
```

### raise ... from

Untuk menyimpan penyebab asli error:

```python
try:
    int("abc")
except ValueError as e:
    raise RuntimeError("gagal memproses input") from e
```

## Exception Sendiri

Buat kelas baru yang mewarisi `Exception`.

```python
class SaldoTidakCukupError(Exception):
    """Error khusus saat saldo tidak cukup."""

    def __init__(self, saldo, jumlah):
        self.saldo = saldo
        self.jumlah = jumlah
        super().__init__(f"saldo {saldo} kurang dari {jumlah}")


def tarik_saldo(saldo, jumlah):
    if jumlah > saldo:
        raise SaldoTidakCukupError(saldo, jumlah)
    return saldo - jumlah
```

```python
try:
    tarik_saldo(10000, 25000)
except SaldoTidakCukupError as e:
    print(e)            # saldo 10000 kurang dari 25000
    print(e.saldo)      # 10000
```

Keuntungannya: pemanggil bisa menangkap error khusus ini tanpa ikut menangkap error lain.

## Hierarki Exception

```text
BaseException
├── SystemExit
├── KeyboardInterrupt
├── GeneratorExit
└── Exception
    ├── ArithmeticError
    │   └── ZeroDivisionError
    ├── LookupError
    │   ├── IndexError
    │   └── KeyError
    ├── ValueError
    ├── TypeError
    ├── NameError
    ├── AttributeError
    ├── OSError
    │   └── FileNotFoundError
    └── ...
```

Menangkap induk ikut menangkap anak.

```python
try:
    1 / 0
except ArithmeticError as e:
    print(type(e).__name__)     # ZeroDivisionError
```

Turunan `Exception` untuk error program. `SystemExit` dan `KeyboardInterrupt` bukan turunan `Exception`, jadi `except Exception` tidak menahannya.

## Exception Umum

| Exception | Penyebab | Contoh |
| --- | --- | --- |
| `ValueError` | tipe benar, nilai salah | `int("abc")` |
| `TypeError` | tipe data salah | `"2" + 2` |
| `ZeroDivisionError` | dibagi nol | `1 / 0` |
| `IndexError` | indeks list di luar batas | `[1, 2][5]` |
| `KeyError` | key dict tidak ada | `{"a": 1}["b"]` |
| `NameError` | nama variabel tidak dikenal | `print(x)` |
| `AttributeError` | atribut/metode tidak ada | `"a".tidak_ada()` |
| `FileNotFoundError` | file tidak ditemukan | `open("x.txt")` |
| `ImportError` | modul gagal diimpor | `import modul_asing` |
| `IndentationError` | indentasi salah | spasi tidak konsisten |
| `SyntaxError` | sintaks salah | `if True print(1)` |

## Contoh Nyata: Konversi Aman

```python
def ke_angka(teks, default=0):
    try:
        return int(teks)
    except (ValueError, TypeError):
        return default


data = ["10", "abc", "25", None]
hasil = [ke_angka(x, -1) for x in data]
print(hasil)        # [10, -1, 25, -1]
```

## assert

`assert` memeriksa kondisi yang **seharusnya** benar saat pengembangan.

```python
def luas(sisi):
    assert sisi > 0, "sisi harus lebih dari 0"
    return sisi * sisi
```

Jika kondisi salah, muncul `AssertionError`. Jangan pakai `assert` untuk memvalidasi input pengguna, karena assert bisa dimatikan dengan `python3 -O`.

## Pola yang Benar

```python
try:
    hasil = int(teks)
except ValueError as e:
    print("catat error:", e)
else:
    print("hasil:", hasil)
finally:
    print("selesai")
```

Aturan praktis:

* Tangkap error yang benar-benar bisa terjadi.
* Tangkap yang paling spesifik lebih dulu.
* Jangan pakai `except:` kosong.
* Jangan sembunyikan error tanpa mencatatnya.
* Pakai `finally` untuk membersihkan sumber daya, atau `with` untuk file.

## Kesalahan yang Sering Terjadi

* **`except:` kosong** → menangkap semua, termasuk `KeyboardInterrupt`, dan error asli hilang. Pakai `except Exception as e`.
* **`except Exception: pass`** → error ditelan tanpa jejak.
* **Urutan `except` terbalik** → `except Exception` di atas membuat `except ValueError` tidak pernah jalan.
* **Terlalu banyak kode di `try`** → error dari baris lain ikut tertangkap. Kecilkan isi `try`.
* **`finally` dengan `return`** → `return` di `finally` menimpa nilai dari `try`.
* **Pakai `assert` untuk input pengguna** → hilang saat `python3 -O`.
* **Custom exception tanpa `Exception`** → tidak bisa ditangkap `except Exception`.
* **Mengira `else` jalan setelah error** → `else` hanya jalan jika tidak ada error.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
