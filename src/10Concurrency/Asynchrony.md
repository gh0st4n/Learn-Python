# Asynchrony

**Asynchrony** (pemrograman asinkron) adalah cara menjalankan banyak tugas tanpa menunggu satu per satu. Saat satu tugas menunggu (misalnya menunggu respons jaringan), tugas lain bisa berjalan.

Di Python, asynchrony memakai modul bawaan **`asyncio`** dengan kata kunci `async` dan `await`.

Contoh lengkap yang bisa langsung dijalankan ada di [Asynchrony.py](./Asynchrony.py). Daftar materi ada di [00INDEX.md](./00INDEX.md).

## Sinkron vs. Asinkron

| Aspek | Sinkron | Asinkron |
| --- | --- | --- |
| Urutan | Satu tugas selesai, baru mulai berikutnya | Tugas bisa menunggu tanpa memblokir yang lain |
| Menunggu I/O | Program berhenti (`time.sleep`) | Memberi giliran (`await asyncio.sleep`) |
| Jumlah tugas | Sedikit, sederhana | Banyak koneksi sekaligus |
| Contoh | Script sederhana | Web server, scraper, chat |

## Coroutine: `async def` dan `await`

```python
import asyncio


async def halo(nama):
    await asyncio.sleep(0)        # tiruan operasi I/O
    return f"Halo, {nama}!"


print(asyncio.run(halo("Andi")))  # Halo, Andi!
```

| Istilah | Arti |
| --- | --- |
| `async def` | Mendefinisikan *coroutine function* |
| *coroutine* | Objek hasil pemanggilan `async def`, belum berjalan sampai di-`await` |
| `await` | Menunggu coroutine lain selesai, sambil memberi giliran tugas lain |
| `asyncio.run(...)` | Pintu masuk: membuat event loop, menjalankan, lalu menutup |
| *event loop* | Pengatur giliran semua tugas async |

Aturan: `await` hanya boleh dipakai di dalam `async def`.

## Menjalankan Bersamaan: `gather`

```python
import asyncio


async def ambil(nama, jeda):
    await asyncio.sleep(jeda)
    return nama


async def main():
    hasil = await asyncio.gather(
        ambil("A", 0.02),
        ambil("B", 0.02),
        ambil("C", 0.02),
    )
    print(hasil)                  # ['A', 'B', 'C']


asyncio.run(main())
```

Tiga tugas tidur bersamaan, jadi total waktunya sekitar `0.02` detik, bukan `0.06` detik. Urutan hasil `gather` tetap sesuai urutan input.

## `create_task` dan `TaskGroup`

`asyncio.create_task()` menjalankan coroutine di belakang dan mengembalikan `Task`.

```python
async def main():
    t1 = asyncio.create_task(ambil("A", 0.01))
    t2 = asyncio.create_task(ambil("B", 0.01))
    hasil = await asyncio.gather(t1, t2)
    print(hasil)
```

`asyncio.TaskGroup` (Python 3.11+) mengelompokkan tugas. Jika satu tugas error, tugas lain dibatalkan.

```python
import asyncio


async def main():
    async with asyncio.TaskGroup() as tg:
        t1 = tg.create_task(ambil("A", 0.01))
        t2 = tg.create_task(ambil("B", 0.01))
    print([t1.result(), t2.result()])
```

| Cara | Karakter |
| --- | --- |
| `await coroutine` | Satu per satu (berurutan) |
| `await gather(...)` | Semua jalan bersamaan, hasil berupa list |
| `create_task(...)` | Mulai duluan, ditunggu belakangan |
| `TaskGroup` | Bersamaan + pembatalan otomatis saat ada error |

## Timeout

`asyncio.wait_for()` dan `asyncio.timeout()` (Python 3.11+) membatasi waktu tunggu.

```python
import asyncio


async def main():
    try:
        await asyncio.wait_for(lambat(), timeout=0.05)
    except TimeoutError:
        print("kena timeout")


async def main_modern():
    try:
        async with asyncio.timeout(0.05):
            await lambat()
    except TimeoutError:
        print("kena timeout")
```

## Queue: Produsen dan Konsumen

`asyncio.Queue` adalah antrean aman untuk async. Satu tugas mengisi, tugas lain mengambil.

