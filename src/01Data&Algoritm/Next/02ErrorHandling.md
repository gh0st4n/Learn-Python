# Error Handling

**Error handling** adalah cara program menghadapi kesalahan tanpa langsung berhenti. Saat error terjadi, program bisa mencatat masalah, mencoba lagi, atau memberi pesan yang jelas ke pengguna.

Dasar `try`/`except` sudah dibahas di [14exceptions.md](../../00Basic/14exceptions.md). Materi ini membahas bagian lanjutannya.

Contoh lengkap yang bisa langsung dijalankan ada di [02ErrorHandling.py](./02ErrorHandling.py).

## Jenis Error di Python

Error di Python berupa *exception*. Semua exception turun dari kelas dasar `Exception`.

```text
BaseException
├── KeyboardInterrupt        (Ctrl+C)
├── SystemExit               (sys.exit)
└── Exception                (error biasa yang ditangkap)
    ├── ValueError
    ├── TypeError
    ├── KeyError
    ├── IndexError
    ├── ZeroDivisionError
    ├── FileNotFoundError
    └── ConnectionError
```

| Exception | Kapan muncul | Contoh |
| --- | --- | --- |
| `ValueError` | Tipe benar, isi salah | `int("abc")` |
| `TypeError` | Tipe data salah | `"teks" + 5` |
| `KeyError` | Kunci tidak ada di `dict` | `{"a": 1}["b"]` |
| `IndexError` | Indeks di luar list | `[1, 2][99]` |
| `ZeroDivisionError` | Bagi dengan nol | `10 / 0` |
| `FileNotFoundError` | File tidak ada | `open("hilang.txt")` |
| `ConnectionError` | Koneksi jaringan gagal | request jaringan |

Jangan tangkap `BaseException`. Dengan begitu `Ctrl+C` tetap bisa menghentikan program. Tangkap `Exception` atau turunannya yang lebih spesifik.

## try / except / else / finally

Empat blok dengan tugas berbeda:

| Blok | Kapan jalan |
| --- | --- |
| `try` | Kode yang mungkin error |
| `except` | Hanya jika error terjadi di `try` |
| `else` | Hanya jika `try` selesai tanpa error |
| `finally` | Selalu, error atau tidak |

```python
def bagi(a, b):
    try:
        hasil = a / b
    except ZeroDivisionError:
        print("tidak bisa dibagi nol")
        return None
    else:
        print("berhasil, hasil =", hasil)
        return hasil
    finally:
        print("selalu jalan (bersih-bersih)")
```

Hasil:

```text
bagi(10, 2) → berhasil, hasil = 5.0, lalu finally
bagi(10, 0) → tidak bisa dibagi nol, lalu finally
```

`finally` berguna untuk melepas sumber daya (tutup file, tutup koneksi) karena dijamin berjalan.

## Tangkap Error yang Spesifik

Urutan `except` dari yang paling khusus ke yang paling umum:

```python
try:
    proses()
except KeyError:
    print("kunci tidak ada")
except ValueError:
    print("nilai salah")
except Exception as e:
    print("error lain:", e)
```

Hindari `except:` tanpa jenis atau `except Exception:` untuk semua hal. Error yang tidak terduga jadi tersembunyi dan sulit dicari.

Simpan objek error untuk melihat pesannya:

```python
try:
    int("abc")
except ValueError as e:
    print(type(e).__name__, "->", e)
```

## raise: Melempar Error Sendiri

```python
def akar_kuadrat(x):
    if x < 0:
        raise ValueError(f"tidak bisa akar dari bilangan negatif: {x}")
    return x ** 0.5
```

`raise` menghentikan fungsi dan meneruskan error ke pemanggil. Jika tidak ada yang menangkap, program berhenti dengan traceback.

### raise from: Simpan Penyebab

```python
def baca_umur(teks):
    try:
        return int(teks)
    except ValueError as e:
        raise ValueError(f"umur tidak valid: {teks!r}") from e
```

Dengan `from e`, error asli tersimpan di `e.__cause__`. Pesan barunya lebih jelas untuk pengguna, tetapi penyebab aslinya tetap bisa dilacak.

### raise Ulang

```python
def cek_data(data):
    try:
        return data["nilai"]
    except KeyError:
        print("mencatat error, lalu raise ulang")
        raise
```

`raise` tanpa argumen melempar ulang error yang sedang ditangani. Cocok untuk mencatat log lalu meneruskan error ke atas.

## Exception Sendiri

Buat exception sendiri jika error butuh informasi tambahan atau perlu dibedakan dari error bawaan.

```python
class GalatValidasi(Exception):
    """Error dasar untuk validasi data."""

    def __init__(self, pesan, field=None):
        super().__init__(pesan)
        self.pesan = pesan
        self.field = field

    def __str__(self):
        if self.field:
            return f"[{self.field}] {self.pesan}"
        return self.pesan


class NilaiTerlaluKecil(GalatValidasi):
    """Nilai di bawah batas minimum."""


def validasi_umur(umur):
    if not isinstance(umur, int):
        raise GalatValidasi("umur harus int", field="umur")
    if umur < 0:
        raise NilaiTerlaluKecil("umur tidak boleh negatif", field="umur")
    return umur
```

Pemakaian:

```python
try:
    validasi_umur(-5)
except NilaiTerlaluKecil as e:
    print(e)          # [umur] umur tidak boleh negatif
```

