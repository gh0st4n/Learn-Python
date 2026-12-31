"""
Threading.py — contoh kode untuk catatan src/10Concurrency/Threading.md

Mencakup: Thread, start/join, daemon, Lock, RLock, Semaphore, Event,
Barrier, Queue, ThreadPoolExecutor, dan catatan GIL.

Semua contoh memakai standard library (tidak perlu package tambahan).

Jalankan:
    python3 "src/10Concurrency/Threading.py"

Catatan: urutan output antar thread dan angka waktu bisa berbeda
tergantung mesin.
"""

import queue
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


def main():
    # -----------------------------------------------------
    # 0. Informasi threading
    # -----------------------------------------------------
    judul("0. Informasi Threading")
    print("Thread aktif sekarang:", threading.active_count())
    print("Thread utama         :", threading.current_thread().name)
    print("Jumlah CPU logis     :", __import__("os").cpu_count())
    print()
    print("Thread berbagi memori dan GIL dalam satu proses.")
    print("Cocok untuk tugas I/O-bound, bukan hitungan berat CPU.")

    # -----------------------------------------------------
    # 1. Thread dasar: start dan join
    # -----------------------------------------------------
    judul("1. Thread Dasar")
    hasil = [None, None]

    def kerja(idx, nama, jeda):
        time.sleep(jeda)                 # tiruan operasi I/O
        hasil[idx] = f"Halo, {nama}!"

    awal = time.perf_counter()
    t1 = threading.Thread(target=kerja, args=(0, "Andi", 0.1), name="t-1")
    t2 = threading.Thread(target=kerja, args=(1, "Budi", 0.1), name="t-2")
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    waktu = time.perf_counter() - awal

    print("nama thread  :", t1.name, t2.name)
    print("hasil        :", hasil)
    print(f"waktu        : ~{waktu:.3f} detik (bukan ~0.200)")
    print("Dua thread menunggu bersamaan, jadi total waktu sekitar 0.1 detik.")

    # -----------------------------------------------------
    # 2. Daemon thread
    # -----------------------------------------------------
    judul("2. Daemon Thread")

    def latar():
        time.sleep(0.05)

    td = threading.Thread(target=latar, daemon=True)
    td.start()
    print("daemon?        :", td.daemon)
    print("Daemon berhenti otomatis saat thread utama selesai.")
    print("Thread biasa ditunggu sampai selesai (harus join).")
    # Tidak di-join: daemon boleh selesai atau tidak sebelum program keluar.

    # -----------------------------------------------------
    # 3. Lock: data bersama aman
    # -----------------------------------------------------
    judul("3. Lock untuk Data Bersama")
    counter = {"nilai": 0}
    lock = threading.Lock()

    def tambah_dengan_lock():
        for _ in range(10_000):
            with lock:
                counter["nilai"] += 1

    ts = [threading.Thread(target=tambah_dengan_lock) for _ in range(2)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    print("counter dengan lock:", counter["nilai"])
    print("Tanpa lock, hasil bisa kurang dari 20000 (race condition).")
    print("GIL tidak menggantikan Lock untuk operasi beberapa langkah.")

    # -----------------------------------------------------
    # 4. RLock: lock yang bisa dipakai ulang
    # -----------------------------------------------------
    judul("4. RLock")
    rlock = threading.RLock()
    urutan = []

    def luar():
        with rlock:
            urutan.append("luar-1")
            dalam()                      # thread sama masuk lagi, tidak deadlock
            urutan.append("luar-2")

    def dalam():
        with rlock:
            urutan.append("dalam")

    t = threading.Thread(target=luar)
    t.start(); t.join()
    print("urutan    :", urutan)
    print("Lock biasa akan deadlock jika thread yang sama masuk dua kali.")
    print("RLock (reentrant lock) mengizinkan hal itu.")

    # -----------------------------------------------------
    # 5. Semaphore: batasi jumlah akses bersamaan
    # -----------------------------------------------------
    judul("5. Semaphore")
    sem = threading.Semaphore(2)         # maksimal 2 thread masuk
    catatan = []
    lock_catatan = threading.Lock()

    def pakai(idx):
        with sem:
            with lock_catatan:
                catatan.append(idx)
            time.sleep(0.02)

    ts = [threading.Thread(target=pakai, args=(i,)) for i in range(4)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    print("semua masuk :", sorted(catatan))
    print("Maksimal 2 thread boleh berada di dalam blok 'with sem'.")
    print("Berguna untuk membatasi jumlah koneksi atau request.")

    # -----------------------------------------------------
    # 6. Event: sinyal antar thread
    # -----------------------------------------------------
    judul("6. Event")
    event = threading.Event()
    hasil_event = []

    def penunggu():
        event.wait()                     # menunggu sampai di-set
        hasil_event.append("terbangun")

    def pemberi():
        time.sleep(0.05)
        hasil_event.append("sinyal dikirim")
        event.set()

    t1 = threading.Thread(target=penunggu)
    t2 = threading.Thread(target=pemberi)
    t1.start(); t2.start()
    t1.join(); t2.join()
    print("urutan      :", hasil_event)
    print("event.set() membangunkan semua thread yang menunggu.")
    print("event.clear() mengembalikan ke kondisi belum di-set.")

    # -----------------------------------------------------
    # 7. Barrier: tunggu sampai sejumlah thread berkumpul
    # -----------------------------------------------------
    judul("7. Barrier")
    barrier = threading.Barrier(3)
    urutan_barrier = []
    lock_barrier = threading.Lock()

    def pelari(idx):
        with lock_barrier:
            urutan_barrier.append(f"siap-{idx}")
        barrier.wait()                   # tunggu 3 thread sampai di sini
        with lock_barrier:
            urutan_barrier.append(f"jalan-{idx}")

    ts = [threading.Thread(target=pelari, args=(i,)) for i in range(3)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    print("catatan     :", urutan_barrier)
    print("Semua 'siap-*' muncul sebelum 'jalan-*' karena menunggu di barrier.")

    # -----------------------------------------------------
    # 8. Queue: produsen dan konsumen antar thread
    # -----------------------------------------------------
    judul("8. Queue Produsen-Konsumen")
    antrean = queue.Queue()
    hasil_konsumen = []

    def produsen():
        for item in [1, 2, 3, 4, 5]:
            antrean.put(item)
        antrean.put(None)                # tanda selesai

    def konsumen():
        while True:
            item = antrean.get()
            if item is None:
                break
            hasil_konsumen.append(item)
            antrean.task_done()

    tp = threading.Thread(target=produsen)
    tk = threading.Thread(target=konsumen)
    tp.start(); tk.start()
    tp.join(); tk.join()
    print("isi konsumen:", hasil_konsumen)
    print("queue.Queue aman dipakai banyak thread (sudah ada Lock di dalam).")

    # -----------------------------------------------------
    # 9. ThreadPoolExecutor
    # -----------------------------------------------------
    judul("9. ThreadPoolExecutor")

    def ambil(nama):
        time.sleep(0.05)
        return nama

    awal = time.perf_counter()
    with ThreadPoolExecutor(max_workers=3) as executor:
        hasil_map = list(executor.map(ambil, ["A", "B", "C"]))
    waktu_pool = time.perf_counter() - awal
    print("map          :", hasil_map)
    print(f"waktu        : ~{waktu_pool:.3f} detik (3 tugas ~0.05 bersamaan)")

    with ThreadPoolExecutor(max_workers=2) as executor:
        futures = {executor.submit(ambil, nama): nama for nama in ["X", "Y"]}
        semua = []
        for fut in as_completed(futures):
            semua.append(fut.result())
    print("submit+as_completed:", sorted(semua))
    print("Executor cocok untuk banyak tugas I/O tanpa mengelola Thread manual.")

    # -----------------------------------------------------
    # 10. Ringkasan
    # -----------------------------------------------------
    judul("10. Ringkasan")
    print("Thread            -> satu jalur eksekusi baru")
    print("start()/join()    -> jalankan, tunggu selesai")
    print("Lock / RLock      -> lindungi data bersama")
    print("Semaphore         -> batasi jumlah thread bersamaan")
    print("Event / Barrier   -> sinkronisasi antar thread")
    print("queue.Queue       -> antrean aman antar thread")
    print("ThreadPoolExecutor-> kumpulan thread siap pakai")
    print()
    print("Pakai threading untuk I/O-bound. Untuk CPU-bound, pakai multiprocessing.")


if __name__ == "__main__":
    main()
