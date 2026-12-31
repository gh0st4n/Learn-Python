"""
GIL.py — contoh kode untuk catatan src/10Concurrency/GIL.md

Mencakup: pengamatan GIL, tugas CPU-bound dengan threading vs
multiprocessing, tugas I/O-bound dengan threading, Lock untuk data
bersama, dan catatan Python 3.13+ free-threaded.

Semua contoh memakai standard library (tidak perlu package tambahan).

Jalankan:
    python3 "src/10Concurrency/GIL.py"

Catatan: angka waktu bisa berbeda tergantung CPU dan beban mesin.
"""

import multiprocessing
import sys
import threading
import time


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


def kerja_cpu(n):
    """Hitung jumlah kuadrat 0..n-1 (tugas berat CPU)."""
    total = 0
    for i in range(n):
        total += i * i
    return total


def kerja_io(n):
    time.sleep(n)          # tiruan menunggu jaringan/file
    return n


def demo_threading_cpu(n):
    hasil = [None, None]

    def jalankan(idx):
        hasil[idx] = kerja_cpu(n)

    awal = time.perf_counter()
    t1 = threading.Thread(target=jalankan, args=(0,))
    t2 = threading.Thread(target=jalankan, args=(1,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    return sum(hasil), time.perf_counter() - awal


def demo_process_cpu(n):
    awal = time.perf_counter()
    with multiprocessing.Pool(processes=2) as pool:
        hasil = pool.map(kerja_cpu, [n, n])
    return sum(hasil), time.perf_counter() - awal


def demo_io_threading():
    awal = time.perf_counter()
    t1 = threading.Thread(target=kerja_io, args=(0.15,))
    t2 = threading.Thread(target=kerja_io, args=(0.15,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    return time.perf_counter() - awal


def demo_lock():
    counter = {"nilai": 0}
    lock = threading.Lock()

    def tambah():
        for _ in range(10_000):
            with lock:
                counter["nilai"] += 1

    t1 = threading.Thread(target=tambah)
    t2 = threading.Thread(target=tambah)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    return counter["nilai"]


def main():
    # -----------------------------------------------------
    # 0. Informasi interpreter
    # -----------------------------------------------------
    judul("0. Informasi Interpreter")
    print("Implementasi    :", sys.implementation.name)
    print("Versi Python    :", sys.version.split()[0])
    print("Jumlah CPU logis:", multiprocessing.cpu_count())
    print("GIL switch interval:", sys.getswitchinterval())
    print()
    print("GIL ada di CPython (implementasi bawaan Python).")
    print("PyPy punya GIL juga, tetapi JIT-nya bisa mempercepat loop.")
    if sys.version_info >= (3, 13):
        print("Python 3.13+ punya build free-threaded (tanpa GIL) eksperimental.")

    # -----------------------------------------------------
    # 1. Tugas CPU-bound: acuan satu thread
    # -----------------------------------------------------
    judul("1. Tugas CPU-bound: Acuan Satu Thread")
    N = 4_000_000
    awal = time.perf_counter()
    hasil_acuan = kerja_cpu(N) + kerja_cpu(N)
    waktu_acuan = time.perf_counter() - awal
    print("hasil           :", hasil_acuan)
    print(f"waktu 1 thread  : {waktu_acuan:.3f} detik")

    # -----------------------------------------------------
    # 2. Tugas CPU-bound dengan threading
    # -----------------------------------------------------
    judul("2. CPU-bound dengan Threading (GIL)")
    hasil_thread, waktu_thread = demo_threading_cpu(N)
    print("hasil           :", hasil_thread)
    print(f"waktu 2 thread  : {waktu_thread:.3f} detik")
    print("Hasil sama dengan acuan:", hasil_thread == hasil_acuan)
    print("Thread tidak mempercepat tugas CPU karena GIL memaksa bergantian.")
    print("Bisa lebih lambat karena biaya membuat dan menukar thread.")

    # -----------------------------------------------------
    # 3. Tugas CPU-bound dengan multiprocessing
    # -----------------------------------------------------
    judul("3. CPU-bound dengan Multiprocessing (tanpa GIL bersama)")
    hasil_proc, waktu_proc = demo_process_cpu(N)
    print("hasil           :", hasil_proc)
    print(f"waktu 2 proses  : {waktu_proc:.3f} detik")
    print("Hasil sama dengan acuan:", hasil_proc == hasil_acuan)
    print("Dua proses punya GIL sendiri, jadi bisa jalan di dua inti.")

    # -----------------------------------------------------
    # 4. Tugas I/O-bound: threading tetap berguna
    # -----------------------------------------------------
    judul("4. I/O-bound dengan Threading")
    waktu_io = demo_io_threading()
    print(f"waktu 2 thread  : {waktu_io:.3f} detik")
    print("Sekitar 0.15 detik, bukan 0.30, karena sleep melepas GIL.")
    print("Saat menunggu I/O, thread lain boleh jalan.")

    # -----------------------------------------------------
    # 5. Lock untuk data bersama
    # -----------------------------------------------------
    judul("5. Lock untuk Data Bersama")
    print("counter dengan lock:", demo_lock())
    print("Tanpa lock, hasil bisa kurang dari 20000 (race condition).")
    print("GIL bukan pengganti Lock untuk operasi yang terdiri dari beberapa langkah.")

    # -----------------------------------------------------
    # 6. Ringkasan pilihan
    # -----------------------------------------------------
    judul("6. Ringkasan Pilihan")
    print("CPU-bound    -> multiprocessing / ProcessPoolExecutor")
    print("I/O-bound    -> threading / asyncio / ThreadPoolExecutor")
    print("Data bersama -> Lock, Queue, atau hindari data bersama")
    print()
    print("ThreadPoolExecutor dan ProcessPoolExecutor sama-sama punya API mirip.")
    print("Pakai ProcessPoolExecutor untuk tugas CPU, ThreadPoolExecutor untuk I/O.")


if __name__ == "__main__":
    main()