| Aturan | Alasan |
| --- | --- |
| Warisi dari `Exception`, bukan `BaseException` | `except Exception` tetap menangkapnya |
| Buat kelas dasar untuk kelompok error | Pemanggil bisa menangkap satu jenis |
| Beri nama akhir `Error` | Kebiasaan umum (`GalatValidasi`, `ValidationError`) |
| Simpan data penting sebagai atribut | Pemanggil bisa memeriksa `e.field` |

## EAFP vs. LBYL

| Gaya | Arti | Contoh |
| --- | --- | --- |
| LBYL | *Look Before You Leap*: cek dulu | `if k in data: data[k]` |
| EAFP | *Easier to Ask Forgiveness than Permission*: coba lalu tangani | `try: data[k] except KeyError` |

```python
data = {"Andi": 80}

# LBYL
if "Budi" in data:
    print(data["Budi"])
else:
    print("Budi tidak ada")

# EAFP
try:
    print(data["Budi"])
except KeyError:
    print("Budi tidak ada")
```

Python lebih suka EAFP. Pengecekan LBYL bisa salah jika state berubah antara cek dan pakai. EAFP juga hanya ambil jalur cepat saat data ada.

## Context Manager: `with`

**Context manager** adalah objek yang punya `__enter__` dan `__exit__`. Blok `with` menjamin `__exit__` dipanggil, error atau tidak.

```python
@contextmanager
def waktu_proses(nama):
    print(f"mulai  : {nama}")
    try:
        yield
    finally:
        print(f"selesai: {nama}")


with waktu_proses("hitung angka"):
    hasil = sum(range(1, 6))
    print("hasil =", hasil)
```

Versi class:

```python
class SumberDaya:
    def __enter__(self):
        print("buka sumber daya")
        return self

    def __exit__(self, tipe, nilai, tb):
        print("tutup sumber daya (selalu)")
        return False       # False = error tidak ditelan


with SumberDaya() as s:
    print("pakai sumber daya")
```

`__exit__` menerima tiga argumen: jenis error, objek error, dan traceback. Kembalikan `False` agar error tetap diteruskan. Kembalikan `True` hanya jika error memang sengaja ditelan.

Contoh bawaan: `with open(...) as f:` menutup file otomatis.

## Retry: Coba Beberapa Kali

Operasi jaringan atau file kadang gagal sementara. Ulangi beberapa kali sebelum menyerah:

```python
def coba_ulang(fungsi, batas=3):
    for ke in range(1, batas + 1):
        try:
            return fungsi()
        except ConnectionError as e:
            print(f"percobaan {ke} gagal: {e}")
    raise RuntimeError(f"gagal setelah {batas} percobaan")
```

| Aturan | Alasan |
| --- | --- |
| Batasi jumlah percobaan | Mencegah loop tanpa akhir |
| Beri jeda antar percobaan (`time.sleep`) | Beri waktu sistem pulih |
| Hanya ulangi error sementara | `ValueError` tidak akan sembuh dengan diulang |
| Simpan error terakhir | Pesan akhir jadi informatif |

## Traceback dan Logging

`traceback` menunjukkan urutan pemanggilan sampai error terjadi.

```python
import traceback

try:
    tingkat_1()
except ValueError:
    baris = traceback.format_exc().strip().splitlines()
    print(baris[-1])       # ValueError: error dari tingkat terdalam
```

`traceback.format_exc()` mengembalikan traceback sebagai teks, berguna untuk disimpan ke log.

Untuk program nyata, pakai modul `logging` daripada `print`:

```python
import logging

logging.basicConfig(level=logging.ERROR, format="%(levelname)s: %(message)s")

try:
    int("x")
except ValueError:
    logging.error("input bukan angka", exc_info=True)
```

`exc_info=True` menyertakan traceback di log. Logging memberi tingkat keparahan (`DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`), waktu, dan bisa ditulis ke file.

## Error Handling di Algoritma

Saat menulis struktur data dan algoritma, error handling dipakai untuk:

| Situasi | Tangani dengan |
| --- | --- |
| Hapus dari list kosong | `IndexError` atau `ValueError` |
| Ambil kunci yang tidak ada di HashMap | `KeyError` / `get()` |
| Input bukan angka | `ValueError` |
| Rekursi terlalu dalam | `RecursionError` |
| Data tidak sesuai bentuk | Exception sendiri (`GalatValidasi`) |

Contoh:

```python
def pop_stack(tumpukan):
    if not tumpukan:
        raise IndexError("tumpukan kosong")
    return tumpukan.pop()
```

Pesan error yang jelas lebih berguna daripada `assert` atau pesan kosong.

## Kesalahan yang Sering Terjadi

* **`except:` tanpa jenis** → `Ctrl+C` ikut tertangkap dan error tersembunyi. Tangkap jenis yang spesifik.
* **Blok `try` terlalu besar** → sulit tahu baris mana yang error. Bungkus hanya kode yang berisiko.
* **Menelan error dengan `pass`** → program terlihat jalan padahal ada masalah. Minimal catat ke log.
* **Lupa `raise` di blok `except`** → error hilang dan pemanggil mengira berhasil.
* **Mengira `finally` tidak jalan saat `return`** → `finally` selalu jalan, termasuk sebelum `return`.
* **Mengembalikan `True` di `__exit__`** → error di dalam `with` hilang tanpa jejak.
* **Retry tanpa batas** → loop tanpa akhir saat layanan mati.
* **Mengira error handling memperbaiki bug** → error handling hanya menangani keadaan yang gagal. Bug logika tetap harus diperbaiki.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
