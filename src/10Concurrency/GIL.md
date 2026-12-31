# GIL

**GIL** (*Global Interpreter Lock*) adalah mekanisme di CPython yang mengizinkan **hanya satu thread** menjalankan kode Python pada satu waktu.

GIL dibuat untuk keamanan manajemen memori CPython. Akibatnya, program yang memakai banyak thread tidak otomatis lebih cepat untuk tugas berat CPU.

Contoh lengkap yang bisa langsung dijalankan ada di [GIL.py](./GIL.py). Daftar materi ada di [00INDEX.md](./00INDEX.md).

## Apa Itu GIL?

Bayangkan satu dapur dengan satu kompor. Tiga koki (thread) boleh masuk, tetapi hanya satu yang bisa memasak di kompor pada satu waktu. Koki lain menunggu giliran.

| Istilah | Arti |
| --- | --- |
| **Thread** | Jalur eksekusi di dalam satu proses |
| **Proses** | Program berjalan dengan memori dan GIL sendiri |
| **GIL** | Kunci yang membatasi satu thread Python aktif pada satu waktu |
| **CPython** | Implementasi Python bawaan (`python.org`) |
| **Switch interval** | Jeda antar pergantian thread (default 5 ms) |

## Mengamati GIL

```python
import multiprocessing
import sys

print(sys.implementation.name)          # cpython
print(sys.getswitchinterval())          # 0.005
print(multiprocessing.cpu_count())      # jumlah CPU logis
```

GIL ada di CPython. PyPy juga punya GIL. Implementasi lain (Jython, IronPython) tidak punya GIL, tetapi kurang populer.

## Dampak GIL pada CPU-bound

Tugas **CPU-bound** banyak menghitung dan hampir tidak menunggu.

```python
import time
import threading


def kerja_cpu(n):
    total = 0
    for i in range(n):
        total += i * i
    return total


N = 4_000_000

# Acuan: satu thread menjalankan dua tugas berurutan
awal = time.perf_counter()
kerja_cpu(N)
kerja_cpu(N)
print(f"1 thread: {time.perf_counter() - awal:.3f} detik")

# Dua thread
awal = time.perf_counter()
t1 = threading.Thread(target=kerja_cpu, args=(N,))
t2 = threading.Thread(target=kerja_cpu, args=(N,))
t1.start(); t2.start()
t1.join(); t2.join()
print(f"2 thread: {time.perf_counter() - awal:.3f} detik")
```

Dua thread dengan tugas CPU tidak lebih cepat, bahkan bisa lebih lambat karena biaya berpindah thread. GIL memaksa mereka bergantian.

Solusinya: **multiprocessing**. Setiap proses punya GIL sendiri.

```python
import multiprocessing


def kerja_cpu(n):
    total = 0
    for i in range(n):
        total += i * i
    return total


if __name__ == "__main__":
    with multiprocessing.Pool(processes=2) as pool:
        hasil = pool.map(kerja_cpu, [4_000_000, 4_000_000])
    print(sum(hasil))
```

| Pendekatan | Hasil untuk CPU-bound | Alasan |
| --- | --- | --- |
| 1 thread, berurutan | Acuan | — |
| Beberapa thread | Tidak lebih cepat | Berbagi satu GIL |
| Beberapa proses | Lebih cepat (jika ada banyak inti) | GIL terpisah per proses |

Angka waktu di mesin berbeda bisa berbeda. Jalankan `GIL.py` untuk melihat hasil di mesinmu.

## Mengapa Threading Masih Berguna?

Saat thread menunggu **I/O** (jaringan, file, `sleep`), CPython **melepas GIL**. Thread lain lalu boleh jalan.

```python
import threading
import time


def kerja_io(n):
    time.sleep(n)          # tiruan menunggu I/O


awal = time.perf_counter()
t1 = threading.Thread(target=kerja_io, args=(0.15,))
t2 = threading.Thread(target=kerja_io, args=(0.15,))
t1.start(); t2.start()
t1.join(); t2.join()
print(f"waktu: {time.perf_counter() - awal:.3f} detik")   # sekitar 0.15
```

Jadi:

| Jenis tugas | Threading membantu? | Pilihan lebih baik |
| --- | --- | --- |
| CPU-bound (hitungan, olah data) | Tidak | `multiprocessing`, `ProcessPoolExecutor` |
| I/O-bound (network, file, database) | Ya | `threading`, `asyncio`, `ThreadPoolExecutor` |

## GIL Bukan Pengganti Lock

GIL tidak membuat semua operasi aman. Operasi yang terdiri dari beberapa langkah tetap bisa saling menimpa (*race condition*).

```python
import threading

counter = {"nilai": 0}
lock = threading.Lock()


def tambah():
    for _ in range(10_000):
        with lock:                      # aman
            counter["nilai"] += 1
```

Tanpa `lock`, hasil akhir bisa kurang dari `20000`. Selalu pakai `Lock` (atau hindari data bersama, atau pakai `Queue`) saat banyak thread mengubah data yang sama.

## Ringkasan Cepat

| Pertanyaan | Jawaban singkat |
| --- | --- |
| Apa itu GIL? | Kunci satu thread Python aktif di satu waktu |
| Berpengaruh ke threading CPU? | Ya, threading tidak paralel untuk CPU |
| Berpengaruh ke asyncio? | Tidak, asyncio berjalan di satu thread |
| Berpengaruh ke multiprocessing? | Tidak, tiap proses punya GIL sendiri |
| Perlu Lock? | Ya, untuk data bersama antar thread |
| Cara cek jeda GIL? | `sys.getswitchinterval()` |

## Python 3.13+ Free-Threaded

Mulai Python 3.13 ada build eksperimental **free-threaded** (*no-GIL*). Build ini memungkinkan beberapa thread menjalankan Python tanpa GIL, tetapi:

* harus memakai build khusus free-threaded,
* belum semua library pihak ketiga siap,
* performa satu thread bisa sedikit lebih lambat.

Untuk semua versi Python standar, anggap GIL tetap ada.

## Kapan Pakai Apa?

| Kebutuhan | Pilihan |
| --- | --- |
| Hitungan berat dan banyak inti | `multiprocessing`, `ProcessPoolExecutor` |
| Banyak request HTTP atau query database | `asyncio` atau `threading` |
| Script ringan dan sederhana | Sinkron biasa |
| Data bersama antar thread | `Lock`, `Queue`, atau hindari berbagi |

## Kesalahan yang Sering Terjadi

* **Mengira threading mempercepat perhitungan** → GIL membatasi. Pakai multiprocessing.
* **Memakai multiprocessing untuk tugas I/O kecil** → biaya membuat proses lebih mahal daripada manfaatnya.
* **Mengira GIL membuat kode otomatis aman** → operasi beberapa langkah tetap perlu `Lock`.
* **Lupa `if __name__ == "__main__":` saat memakai multiprocessing** → gagal saat spawn (Windows/macOS, dan forkserver di Linux).
* **Mengira asyncio punya banyak thread** → asyncio concurrency dalam satu thread, jadi GIL tidak jadi masalah, tetapi tugas CPU tetap menahan event loop.
* **Mengukur performa sekali jalan** → waktu bisa berubah karena beban mesin. Ukur beberapa kali.
* **Mengandalkan free-threaded build untuk produksi tanpa uji** → masih eksperimental dan library belum tentu siap.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
