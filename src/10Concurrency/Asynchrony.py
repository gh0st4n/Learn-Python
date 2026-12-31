"""
Asynchrony.py — contoh kode untuk catatan src/10Concurrency/Asynchrony.md

Mencakup: coroutine dan asyncio.run, sleep, gather, create_task,
TaskGroup, timeout, Queue, async iterator, async context manager,
dan asyncio.to_thread.

Semua contoh memakai asyncio bawaan Python (tidak perlu package tambahan).

Jalankan:
    python3 "src/10Concurrency/Asynchrony.py"
"""

import asyncio
import time


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


# =========================================================
# 1. Coroutine dan asyncio.run
# =========================================================
judul("1. Coroutine dan asyncio.run")

async def halo(nama):
    """async def membuat coroutine function."""
    await asyncio.sleep(0)          # tiruan operasi I/O
    return f"Halo, {nama}!"


hasil = asyncio.run(halo("Andi"))
print("hasil coroutine :", hasil)


# =========================================================
# 2. Sequential vs concurrent: gather
# =========================================================
judul("2. Sequential vs Concurrent (gather)")

async def ambil(nama, jeda):
    await asyncio.sleep(jeda)
    return nama


async def urut():
    """Satu per satu: jeda ditambahkan."""
    return [
        await ambil("A", 0.02),
        await ambil("B", 0.02),
        await ambil("C", 0.02),
    ]


async def bersamaan():
    """Bersamaan: semua tidur sekaligus."""
    return await asyncio.gather(
        ambil("A", 0.02),
        ambil("B", 0.02),
        ambil("C", 0.02),
    )


awal = time.perf_counter()
hasil_urut = asyncio.run(urut())
waktu_urut = time.perf_counter() - awal

awal = time.perf_counter()
hasil_bersama = asyncio.run(bersamaan())
waktu_bersama = time.perf_counter() - awal

print("sequential      :", hasil_urut, f"(~{waktu_urut:.3f} detik)")
print("gather          :", hasil_bersama, f"(~{waktu_bersama:.3f} detik)")
print("gather lebih cepat:", waktu_bersama < waktu_urut)
print("urutan hasil gather tetap sesuai urutan input")


# =========================================================
# 3. create_task: jalan di belakang, tunggu nanti
# =========================================================
judul("3. create_task")

async def demo_task():
    t1 = asyncio.create_task(ambil("tugas-1", 0.01))
    t2 = asyncio.create_task(ambil("tugas-2", 0.01))
    print("tugas dibuat    :", t1.get_name() != "", t2.get_name() != "")
    hasil = await asyncio.gather(t1, t2)
    return hasil


print("hasil task      :", asyncio.run(demo_task()))


# =========================================================
# 4. TaskGroup: menunggu sekelompok tugas
# =========================================================
judul("4. TaskGroup")

async def demo_taskgroup():
    hasil = []
    async with asyncio.TaskGroup() as tg:
        t1 = tg.create_task(ambil("A", 0.01))
        t2 = tg.create_task(ambil("B", 0.01))
    hasil = [t1.result(), t2.result()]
    return hasil


print("hasil TaskGroup :", asyncio.run(demo_taskgroup()))
print("keunggulan      : jika satu tugas error, tugas lain dibatalkan")


# =========================================================
# 5. Timeout
# =========================================================
judul("5. Timeout")

async def lambat():
    await asyncio.sleep(1)
    return "selesai"


async def demo_timeout():
    try:
        await asyncio.wait_for(lambat(), timeout=0.05)
    except TimeoutError:
        return "kena timeout"
    return "tidak timeout"


print("wait_for        :", asyncio.run(demo_timeout()))

async def demo_timeout_modern():
    try:
        async with asyncio.timeout(0.05):
            await lambat()
    except TimeoutError:
        return "kena timeout"
    return "tidak timeout"


print("asyncio.timeout :", asyncio.run(demo_timeout_modern()))


# =========================================================
# 6. Queue: produsen dan konsumen
# =========================================================
judul("6. Queue Produsen-Konsumen")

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
        queue.task_done()
    return hasil


async def demo_queue():
    queue = asyncio.Queue()
    p = asyncio.create_task(produsen(queue, [1, 2, 3, 4, 5]))
    k = asyncio.create_task(konsumen(queue))
    await p
    return await k


print("isi queue       :", asyncio.run(demo_queue()))


# =========================================================
# 7. Async iterator dan async context manager
# =========================================================
judul("7. Async Iterator dan Async Context Manager")

class Hitung:
    """Async iterator: dipakai dengan async for."""

    def __init__(self, batas):
        self.batas = batas
        self.i = 0

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.i >= self.batas:
            raise StopAsyncIteration
        await asyncio.sleep(0)
        self.i += 1
        return self.i


class Koneksi:
    """Async context manager: dipakai dengan async with."""

    async def __aenter__(self):
        await asyncio.sleep(0)
        print("  buka koneksi")
        return self

    async def __aexit__(self, exc_type, exc, tb):
        await asyncio.sleep(0)
        print("  tutup koneksi")
        return False


async def demo_async_iter():
    data = []
    async for angka in Hitung(3):
        data.append(angka)
    return data


async def demo_async_with():
    async with Koneksi() as k:
        print("  pakai koneksi:", type(k).__name__)


print("async for       :", asyncio.run(demo_async_iter()))
print("async with      :")
asyncio.run(demo_async_with())

# Async generator versi ringkas
async def hitung_gen(batas):
    for i in range(1, batas + 1):
        await asyncio.sleep(0)
        yield i


async def demo_async_gen():
    return [x async for x in hitung_gen(3)]


print("async generator :", asyncio.run(demo_async_gen()))


# =========================================================
# 8. asyncio.to_thread: memanggil kode blocking
# =========================================================
judul("8. asyncio.to_thread")

def kerja_blocking(n):
    """Fungsi sinkron biasa, misal baca file atau library lama."""
    time.sleep(0.01)
    return n * n


async def demo_to_thread():
    a, b = await asyncio.gather(
        asyncio.to_thread(kerja_blocking, 3),
        asyncio.to_thread(kerja_blocking, 4),
    )
    return a, b


print("hasil to_thread :", asyncio.run(demo_to_thread()))


# =========================================================
# 9. Sinkron vs Asinkron singkat
# =========================================================
judul("9. Sinkron vs Asinkron")

print("Sinkron  : time.sleep() menahan seluruh program")
print("Asinkron : await asyncio.sleep() memberi giliran tugas lain")
print()
print("Aturan penting:")
print("  - async def hanya boleh berisi await, async for, async with")
print("  - jangan pakai time.sleep() / request blocking di dalam async def")
print("  - asyncio.run() dipanggil sekali di pintu masuk program")
print("  - semua kode async harus berada di dalam event loop")
