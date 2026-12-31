# Multiprocessing

**Multiprocessing** adalah cara menjalankan beberapa **proses** Python sekaligus. Setiap proses punya memori dan GIL sendiri, jadi tugas berat CPU bisa benar-benar paralel di banyak inti.

Berbeda dengan threading yang berbagi satu GIL, multiprocessing tidak terhambat GIL. Konsekuensinya, data antar proses tidak otomatis dibagi, jadi perlu `Queue`, `Pipe`, atau shared memory.

Contoh lengkap yang bisa langsung dijalankan ada di [MultiProcessing.py](./MultiProcessing.py). Daftar materi ada di [00INDEX.md](./00INDEX.md).

## Threading vs. Multiprocessing

| Aspek | Threading | Multiprocessing |
| --- | --- | --- |
| Unit | Thread (dalam satu proses) | Proses terpisah |
| GIL | Satu GIL bersama | GIL sendiri per proses |
| Memori | Dibagi (perlu Lock) | Terpisah |
| Biaya membuat | Murah | Mahal (startup proses) |
| Cocok untuk | I/O-bound | CPU-bound |
| Modul | `threading` | `multiprocessing` |

## Process: Proses Dasar

```python
import multiprocessing


def kerja(nama):
    print(f"Jalan di proses: {nama}")


if __name__ == "__main__":
    p = multiprocessing.Process(target=kerja, args=("A",))
    p.start()          # mulai proses
    p.join()           # tunggu selesai
    print("exitcode:", p.exitcode)
```

| Method / atribut | Fungsi |
| --- | --- |
| `Process(target=..., args=...)` | Siapkan proses baru |
| `start()` | Jalankan proses |
| `join()` | Tunggu proses selesai |
| `is_alive()` | Cek masih jalan |
| `pid` | ID proses |
| `exitcode` | `0` berarti sukses |
| `terminate()` | Hentikan paksa |

## Mengirim Hasil: Queue

Nilai yang dikembalikan fungsi di proses lain tidak kembali otomatis. Pakai `Queue`.

```python
import multiprocessing


def tugas(data, queue):
    queue.put(sum(x * x for x in data))


if __name__ == "__main__":
    q = multiprocessing.Queue()
    p = multiprocessing.Process(target=tugas, args=(range(1, 6), q))
    p.start()
    p.join()
    print(q.get())          # 55
```

## Pool: Banyak Worker

`Pool` mengelola kumpulan proses worker. Paling sering dipakai untuk tugas CPU-bound.

```python
import multiprocessing


def kerja_cpu(n):
    total = 0
    for i in range(n):
        total += i * i
    return total


if __name__ == "__main__":
    with multiprocessing.Pool(processes=2) as pool:
        hasil = pool.map(kerja_cpu, [2_500_000, 2_500_000])
    print(sum(hasil))
```

| Method | Kegunaan |
| --- | --- |
| `pool.map(f, data)` | Satu argumen per item, hasil urut |
| `pool.starmap(f, [(a, b), ...])` | Banyak argumen per item |
| `pool.apply_async(f, args)` | Satu tugas async, hasil lewat `.get()` |
| `pool.imap(f, data)` | Seperti `map` tapi hasil bertahap |
| `pool.close()` + `pool.join()` | Tutup pool, tunggu selesai |

Pakai `with` agar pool otomatis ditutup.

## ProcessPoolExecutor

`concurrent.futures.ProcessPoolExecutor` punya API mirip `ThreadPoolExecutor`. Cocok jika nanti ingin ganti antara thread dan proses.

```python
from concurrent.futures import ProcessPoolExecutor


def kerja_kuadrat(n):
    return n * n


if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=2) as executor:
        hasil = list(executor.map(kerja_kuadrat, [1, 2, 3, 4]))
    print(hasil)              # [1, 4, 9, 16]
```

```python
from concurrent.futures import ProcessPoolExecutor, as_completed


def kerja_kuadrat(n):
    return n * n


if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=2) as executor:
        futures = [executor.submit(kerja_kuadrat, i) for i in range(4)]
        for fut in as_completed(futures):
            print(fut.result())
```

## Komunikasi: Queue vs. Pipe

