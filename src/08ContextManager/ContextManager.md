# Context Manager

**Context manager** adalah objek yang menyiapkan sesuatu sebelum blok kode berjalan, lalu membersihkannya setelah blok selesai, walaupun terjadi error.

Context manager dipakai lewat pernyataan `with`. Contoh paling umum: membuka file. File otomatis ditutup saat blok `with` selesai.

Contoh lengkap yang bisa langsung dijalankan ada di [ContextManager.py](./ContextManager.py).

## with pada File

```python
with open("catatan.txt", "w", encoding="utf-8") as f:
    f.write("baris pertama\n")

print(f.closed)     # True — file sudah ditutup otomatis
```

Tanpa `with`, kamu harus memanggil `f.close()` sendiri. Jika lupa, file tetap terbuka dan data bisa tidak tersimpan.

Bentuk umum:

```python
with context_manager as nama:
    # blok kode
```

Bagian `as nama` menerima nilai yang dikembalikan oleh `__enter__`.

## Cara Kerja di Balik Layar

Context manager adalah objek dengan dua method khusus:

| Method | Kapan jalan | Tugas |
| --- | --- | --- |
| `__enter__` | Saat masuk blok `with` | Menyiapkan resource, mengembalikan nilai untuk `as` |
| `__exit__` | Saat keluar blok `with` (termasuk karena error) | Membersihkan resource |

```python
class SumberDaya:
    def __init__(self, nama):
        self.nama = nama
        self.terbuka = False

    def __enter__(self):
        print("buka :", self.nama)
        self.terbuka = True
        return self

    def __exit__(self, tipe_error, error, traceback):
        print("tutup:", self.nama)
        self.terbuka = False
        return False
```

Cara pakai:

```python
with SumberDaya("database") as db:
    print("pakai:", db.nama, "| terbuka:", db.terbuka)

print("setelah with | terbuka:", db.terbuka)     # False
```

## Error di Dalam with

`__exit__` selalu dipanggil, error atau tidak. Ia menerima tiga argumen:

| Argumen | Isi saat ada error | Isi saat tidak ada error |
| --- | --- | --- |
| `tipe_error` | Jenis error, misal `ValueError` | `None` |
| `error` | Objek error | `None` |
| `traceback` | Traceback | `None` |

Nilai kembalian `__exit__` menentukan nasib error:

| Nilai kembali | Efek |
| --- | --- |
| `False` atau `None` | Error diteruskan ke luar |
| `True` | Error ditelan (tidak diteruskan) |

```python
class Penelan:
    def __enter__(self):
        return self

    def __exit__(self, tipe, nilai, tb):
        print("error ditelan:", tipe.__name__ if tipe else None)
        return True


with Penelan():
    raise RuntimeError("ini tidak akan terlihat")

print("program lanjut")
```

Menelan error hanya untuk kasus yang memang disengaja. Untuk kebanyakan kasus, kembalikan `False` agar error tetap terlihat.

## @contextmanager: Versi Singkat

Modul `contextlib` menyediakan decorator `@contextmanager` agar context manager bisa ditulis sebagai fungsi generator, tanpa class.

```python
from contextlib import contextmanager
from time import perf_counter


@contextmanager
def waktu_proses(nama):
    mulai = perf_counter()
    print("mulai  :", nama)
    try:
        yield                 # blok with berjalan di sini
    finally:
        lama = (perf_counter() - mulai) * 1000
        print(f"selesai: {nama} ({lama:.4f} ms)")


with waktu_proses("jumlahkan angka"):
    total = sum(range(1000))
```

Aturan penting:

* Kode **sebelum `yield`** = bagian `__enter__`.
* Kode **setelah `yield`** = bagian `__exit__`.
* Selalu bungkus `yield` dengan `try/finally` agar pembersihan tetap jalan saat error.

## Context Manager Siap Pakai di Standard Library

| Alat | Kegunaan |
| --- | --- |
| `open(...)` | Buka file, tutup otomatis |
| `with suppress(JenisError):` | Abaikan error tertentu |
| `with closing(obj):` | Panggil `obj.close()` otomatis |
| `with ExitStack() as stack:` | Kelola banyak context manager sekaligus |
| `with TemporaryDirectory() as folder:` | Folder sementara, dihapus otomatis |
| `with threading.Lock():` | Kunci thread |

### suppress

```python
from contextlib import suppress

with suppress(FileNotFoundError):
    open("file-yang-tidak-ada.txt")

print("program lanjut")
```

Hanya error yang disebut yang diabaikan. Error lain tetap diteruskan.

### closing

```python
from contextlib import closing


class Koneksi:
    def close(self):
        print("koneksi ditutup")


with closing(Koneksi()):
    print("pakai koneksi")
```

Cocok untuk objek yang punya `close()` tetapi tidak mendukung `with` secara langsung.

### ExitStack

```python
from contextlib import ExitStack

with ExitStack() as stack:
    nama_sumber = [
        stack.enter_context(SumberDaya(f"resource-{i}")).nama
        for i in range(2)
    ]
```

Semua resource ditutup saat keluar, dalam urutan terbalik (yang terakhir dibuka ditutup lebih dulu).

## Kapan Pakai Context Manager?

| Kebutuhan | Contoh |
| --- | --- |
| Resource harus ditutup | File, koneksi database, socket |
| Wajib ada setup dan cleanup | Kunci thread, transaksi database |
| Ingin mengukur waktu blok | Timer khusus |
| Mengubah state sementara | Konfigurasi, direktori kerja |
| Mengabaikan error tertentu | `suppress` |

## Context Manager yang Baik

| Kebiasaan | Alasan |
| --- | --- |
| Selalu bersihkan di `finally` (di `@contextmanager`) | Error di blok tidak membuat resource bocor |
| Kembalikan `False` di `__exit__` kecuali disengaja | Error tidak hilang diam-diam |
| Siapkan resource di `__enter__`, bukan `__init__` | Bisa dipakai berulang dan error terjadi saat dipakai |
| Beri nama jelas (kata kerja) | `buka_koneksi()`, `waktu_proses()` |
| Jangan menaruh logika bisnis di `__exit__` | `__exit__` untuk pembersihan |

Context manager class seperti `Blok` di contoh bisa dipakai berulang kali selama `__enter__` menyiapkan state dengan benar.

## Kesalahan yang Sering Terjadi

* **Lupa `with` pada file atau koneksi** → resource tidak ditutup saat error. Pakai `with`.
* **`__exit__` mengembalikan `True`** → error hilang tanpa jejak. Kembalikan `False`/`None` kecuali sengaja menelan.
* **`@contextmanager` tanpa `try/finally`** → kode pembersihan tidak jalan saat blok error.
* **Menaruh `yield` lebih dari satu di `@contextmanager`** → error. Satu `yield` saja.
* **Menyiapkan resource di `__init__`** → resource sudah dibuka sebelum `with`, error di luar kendali. Lakukan di `__enter__`.
* **Memakai ulang generator context manager** (misal hasil `waktu_proses(...)` disimpan) → generator habis. Buat baru setiap kali `with`.
* **Menelan semua error dengan `suppress(Exception)`** → bug tersembunyi. Sebut jenis yang spesifik.
* **Mengira `with` menangkap error** → `with` tidak menangkap error; ia hanya menjamin pembersihan. Penangkapan tetap pakai `try/except`.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
