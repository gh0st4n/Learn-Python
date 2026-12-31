# Concurrency

**Concurrency** adalah kemampuan menjalankan beberapa tugas dalam periode waktu yang sama. Tujuannya agar program tidak menunggu satu pekerjaan selesai sebelum mulai pekerjaan lain.

Contoh sehari-hari: memasak air sambil memotong sayur. Dua pekerjaan berjalan bersamaan, jadi makan lebih cepat siap.

Di Python ada beberapa cara mencapai ini: **threading**, **multiprocessing**, dan **asynchronous** (`asyncio`). Pilihan yang tepat bergantung pada jenis tugasnya.

Daftar materi ada di [00INDEX.md](./00INDEX.md).

## Concurrency vs. Parallelism

| Istilah | Arti | Contoh |
| --- | --- | --- |
| **Concurrency** | Beberapa tugas berjalan bergantian, terlihat bersamaan | Satu barista melayani tiga pesanan dengan bergantian |
| **Parallelism** | Beberapa tugas benar-benar jalan di saat yang sama | Tiga barista, tiga pesanan |

Concurrency membutuhkan *scheduling* (mengatur giliran). Parallelism membutuhkan beberapa inti CPU.

## Tiga Pendekatan Utama

| Cara | Modul | Cocok untuk | Terkena GIL? |
| --- | --- | --- | --- |
| **Threading** | `threading` | Tugas I/O (network, file, database) | Ya |
| **Multiprocessing** | `multiprocessing` | Tugas berat CPU (hitungan, olah data) | Tidak |
| **Asynchronous** | `asyncio` | Banyak koneksi I/O sekaligus | Tidak perlu thread |

```python
# Threading: banyak thread, satu proses
import threading


def tugas(nama):
    print(f"Jalan: {nama}")


t1 = threading.Thread(target=tugas, args=("A",))
t2 = threading.Thread(target=tugas, args=("B",))
t1.start(); t2.start()
t1.join(); t2.join()          # tunggu selesai
```

```python
# Multiprocessing: banyak proses, banyak inti CPU
from multiprocessing import Process


def hitung(n):
    print(f"Total: {sum(range(n))}")


if __name__ == "__main__":
    p = Process(target=hitung, args=(100_000,))
    p.start()
    p.join()
```

```python
# Asyncio: satu thread, banyak tugas menunggu
import asyncio


async def ambil(nama):
    await asyncio.sleep(0.1)      # tiruan operasi I/O
    print(f"Selesai: {nama}")


async def main():
    await asyncio.gather(ambil("A"), ambil("B"))


asyncio.run(main())
```

## GIL (Global Interpreter Lock)

**GIL** adalah mekanisme di CPython yang mengizinkan hanya satu thread menjalankan kode Python pada satu waktu.

Akibatnya:

* **Threading** tidak mempercepat tugas berat CPU. Thread bergantian memakai GIL.
* **Threading** tetap berguna untuk tugas I/O, karena saat menunggu (network/file) thread lain bisa jalan.
* **Multiprocessing** punya GIL sendiri di tiap proses, jadi benar-benar paralel di banyak inti.

## I/O-bound vs. CPU-bound

Cara memilih pendekatan dimulai dari jenis tugas:

| Jenis tugas | Contoh | Pilihan |
| --- | --- | --- |
| **I/O-bound** | Request HTTP, baca file, query database, `sleep` | Threading atau asyncio |
| **CPU-bound** | Hitungan matematika, olah gambar, enkripsi | Multiprocessing |

Aturan praktis:

1. Tugas banyak menunggu → **asyncio** (paling ringan) atau **threading**.
2. Tugas banyak menghitung → **multiprocessing**.
3. Tidak yakin → ukur dulu. Jalankan versi biasa, lalu bandingkan waktunya.

## Operator `@` dan Decorator

Materi ini akan sering memakai decorator seperti `@app.route` atau `@asyncio.coroutine` (lama). Dasar-dasarnya dibahas di [Decorators](../01Data&Algorithm/Next/04Decorators.md) dan [Context Manager](../08ContextManager/ContextManager.md).

## Isi Folder Ini

| Materi | Arti |
| --- | --- |
| [00INTRO.md](./00INTRO.md) | Pengenalan concurrency (halaman ini) |
| `Threading.md` | Thread dan `threading` |
| `MultiProcessing.md` | Proses dan `multiprocessing` |
| `GIL.md` | Global Interpreter Lock |
| [Asynchrony.md](./Asynchrony.md) | Dasar `asyncio` |
| `Environments/` | `pyenv`, `Pipenv`, `virtualenv` |

## Kesalahan yang Sering Terjadi

* **Mengira threading membuat tugas CPU lebih cepat** → GIL membatasi. Pakai multiprocessing.
* **Memakai multiprocessing untuk tugas I/O kecil** → biaya membuat proses lebih mahal daripada manfaatnya.
* **Memakai `time.sleep()` di dalam `async def`** → memblokir seluruh event loop. Pakai `await asyncio.sleep()`.
* **Lupa `join()` pada thread/proses** → program selesai sebelum pekerjaan selesai.
* **Mengubah data yang sama dari banyak thread tanpa lock** → hasil tidak konsisten (*race condition*). Pakai `threading.Lock`.
* **Mengira `asyncio` otomatis paralel di banyak inti** → asyncio concurrency dalam satu thread. Untuk CPU, pakai `ProcessPoolExecutor`.
* **Menjalankan banyak proses di Windows tanpa `if __name__ == "__main__":`** → multiprocessing gagal saat spawn. Selalu bungkus dengan pengecekan itu.
* **Mencampur asyncio dan thread sembarangan** → gunakan `asyncio.to_thread()` atau `run_in_executor()` jika perlu memanggil kode sinkron.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
