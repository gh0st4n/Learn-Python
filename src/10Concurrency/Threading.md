# Threading

**Threading** adalah cara menjalankan beberapa **thread** di dalam satu proses. Thread berbagi memori dan GIL yang sama, jadi ringan dibuat tetapi tidak paralel untuk tugas berat CPU.

Threading cocok untuk tugas **I/O-bound**: menunggu jaringan, file, database, atau `sleep`. Saat satu thread menunggu, thread lain bisa berjalan.

Contoh lengkap yang bisa langsung dijalankan ada di [Threading.py](./Threading.py). Daftar materi ada di [00INDEX.md](./00INDEX.md).

## Thread vs. Proses

| Aspek | Thread | Proses |
| --- | --- | --- |
| Memori | Dibagi | Terpisah |
| GIL | Satu bersama | Sendiri per proses |
| Biaya membuat | Murah | Mahal |
| Cocok untuk | I/O-bound | CPU-bound |
| Modul | `threading` | `multiprocessing` |

## Thread Dasar

```python
import threading
import time


def kerja(nama, jeda):
    time.sleep(jeda)                 # tiruan operasi I/O
    print(f"Halo, {nama}!")


t1 = threading.Thread(target=kerja, args=("Andi", 0.1), name="t-1")
t2 = threading.Thread(target=kerja, args=("Budi", 0.1), name="t-2")
t1.start()
t2.start()
t1.join()
t2.join()
print("selesai")
```

| Method / atribut | Fungsi |
| --- | --- |
| `Thread(target=..., args=..., name=...)` | Siapkan thread |
| `start()` | Jalankan thread |
| `join()` | Tunggu sampai thread selesai |
| `is_alive()` | Cek masih jalan |
| `name` | Nama thread |
| `daemon=True` | Thread latar, berhenti saat program selesai |

Kedua thread tidur bersamaan, jadi total waktunya sekitar `0.1` detik, bukan `0.2` detik.

## Mengambil Hasil dari Thread

Thread tidak bisa `return` nilai ke pemanggil. Simpan hasil ke list/dict bersama atau pakai `Queue`.

```python
import threading


hasil = [None, None]


def kerja(idx, nama):
    hasil[idx] = f"Halo, {nama}!"


t1 = threading.Thread(target=kerja, args=(0, "Andi"))
t2 = threading.Thread(target=kerja, args=(1, "Budi"))
t1.start(); t2.start()
t1.join(); t2.join()
print(hasil)              # ['Halo, Andi!', 'Halo, Budi!']
```

Gunakan index berbeda per thread agar tidak saling menimpa.

## Daemon Thread

```python
import threading
import time


def latar():
    time.sleep(0.05)


td = threading.Thread(target=latar, daemon=True)
td.start()
print(td.daemon)          # True
```

Thread daemon otomatis dihentikan saat program utama selesai. Jangan dipakai untuk pekerjaan yang harus selesai (misalnya menulis file).

## Lock: Data Bersama

Banyak thread yang mengubah variabel yang sama bisa saling menimpa (*race condition*). `Lock` memastikan hanya satu thread masuk ke blok kritis.

```python
import threading


counter = {"nilai": 0}
lock = threading.Lock()


def tambah():
    for _ in range(10_000):
        with lock:
            counter["nilai"] += 1


ts = [threading.Thread(target=tambah) for _ in range(2)]
for t in ts:
    t.start()
for t in ts:
    t.join()
print(counter["nilai"])   # 20000
```

Tanpa `with lock`, hasil akhir bisa kurang dari `20000`.

## RLock: Lock yang Bisa Dipakai Ulang

```python
import threading


rlock = threading.RLock()


def luar():
    with rlock:
        dalam()


def dalam():
    with rlock:
        print("masuk dalam")
```

`RLock` mengizinkan thread yang sama masuk berkali-kali. `Lock` biasa akan *deadlock* jika thread yang sama mengambilnya dua kali.

## Semaphore: Batasi Jumlah Thread

```python
import threading
import time


sem = threading.Semaphore(2)         # maksimal 2 thread masuk


def pakai(idx):
    with sem:
        time.sleep(0.02)


ts = [threading.Thread(target=pakai, args=(i,)) for i in range(4)]
for t in ts:
    t.start()
for t in ts:
    t.join()
```

Berguna untuk membatasi jumlah koneksi database atau request HTTP.

## Event: Sinyal Antar Thread