```python
import asyncio


async def produsen(queue, data):
    for item in data:
        await asyncio.sleep(0)
        await queue.put(item)
    await queue.put(None)           # tanda selesai


async def konsumen(queue):
    hasil = []
    while True:
        item = await queue.get()
        if item is None:
            break
        hasil.append(item)
    return hasil


async def main():
    queue = asyncio.Queue()
    p = asyncio.create_task(produsen(queue, [1, 2, 3]))
    k = asyncio.create_task(konsumen(queue))
    await p
    print(await k)                  # [1, 2, 3]


asyncio.run(main())
```

`await queue.get()` menunggu tanpa memblokir tugas lain sampai ada data. Berguna untuk web scraper, worker, dan pipeline data.

## Async Iterator dan Async Context Manager

```python
class Hitung:
    def __init__(self, batas):
        self.batas = batas
        self.i = 0

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.i >= self.batas:
            raise StopAsyncIteration
        self.i += 1
        return self.i


async def main():
    async for angka in Hitung(3):
        print(angka)                # 1, 2, 3
```

```python
class Koneksi:
    async def __aenter__(self):
        print("buka koneksi")
        return self

    async def __aexit__(self, exc_type, exc, tb):
        print("tutup koneksi")
        return False


async def main():
    async with Koneksi() as k:
        print("pakai koneksi")
```

Async generator versi ringkas:

```python
async def hitung_gen(batas):
    for i in range(1, batas + 1):
        await asyncio.sleep(0)
        yield i


async def main():
    hasil = [x async for x in hitung_gen(3)]
    print(hasil)                    # [1, 2, 3]
```

## `asyncio.to_thread`: Memanggil Kode Blocking

Library lama belum tentu async. Jika harus memanggil fungsi sinkron, jalankan lewat `asyncio.to_thread()` agar tidak memblokir event loop.

```python
import asyncio
import time


def kerja_blocking(n):
    time.sleep(0.01)
    return n * n


async def main():
    a, b = await asyncio.gather(
        asyncio.to_thread(kerja_blocking, 3),
        asyncio.to_thread(kerja_blocking, 4),
    )
    print(a, b)                     # 9 16


asyncio.run(main())
```

## Library Async Populer

| Library | Kegunaan |
| --- | --- |
| `aiohttp` | Client dan server HTTP async |
| `httpx` | Client HTTP dengan dukungan async |
| `asyncpg` | Driver PostgreSQL async |
| `aiosqlite` | Driver SQLite async |
| `aiofiles` | Baca/tulis file async |
| `asyncio.Queue` | Antrean antar tugas |

## Kapan Pakai Asyncio?

| Kebutuhan | Pilihan |
| --- | --- |
| Banyak request HTTP sekaligus | Asyncio + `httpx`/`aiohttp` |
| Chat, WebSocket, server real-time | Asyncio |
| Banyak koneksi database | Asyncio + driver async |
| Tugas berat CPU | Multiprocessing |
| Script kecil dan sederhana | Sinkron biasa |

## Kesalahan yang Sering Terjadi

* **Memakai `time.sleep()` di dalam `async def`** → memblokir seluruh event loop. Pakai `await asyncio.sleep()`.
* **Memanggil coroutine tanpa `await`** → tidak terjadi apa-apa, coroutine tidak jalan.
* **Memakai `await` di luar `async def`** → `SyntaxError`.
* **Memanggil `asyncio.run()` dua kali di event loop yang sama** → error. Biasanya cukup satu `asyncio.run()` di pintu masuk.
* **Tidak menunggu `create_task()`** → tugas dibatalkan saat loop selesai. Simpan referensi lalu `await`/`gather`.
* **Memakai `asyncio.gather()` tanpa `return_exceptions=True`** → satu error menggagalkan hasil, error lain tidak terlihat.
* **Memakai library blocking (driver database lama, `requests`) di coroutine** → event loop tertahan. Cari versi async atau bungkus dengan `asyncio.to_thread()`.
* **Mengira asyncio otomatis paralel di banyak inti** → asyncio concurrency dalam satu thread. Untuk CPU, pakai `ProcessPoolExecutor`.
* **Mencampur kode async dengan kode sinkron tanpa jembatan** → gunakan `asyncio.to_thread()` atau `run_in_executor()`.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
