# gevent

**gevent** adalah library untuk concurrency di Python. Ia memakai **greenlet** (thread ringan buatan sendiri, bukan thread OS) dan **event loop** berbasis `libev`/`libevent`.

Dengan gevent, kode yang ditulis dengan gaya **sinkron** (memakai `time.sleep`, `requests`, `socket`) bisa berjalan **bergantian tanpa saling memblokir**. Caranya lewat **monkey patching**: gevent menukar modul standar dengan versi non-blocking.

Contoh lengkap yang bisa langsung dijalankan ada di [gevent.py](./gevent.py). Materi sinkron dan asinkron ada di [../00INDEX.md](../00INDEX.md).

## Memasang gevent

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install gevent
```

## Greenlet dan spawn

| Istilah | Arti |
| --- | --- |
| **Greenlet** | Tugas ringan yang diatur gevent |
| **`gevent.spawn(fungsi, ...)`** | Jalankan fungsi sebagai greenlet (tidak menunggu) |
| **`gevent.joinall([...])`** | Tunggu semua greenlet selesai |
| **`greenlet.value`** | Hasil kembalian fungsi |
| **`gevent.sleep(0)`** | Menyerahkan giliran ke greenlet lain |

```python
import gevent


def tugas(nama, jeda):
    print("  mulai", nama)
    gevent.sleep(jeda)
    print("  selesai", nama)
    return f"{nama} beres"


hijau1 = gevent.spawn(tugas, "greenlet-A", 0.02)
hijau2 = gevent.spawn(tugas, "greenlet-B", 0.01)

gevent.joinall([hijau1, hijau2])
print(hijau1.value, hijau2.value)
```

Hasil: `greenlet-B` selesai lebih dulu karena jedanya lebih pendek, lalu `greenlet-A`. Keduanya berjalan di satu thread, bergantian saat menunggu.

## Banyak Tugas dan Pool

```python
import gevent
from gevent.pool import Pool


def kerja(nomor):
    gevent.sleep(0.01)
    return nomor * 10


pekerjaan = [gevent.spawn(kerja, i) for i in range(5)]
gevent.joinall(pekerjaan)
print([p.value for p in pekerjaan])     # [0, 10, 20, 30, 40]

pool = Pool(size=2)                     # batasi 2 tugas bersamaan
print(pool.map(kerja, range(5)))        # [0, 10, 20, 30, 40]
```

`Pool` berguna untuk membatasi jumlah tugas agar tidak membebani sistem atau API.

## Monkey Patching

Masalah gevent: `time.sleep()`, `socket`, dan library seperti `requests` adalah kode blocking. Selama menunggu, greenlet lain tidak jalan.

**Monkey patch** mengubah modul standar itu menjadi versi gevent yang non-blocking.

```python
# WAJIB di paling atas file, SEBELUM import lain!
from gevent import monkey

monkey.patch_all()

import time          # sekarang versi non-blocking
import requests
```

Urutan penting:

1. `from gevent import monkey`
2. `monkey.patch_all()`
3. `import` modul lain

Jika `patch_all()` dipanggil setelah modul lain diimport, patch bisa tidak berlaku untuk modul itu.

Setelah di-patch, kode seperti ini otomatis bergantian:

```python
import gevent
from gevent import monkey
monkey.patch_all()

import time


def tugas(nama, jeda):
    print("mulai", nama)
    time.sleep(jeda)          # tidak memblokir greenlet lain
    print("selesai", nama)


gevent.joinall([
    gevent.spawn(tugas, "A", 0.02),
    gevent.spawn(tugas, "B", 0.01),
])
```

Kode tetap terlihat sinkron. Itulah keuntungan utama gevent.

## Server WSGI dengan pywsgi

gevent bisa menjalankan aplikasi WSGI (Flask, Django, aplikasi WSGI biasa) secara non-blocking.

```python
from gevent.pywsgi import WSGIServer


def aplikasi(environ, start_response):
    path = environ.get("PATH_INFO", "/")
    body = b"Halo dari gevent!"
    start_response("200 OK", [("Content-Type", "text/plain; charset=utf-8")])
    return [body]


if __name__ == "__main__":
    server = WSGIServer(("127.0.0.1", 8080), aplikasi)
    server.serve_forever()
```

| Bagian | Arti |
| --- | --- |
| `WSGIServer(alamat, aplikasi)` | Server WSGI yang memakai gevent |
| `environ["PATH_INFO"]` | Path URL yang diminta |
| `start_response(status, header)` | Mengirim status dan header |
| Kembalian list byte | Body respons |

Jalankan lalu buka <http://127.0.0.1:8080>. Untuk Flask/Django, aplikasi WSGI-nya bisa dipasang di sini.

## gevent vs. threading vs. asyncio

| Aspek | `threading` | `asyncio` | gevent |
| --- | --- | --- | --- |
| Satuan tugas | Thread OS | Coroutine (`async`) | Greenlet |
| Gaya kode | Sinkron | `async`/`await` | Sinkron |
| Ganti kode lama | Perlu thread manual | Perlu ditulis ulang async | Cukup monkey patch |
| Berbagi data | Perlu Lock | Aman di satu thread | Aman di satu thread |
| Cocok untuk | Tugas I/O ringan | Server async baru | Kode sinkron yang ingin non-blocking |

## Kapan Pakai gevent?

| Kebutuhan | Pilihan |
| --- | --- |
| Kode sinkron (requests, socket) ingin ditangani banyak koneksi | gevent |
| Aplikasi WSGI (Flask/Django) harus melayani banyak koneksi | gevent + pywsgi |
| Proyek baru dengan kode async | `asyncio` / aiohttp |
| Hitungan CPU berat (matematika, gambar) | multiprocessing |
| Tugas ringan tanpa mengubah library | `threading` |

gevent **tidak** membuat hitungan CPU jadi lebih cepat. Semua greenlet berbagi satu thread. Untuk CPU berat, pakai `multiprocessing`.

## Kesalahan yang Sering Terjadi

* **Memanggil `monkey.patch_all()` setelah import lain** → patch tidak lengkap. Letakkan di paling atas file.
* **Lupa `monkey.patch_all()`** → `time.sleep`/`requests` tetap memblokir greenlet lain.
* **Mengira gevent mempercepat CPU** → tidak. Satu thread hanya bergantian saat menunggu I/O.
* **Memakai `time.sleep()` tanpa patch di dalam greenlet** → greenlet lain tertahan.
* **Memakai Lock dari `threading` setelah patch** → sebaiknya pakai `gevent.lock.Semaphore` atau biarkan patch menanganinya.
* **Mencampur greenlet dan thread OS tanpa alasan** → sulit dilacak.
* **Mengira semua library C ikut di-patch** → hanya modul Python standar yang dikenal patch. Library dengan kode C di dalamnya bisa tetap memblokir.
* **Memakai `gevent.sleep` di luar greenlet tanpa event loop** → tetap jalan, tetapi tidak ada tugas lain yang bergantian.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