```python
import multiprocessing


def kirim_pipe(conn, data):
    conn.send(sum(data))
    conn.close()


if __name__ == "__main__":
    parent_conn, child_conn = multiprocessing.Pipe()
    p = multiprocessing.Process(target=kirim_pipe, args=(child_conn, [1, 2, 3, 4]))
    p.start()
    child_conn.close()               # tutup ujung yang tidak dipakai di sini
    print(parent_conn.recv())        # 10
    parent_conn.close()
    p.join()
```

| Alat | Sifat | Kapan dipakai |
| --- | --- | --- |
| `Queue` | Banyak pengirim, aman untuk banyak proses | Banyak worker, antrean hasil |
| `Pipe` | Dua ujung | Komunikasi dua proses |
| `Manager` | Objek Python bersama lewat proxy | Data kompleks, lebih lambat |
| `Value` / `Array` | Angka/array di memori bersama | Hitungan atau buffer kecil |

## Shared Memory: Value, Array, Lock

`Value` dan `Array` menyimpan data di memori bersama. Tetap butuh `Lock` saat menulis.

```python
import multiprocessing


def tambah(nilai, lock, jumlah):
    for _ in range(jumlah):
        with lock:
            nilai.value += 1


if __name__ == "__main__":
    nilai = multiprocessing.Value("i", 0)
    lock = multiprocessing.Lock()
    proses = [
        multiprocessing.Process(target=tambah, args=(nilai, lock, 2_000))
        for _ in range(2)
    ]
    for pr in proses:
        pr.start()
    for pr in proses:
        pr.join()
    print(nilai.value)       # 4000
```

Kode tipe umum: `"i"` (int), `"d"` (double/float), `"b"` (signed char).

## Metode Start

| Metode | Platform | Sifat |
| --- | --- | --- |
| `fork` | Linux/macOS | Cepat, mewarisi memori |
| `spawn` | Windows, macOS, default | Bersih, mulai interpreter baru |
| `forkserver` | Beberapa Linux | Proses server bersih |

```python
import multiprocessing

print(multiprocessing.get_start_method())        # fork / spawn / forkserver
```

Karena `spawn` mulai interpreter baru dan mengimpor ulang modul utama, **selalu** bungkus kode multiprocessing dengan:

```python
if __name__ == "__main__":
    main()
```

Tanpa itu, proses anak akan menjalankan ulang program dari awal.

## Kapan Pakai Multiprocessing?

| Kebutuhan | Pilihan |
| --- | --- |
| Hitungan berat di banyak inti | `multiprocessing.Pool`, `ProcessPoolExecutor` |
| Olah gambar/data besar per file | `ProcessPoolExecutor` |
| Banyak request HTTP | `threading` atau `asyncio` |
| Script kecil dan cepat selesai | Sinkron biasa |

Biaya membuat proses relatif mahal. Untuk tugas yang selesai dalam milidetik, multiprocessing bisa lebih lambat daripada kode biasa.

## Kesalahan yang Sering Terjadi

* **Lupa `if __name__ == "__main__":`** → di Windows/macOS (dan forkserver Linux) program dijalankan ulang tanpa henti atau error.
* **Mengirim data yang tidak bisa di-pickle** → `PicklingError`. Fungsi target harus di level atas modul, bukan fungsi lokal/lambda.
* **Mencoba mengubah variabel global biasa dari proses anak** → perubahan tidak kembali ke proses induk. Pakai `Queue`, `Pipe`, `Value`, atau `Array`.
* **Lupa `join()`** → program induk selesai sebelum worker menyelesaikan pekerjaan.
* **Lupa `close()`/`with` pada pool** → worker menggantung dan program tidak keluar.
* **Memakai multiprocessing untuk tugas I/O kecil** → biaya proses lebih mahal dari manfaatnya.
* **Terlalu banyak proses** → lebih banyak dari jumlah inti CPU justru memperlambat. Mulai dari jumlah inti.
* **Memakai `Pool` di dalam fungsi yang diimpor saat spawn** → hati-hati, bisa terjadi pemanggilan berulang. Taruh pembuatan pool di dalam `if __name__ == "__main__":`.
* **Menutup ujung Pipe yang salah** → `OSError: handle is closed` atau `BrokenPipeError`. Tutup hanya ujung yang tidak dipakai.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