```python
import threading


event = threading.Event()


def penunggu():
    event.wait()                     # menunggu sampai di-set
    print("terbangun")


def pemberi():
    event.set()                      # kirim sinyal


t1 = threading.Thread(target=penunggu)
t2 = threading.Thread(target=pemberi)
t1.start(); t2.start()
t1.join(); t2.join()
```

| Method | Fungsi |
| --- | --- |
| `event.wait()` | Tunggu sampai di-set |
| `event.set()` | Set sinyal, bangunkan semua penunggu |
| `event.clear()` | Kembalikan ke belum di-set |
| `event.is_set()` | Cek status |

## Barrier: Tunggu Semua Berkumpul

```python
import threading


barrier = threading.Barrier(3)


def pelari(idx):
    print(f"siap-{idx}")
    barrier.wait()                   # tunggu 3 thread sampai di sini
    print(f"jalan-{idx}")


ts = [threading.Thread(target=pelari, args=(i,)) for i in range(3)]
for t in ts:
    t.start()
for t in ts:
    t.join()
```

Semua `siap-*` muncul sebelum `jalan-*`.

## Queue: Produsen dan Konsumen

`queue.Queue` adalah antrean aman untuk banyak thread.

```python
import queue
import threading


antrean = queue.Queue()
hasil = []


def produsen():
    for item in [1, 2, 3, 4, 5]:
        antrean.put(item)
    antrean.put(None)                # tanda selesai


def konsumen():
    while True:
        item = antrean.get()
        if item is None:
            break
        hasil.append(item)
        antrean.task_done()


tp = threading.Thread(target=produsen)
tk = threading.Thread(target=konsumen)
tp.start(); tk.start()
tp.join(); tk.join()
print(hasil)              # [1, 2, 3, 4, 5]
```

| Method | Fungsi |
| --- | --- |
| `queue.put(item)` | Masukkan item |
| `queue.get()` | Ambil item (menunggu jika kosong) |
| `queue.task_done()` | Tandai item selesai diproses |
| `queue.join()` | Tunggu semua item ditandai selesai |
| `queue.qsize()` | Perkiraan jumlah item |

## ThreadPoolExecutor

`concurrent.futures.ThreadPoolExecutor` mengelola kumpulan thread tanpa membuat `Thread` manual.

```python
import time
from concurrent.futures import ThreadPoolExecutor, as_completed


def ambil(nama):
    time.sleep(0.05)
    return nama


with ThreadPoolExecutor(max_workers=3) as executor:
    hasil = list(executor.map(ambil, ["A", "B", "C"]))
print(hasil)              # ['A', 'B', 'C']

with ThreadPoolExecutor(max_workers=2) as executor:
    futures = [executor.submit(ambil, nama) for nama in ["X", "Y"]]
    for fut in as_completed(futures):
        print(fut.result())
```

| Method | Kegunaan |
| --- | --- |
| `executor.map(f, data)` | Jalankan untuk semua item, hasil urut |
| `executor.submit(f, args)` | Satu tugas, kembalikan `Future` |
| `as_completed(futures)` | Iterasi hasil sesuai yang selesai duluan |

## Kapan Pakai Threading?

| Kebutuhan | Pilihan |
| --- | --- |
| Banyak request HTTP atau query database | `Threading` / `ThreadPoolExecutor` |
| Baca/tulis banyak file | Threading |
| Hitungan berat CPU | `multiprocessing` (bukan threading) |
| Ribuan koneksi dengan overhead kecil | `asyncio` |

## Kesalahan yang Sering Terjadi

* **Mengira threading mempercepat perhitungan** → GIL membatasi. Pakai multiprocessing.
* **Lupa `join()`** → program selesai sebelum thread menyelesaikan pekerjaan.
* **Lupa `Lock` saat banyak thread menulis data yang sama** → hasil salah (*race condition*).
* **Mengambil `Lock` dua kali di thread yang sama** → *deadlock*. Pakai `RLock` jika perlu.
* **Memakai `Lock` di dalam `Lock` dengan urutan berbeda di dua thread** → bisa *deadlock*. Jaga urutan pengambilan lock.
* **Mengandalkan urutan selesai thread** → scheduler bebas memilih. Jangan menulis kode yang bergantung pada urutan kecuali lewat `Event`/`Barrier`/`Queue`.
* **Mengubah list/dict besar dari banyak thread tanpa lock** → operasi gabungan tetap perlu dilindungi.
* **Memakai daemon thread untuk pekerjaan penting** → bisa terhenti di tengah jalan. Gunakan thread biasa + `join()`.
* **Membuat thread per item dalam jumlah besar** → boros memori. Pakai `ThreadPoolExecutor`.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
